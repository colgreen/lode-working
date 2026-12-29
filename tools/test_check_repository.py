"""Regression cases for the maintainer checks. Run from the repository root."""

from pathlib import Path
import unittest

from check_repository import Document, check_examples, check_links, example


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def documents(files):
    return {path: Document(path, text) for path, text in files.items()}


class LinkTests(unittest.TestCase):
    def test_incoming_link_to_retired_heading(self):
        files = {
            "lode-working.md": "## Close plans\n",
            "CONTRIBUTING.md": "To retire a plan,\n[read this](lode-working.md#let-plans-evolve).",
        }
        error, = check_links(documents(files))
        self.assertIn("CONTRIBUTING.md:2", error)
        self.assertIn("lode-working.md#let-plans-evolve", error)
        files["CONTRIBUTING.md"] = "[Retire a plan](lode-working.md#close-plans)"
        self.assertEqual(check_links(documents(files)), [])

    def test_reference_style_link_reports_use_site(self):
        files = {"notes/a.md": "Introduction\n[Read][ref]\n\n[ref]: ../missing.md\n"}
        error, = check_links(documents(files))
        self.assertIn("notes/a.md:2", error)
        self.assertIn("../missing.md", error)
        files["missing.md"] = "Found."
        self.assertEqual(check_links(documents(files)), [])

    def test_rendered_headings_and_duplicate_suffixes_are_local_to_each_file(self):
        files = {
            "guide.md": (
                "## A *short* · `test`?\n\n###### A short · test\n\n"
                "[First](#a-short--test) [Second](#a-short--test-1)\n"
                "[Missing](#a-short--test-2)\n"
            ),
            "other.md": "A short · test\n---\n\n[Local](#a-short--test)",
        }
        error, = check_links(documents(files))
        self.assertIn("guide.md:6", error)
        self.assertIn("#a-short--test-2", error)

    def test_paths_and_fragments_are_decoded_separately(self):
        files = {
            "dir/a.md": (
                '[Title](../guide(1).md#caf%C3%A9 "Heading")\n'
                "[Root](/files/a%20b%23c.png) [Folder](../files/)\n"
                "[Mail](mailto:example@example.org) [Site](//example.org)\n"
            ),
            "guide(1).md": "# Café",
        }
        self.assertEqual(check_links(documents(files), {"files/a b#c.png"}), [])

    def test_ignore_code_but_check_real_links_in_tables_and_images(self):
        files = {"a.md": (
            "`[literal](ignore.md)`\n\n~~~markdown\n# Example\n[ignore](absent.md)\n~~~\n\n"
            "| Link | Image |\n| --- | --- |\n| [`code`](#example) | ![icon](lost.png) |\n"
        )}
        errors = check_links(documents(files))
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("a.md:10" in error for error in errors))
        self.assertIn("#example", errors[0])
        self.assertIn("lost.png", errors[1])

    def test_query_must_exist_in_the_report_project(self):
        summary = Document("memory/summary.md", "## Map\n\n[Query](../reports/demand.sql)")
        project = {"memory/summary.md": summary}
        error, = check_links(project)
        self.assertIn("memory/summary.md:3", error)
        self.assertIn("reports/demand.sql", error)
        self.assertEqual(check_links(project, {"reports/demand.sql"}), [])


class ExampleTests(unittest.TestCase):
    def setUp(self):
        self.files = {
            path: read(path) for path in (
                "setup.md", "AGENTS.md", "profiles/software.md", "profiles/research.md",
                "lode-working.md",
            )
        }
        guide = Document("setup.md", self.files["setup.md"])
        template = example(guide, "what-to-customise", None, [])
        self.instruction = template.text.splitlines()[-1]

    def test_startup_drift_even_with_an_intact_copy_elsewhere(self):
        path = "profiles/research.md"
        original = self.files[path]
        expected = self.instruction
        actual = "The main rules take precedence."
        line = original.splitlines().index(expected) + 1
        decoy = "\n~~~text\n" + self.files["AGENTS.md"] + "\n~~~\n"
        self.files[path] = original.replace(expected, actual) + decoy
        error, = check_examples(documents(self.files))
        self.assertIn(f"{path}:{line}", error)
        self.assertIn(expected, error)
        self.assertIn(actual, error)
        self.files[path] = original
        self.assertEqual(check_examples(documents(self.files)), [])

    def test_only_startup_lines_are_shared(self):
        for path in ("AGENTS.md", "profiles/software.md", "profiles/research.md"):
            with self.subTest(path=path):
                lines = self.files[path].splitlines()
                index = lines.index(self.instruction)
                lines.insert(index + 1, "A project-specific rule.")
                files = {**self.files, path: "\r\n".join(lines)}
                self.assertEqual(check_examples(documents(files)), [])
                lines[index] = "Wrong."
                files[path] = "\r\n".join(lines)
                error, = check_examples(documents(files))
                self.assertIn(f"{path}:{index + 1}", error)
                self.assertIn("Wrong.", error)

    def test_examples_use_their_own_paths_and_report_the_actual_source_lines(self):
        changes = [
            ("setup.md", "../reports/demand.sql", "../reports/missing.sql"),
            ("profiles/software.md", "../summary.md#map", "../summary.md#old-map"),
            ("profiles/research.md", "../notes/east-mill.md", "../reports/demand.sql"),
            ("profiles/research.md", "../sources/diary.md", "../diary.md"),
        ]
        for path, original, broken in changes:
            self.files[path] = self.files[path].replace(original, broken)
        errors = check_examples(documents(self.files))
        self.assertEqual(len(errors), len(changes))
        for path, _, broken in changes:
            line = self.files[path].split(broken)[0].count("\n") + 1
            self.assertTrue(any(f"{path}:{line}" in e and broken in e for e in errors), errors)

    def test_billing_backlink_depends_on_example_heading(self):
        path = "profiles/software.md"
        self.files[path] = self.files[path].replace("## Map", "## Index")
        error, = check_examples(documents(self.files))
        self.assertIn("memory/plans/invoice-reprints.md", error)
        self.assertIn("../summary.md#map", error)

    def test_unrelated_fences_do_not_move_or_replace_examples(self):
        unrelated = "~~~markdown\n[Not a real link](missing.md)\n~~~\n\n"
        for path in ("setup.md", "profiles/software.md", "profiles/research.md"):
            self.files[path] = unrelated + self.files[path]
        self.assertEqual(check_examples(documents(self.files)), [])
        self.files["profiles/software.md"] = self.files["profiles/software.md"].replace(
            "`memory/plans/invoice-reprints.md`", "`unexpected.md`"
        )
        missing, incoming = check_examples(documents(self.files))
        self.assertIn("profiles/software.md:", missing)
        self.assertIn("memory/plans/invoice-reprints.md", missing)
        self.assertIn("memory/summary.md", incoming)
        self.assertIn("plans/invoice-reprints.md", incoming)

    def test_template_change_reaches_all_three_copies(self):
        path = "setup.md"
        self.files[path] = self.files[path].replace(self.instruction, "Revised instruction.")
        errors = check_examples(documents(self.files))
        self.assertEqual(len(errors), 3)
        for name in ("AGENTS.md", "profiles/software.md", "profiles/research.md"):
            self.assertTrue(any(e.startswith(name + ":") and "Revised instruction." in e
                                for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
