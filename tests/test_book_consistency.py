"""Check facts that the book states in more than one place, and samples readers will copy."""

import json
import re
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("", "en/")
PAGES = sorted(path.relative_to(ROOT).as_posix() for path in ROOT.glob("[01]*_*/*.md"))


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def fenced(text: str) -> list[tuple[str, str]]:
    """Return (language, content) for each fenced block, including indented ones."""
    pattern = r"^( *)(`{3,})(\w*)\n(.*?)^\1\2\s*$"
    return [(m[3], m[4]) for m in re.finditer(pattern, text, re.MULTILINE | re.DOTALL)]


def title(name: str) -> str:
    return read(name).lstrip().split("\n", 1)[0].lstrip("#").strip()


def table(text: str, header: str) -> list[list[str]]:
    lines = text.split(header, 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    return [[cell.strip(" *") for cell in line.strip("|").split("|")] for line in lines]


class BookConsistencyTests(unittest.TestCase):
    def test_contents_and_next_page_links_match_page_headings(self):
        for edition in EDITIONS:
            entries = re.findall(r"\* \[(.+?)\]\((\S+?\.md)\)", read(edition + "SUMMARY.md"))
            self.assertGreater(len(entries), 90)
            for name, target in entries:
                with self.subTest(contents=edition + target):
                    self.assertEqual(title(edition + target), name)
            links = 0
            for page in PAGES:
                for name, target in re.findall(r"^➡️ \[(.+?)\]\((\S+?\.md)\)", read(edition + page), re.MULTILINE):
                    links += 1
                    with self.subTest(next_link=edition + page):
                        linked = (ROOT / edition / page).parent / target
                        self.assertEqual(title(linked.resolve().relative_to(ROOT).as_posix()), name)
            self.assertGreater(links, 70)

    def test_next_page_links_follow_the_contents(self):
        for edition in EDITIONS:
            order = re.findall(r"\* \[.+?\]\((\S+?\.md)\)", read(edition + "SUMMARY.md"))
            for page, following in zip(order, order[1:]):
                target = re.search(r"^➡️ \[.+?\]\((\S+?\.md)\)", read(edition + page), re.MULTILINE)
                if page[:2] in ("12", "RE") and not target:  # cover page and appendices carry no link
                    continue
                with self.subTest(page=edition + page):
                    self.assertIsNotNone(target)
                    linked = (ROOT / edition / page).parent / target[1]
                    self.assertEqual(linked.resolve(), ROOT / edition / following)

    def test_editions_have_the_same_structure(self):
        def outline(text):
            prose = re.sub(r"^( *)(`{3,}).*?^\1\2\s*$", "", text, flags=re.MULTILINE | re.DOTALL)
            return (
                [language for language, _ in fenced(text)],
                [len(mark) for mark in re.findall(r"^(#+) ", prose, re.MULTILINE)],
                len(re.findall(r"^ *\|", prose, re.MULTILINE)),
            )

        for page in PAGES:
            with self.subTest(page=page):
                self.assertEqual(outline(read(page)), outline(read("en/" + page)))

    def test_figures_are_numbered_in_order(self):
        for edition, word in (("", "图"), ("en/", "Figure")):
            captions: dict[str, list[int]] = {}
            for page in PAGES:
                for chapter, number in re.findall(rf"^\*\*{word} (\d+)-(\d+)", read(edition + page), re.MULTILINE):
                    captions.setdefault(chapter, []).append(int(number))
            self.assertTrue(captions)
            for chapter, numbers in captions.items():
                with self.subTest(edition=edition or "zh", chapter=chapter):
                    self.assertEqual(numbers, list(range(1, len(numbers) + 1)))

    def test_configuration_samples_parse(self):
        def jsonc(text):
            """Decode one or more values; a bare `"key": value` member is allowed."""
            text = re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*', lambda m: m[1] or "", text).strip()
            if text.startswith('"'):
                text = f"{{{text}}}"
            while text:
                _, end = json.JSONDecoder().raw_decode(text)
                text = text[end:].lstrip()

        parsers = {"json": json.loads, "jsonc": jsonc, "toml": tomllib.loads}
        checked = 0
        for edition in EDITIONS:
            for page in PAGES:
                for language, sample in fenced(read(edition + page)):
                    if language in parsers:
                        with self.subTest(page=edition + page, sample=sample[:60]):
                            parsers[language](sample)
                            checked += 1
        self.assertGreater(checked, 50)

    def test_prompts_do_not_ask_for_written_out_reasoning(self):
        for edition in EDITIONS:
            for page in PAGES:
                if page.startswith("02_prompt/"):
                    for _, sample in fenced(read(edition + page)):
                        with self.subTest(page=edition + page):
                            self.assertNotRegex(sample, r"<(?:thinking|reasoning)>")

    def test_price_tables_match_the_ledger(self):
        def dollars(cell):
            return [float(value) for value in re.findall(r"\$([\d.]+)", cell)]

        def key(cell):
            """Split "Claude Opus 5.6 / 5.5" into one key per model, keeping the Haiku 5.5 price tier."""
            tier = ("up to", "over")[bool(re.search("提示超过|over 100K|above 100K|exceed", cell))] if "100K" in cell else ""
            family = re.search(r"Fable|Opus|Sonnet|Haiku", cell)[0]
            return [f"{family} {version} {tier}".strip() for version in re.findall(r"(?<![\w.])\d(?:\.\d)?(?![\w.])", cell)]

        for edition in EDITIONS:
            ledger = {}
            text = read(edition + "12_appendix/12.7_volatile_facts.md")
            for row in table(text, "| 型号 | 输入 / 输出 |" if not edition else "| Model | Input / output |"):
                price = dollars(row[1]) + dollars(row[2])[:1] + dollars(row[3])[:1]
                for name in key(row[0]):
                    ledger[name] = price
            self.assertGreater(len(ledger), 14)

            rows = table(read(edition + "12_appendix/12.5_pricing.md"),
                         "| 型号 | 输入 | 输出 |" if not edition else "| Model | Input | Output |")
            self.assertGreater(len(rows), 8)
            for row in rows:
                for name in key(row[0]):
                    with self.subTest(edition=edition or "zh", model=name):
                        self.assertEqual([value for cell in row[1:5] for value in dollars(cell)], ledger[name])

            current = [line for line in read(edition + "12_appendix/12.6_model_comparison.md").splitlines()
                       if line.startswith("| Claude ")]
            self.assertEqual(len(current), 4)
            for line in current:
                cells = line.strip("|").split("|")
                name = key(cells[0])[0]
                price = ledger.get(name) or ledger[name + " up to"]
                with self.subTest(edition=edition or "zh", comparison=name):
                    self.assertEqual(dollars(cells[1]) + dollars(cells[2]), price[:2] + price[3:])

    def test_glossaries_define_the_same_number_of_terms(self):
        counts = [len(re.findall(r"^\*   \*\*", read(edition + "12_appendix/12.3_glossary.md"), re.MULTILINE))
                  for edition in EDITIONS]
        self.assertGreater(counts[0], 40)
        self.assertEqual(*counts)


if __name__ == "__main__":
    unittest.main()
