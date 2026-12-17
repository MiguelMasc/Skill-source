import contextlib
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from scripts import skills


class CollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name) / "agent"
        self.items = skills.catalog()
        self.local = {k: v for k, v in self.items.items() if isinstance(v, Path)}

    def apply(self, action, *names):
        with contextlib.redirect_stdout(io.StringIO()):
            skills.manage(action, names, self.dest)

    def test_metadata_and_references(self):
        folders = {p.name for p in (skills.ROOT / "skills").iterdir() if p.is_dir()}
        self.assertIn("read-paper", folders)
        self.assertEqual(set(self.local), folders)
        for name, folder in self.local.items():
            with self.subTest(name=name):
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                raw = (folder / "SKILL.md").read_text()
                start, meta, text = raw.split("---\n", 2)
                self.assertFalse(start)
                fields = dict(line.split(": ", 1) for line in meta.strip().splitlines())
                self.assertEqual(fields["name"], name)
                self.assertTrue(fields["description"].strip())
                self.assertNotIn(": ", fields["description"])
                self.assertTrue(text.strip())
                for link in re.findall(r"\]\(([^)]+)\)", text):
                    if not link.startswith("https://"):
                        self.assertTrue((folder / link).is_file(), link)
                ui = (folder / "agents/openai.yaml").read_text().splitlines()
                values = dict(line.strip().split(": ", 1) for line in ui[1:])
                self.assertIn("$" + name, json.loads(values["default_prompt"]))
                self.assertTrue(25 <= len(json.loads(values["short_description"])) <= 64)

    def test_motion_skills_install_independently(self):
        for name in ("motion-3blue1brown", "motion-oai-docs", "motion-t3-code"):
            with self.subTest(name=name):
                self.apply("install", name)
                self.assertEqual(list(self.dest.iterdir()), [self.dest / name])
                refs = self.dest / name / "references"
                tokens = json.loads((refs / "tokens.json").read_text())
                for field in ("canvas", "colors", "typography", "motion"):
                    self.assertTrue(tokens[field])
                if "source" in tokens:
                    self.assertTrue((refs / tokens["source"]["file"]).is_file())
                self.apply("remove", name)

    def test_default_is_local_only_and_repeatable(self):
        with patch.object(skills, "fetch", side_effect=AssertionError):
            self.apply("install")
            self.apply("install")
        self.assertEqual({p.name for p in self.dest.iterdir()}, set(self.local))
        for name, source in self.local.items():
            self.assertEqual((self.dest / name).resolve(), source)
        self.apply("remove")
        self.apply("remove")
        self.assertFalse(list(self.dest.iterdir()))

    def test_collision_preflight_and_removal(self):
        self.dest.mkdir()
        occupied = self.dest / "unpack"
        occupied.symlink_to(self.dest / "missing")
        with self.assertRaises(ValueError):
            self.apply("install", "derive", "unpack")
        self.assertFalse((self.dest / "derive").exists())
        self.apply("remove")
        self.assertTrue(occupied.is_symlink())

    def test_selective_install(self):
        self.apply("install", "derive", "derive")
        self.assertEqual(list(self.dest.iterdir()), [self.dest / "derive"])
        with self.assertRaises(ValueError):
            self.apply("install", "../derive")

    def test_external_is_opt_in(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = {"revision": "1" * 40}
            base = root / ".external" / source["revision"]
            folder = base / "skills/example"
            folder.mkdir(parents=True)
            (folder / "SKILL.md").touch()
            external = {"example": ("test", source, "skills/example")}
            with patch.object(skills, "ROOT", root), patch.object(skills, "catalog", return_value=external), patch.object(skills, "fetch", return_value=base):
                self.apply("install", "example")
                self.assertEqual((self.dest / "example").resolve(), folder)
                self.apply("remove", "example")
                (folder / "link").symlink_to(root)
                with self.assertRaises(ValueError):
                    self.apply("install", "example")

    def test_interrupted_fetch_can_retry(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = {"revision": "a" * 40, "repo": "example/skills"}
            with patch.object(skills, "ROOT", root), patch.object(
                skills.subprocess, "check_output", side_effect=OSError
            ):
                with self.assertRaises(OSError):
                    skills.fetch(source)
                self.assertFalse(list((root / ".external").iterdir()))

    def test_link_failure_rolls_back(self):
        link = Path.symlink_to

        def fail_second(dest, *args, **kwargs):
            if dest.name == "derive":
                raise OSError("link failed")
            return link(dest, *args, **kwargs)

        with patch.object(Path, "symlink_to", fail_second):
            with self.assertRaises(OSError):
                self.apply("install", "unpack", "derive")
        self.assertFalse(list(self.dest.iterdir()))

    def test_source_groups_are_disjoint_and_complete(self):
        groups = ["@local", "@pstack", "@matt"]
        self.assertEqual(set(skills.select(self.items, groups)), set(self.items))
        for group in groups:
            direct = skills.select(self.items, [group])
            expanded = skills.select(self.items, [group], dependencies=True)
            self.assertTrue(direct)
            self.assertEqual(set(direct), set(expanded))
        with self.assertRaises(ValueError):
            self.apply("install", "@unknown")

    def test_named_companions_and_explicit_removal(self):
        chosen = skills.select(self.items, ["grill-me", "implement"], dependencies=True)
        self.assertEqual(set(chosen), {"grill-me", "grilling", "implement",
                                       "tdd", "codebase-design", "code-review"})
        self.assertEqual(set(skills.select(self.items, ["grill-me"])), {"grill-me"})

    def test_bad_dependencies_fail_before_fetch(self):
        for other in ["missing", "example"]:
            item = ("test", {"requires": {"example": [other]}}, "skills/example")
            with patch.object(skills, "catalog", return_value={"example": item}), \
                    patch.object(skills, "fetch", side_effect=AssertionError):
                with self.assertRaises(ValueError):
                    self.apply("install", "@test")
