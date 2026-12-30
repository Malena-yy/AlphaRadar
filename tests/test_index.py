import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml

from scripts import build_index as index


class ReadingIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        papers, cls.taxonomy = index.load()
        cls.example = next(p for p in papers if p.get("deep") and p.get("arxiv") and p.get("problems"))
        cls.entry = dict(cls.example, status="triaged", card=None, deep=None)

    def test_counts_public_resources(self):
        entries = [self.entry, self.example, dict(self.entry, status="inbox")]
        public = index.public_papers(entries)
        self.assertEqual(public, entries[:2])
        summary = index.render_summary(public, self.taxonomy)
        for count in ("2 篇论文", "1 篇速读卡", "1 篇精读"):
            self.assertIn(count, summary)
        self.assertNotIn("待", summary)

    def test_homepage_update_is_a_date_and_digest_link(self):
        latest = max((index.ROOT / "digests").glob("????-??-??.md"))
        summary = index.render_summary([self.example], self.taxonomy)
        self.assertIn(f"**文献更新至 {latest.stem}** · [最新简报](digests/{latest.name})", summary.splitlines())

    def test_paper_without_notes_links_to_source_in_every_view(self):
        rows = [self.entry]
        source = index.paper_link(self.entry, self.entry["short"])
        text = index.render_index(rows, self.taxonomy, {})
        self.assertNotIn("待写", text)
        self.assertIn(source, text.split('id="by-problem"')[1].split('id="setups"')[0])
        self.assertIn(source, text.split('id="by-route"')[1])
        self.assertIn(source, index.render_status(rows, self.taxonomy))

    def test_deep_reading_has_its_own_entry(self):
        text = index.render_index([self.example], self.taxonomy, {})
        self.assertIn(f"]({self.example['deep']})", text.split('id="deep-reads"')[1].split('id="all-papers"')[0])

    def test_conflicting_status_and_duplicate_source(self):
        self.assertTrue(index.validate([dict(self.example, status="triaged")], self.taxonomy))
        duplicate = dict(self.entry, id="second-2026", short="Second")
        errors = index.validate([self.example, duplicate], self.taxonomy)
        self.assertTrue(any("duplicate arxiv" in err for err in errors))

    def test_bad_paths_links_and_incomplete_setup_are_rejected(self):
        for change in (dict(code="broken"), dict(card="README.md"), dict(deep=self.example["card"]),
                       dict(setup={"markets": "CSI300"}), dict(url="https://arxiv.org/abs/0000.00000")):
            self.assertTrue(index.validate([dict(self.example, **change)], self.taxonomy), change)

    def test_published_notes_are_registered(self):
        papers, _ = index.load()
        for kind, folder in (("card", "cards"), ("deep", "deep")):
            paths = (index.ROOT / "notes" / folder).glob("*.md")
            self.assertEqual({p.relative_to(index.ROOT).as_posix() for p in paths},
                             {p[kind] for p in papers if p.get(kind)})

    def test_source_channels_and_materials_are_not_interchangeable(self):
        paper = dict(self.example, doi="10.1234/Journal.A", ssrn_doi="10.2139/ssrn.1234567",
                     code="https://example.org/repository", code_kind="伪代码",
                     arxiv="2409.05144", url="https://arxiv.org/abs/2409.05144",
                     first_public="2024-09", versions="arXiv v1、v2")
        self.assertEqual(index.validate([paper], self.taxonomy), [])
        source = "> 文献依据：[arXiv v1](https://arxiv.org/pdf/2409.05144v1) 与 [v2](https://arxiv.org/pdf/2409.05144v2)。"
        self.assertEqual(index.check_source(paper, "card", source), [])
        links = index.links(paper, index.source_links("card", source))
        for ref in ("[发表版](https://doi.org/10.1234/Journal.A)", "[SSRN](https://doi.org/10.2139/ssrn.1234567)",
                    "[伪代码](https://example.org/repository)", "[v1](https://arxiv.org/pdf/2409.05144v1)",
                    "[v2](https://arxiv.org/pdf/2409.05144v2)"):
            self.assertIn(ref, links)
        self.assertNotIn("[代码]", links)
        for change in (dict(doi=paper["ssrn_doi"]), dict(ssrn_doi=paper["doi"]),
                       dict(doi="https://doi.org/10.1234/Journal.A"), dict(ssrn_doi="10.2139/ssrn.A"),
                       dict(code=None), dict(code_kind="已验证复现")):
            self.assertTrue(index.validate([dict(paper, **change)], self.taxonomy), change)

    def test_doi_duplicates_ignore_case(self):
        first = dict(self.example, doi="10.1234/Journal.A")
        second = dict(self.entry, id="other-2026", short="Other", doi="10.1234/journal.a",
                      arxiv=None, url="https://example.org/article")
        errors = index.validate([first, second], self.taxonomy)
        self.assertEqual(len(errors), 1)
        self.assertIn("duplicate DOI", errors[0])

    def test_card_navigation_and_setup_share_a_unique_target(self):
        paper = self.example
        header = index.render_card_header(paper, self.taxonomy, ["[专题](../../topics/landscape.md)"])
        setup = index.render_setup([paper], self.taxonomy)
        self.assertIn(f"INDEX.md#setup-{paper['id']}", header)
        self.assertIn("../../topics/landscape.md", header)
        for code in index.codes(paper, self.taxonomy):
            self.assertIn(f"[{code}](../../INDEX.md#{code.lower()})", header)
        rows = [line for line in setup.splitlines() if f'id="setup-{paper["id"]}"' in line]
        self.assertEqual(len(rows), 1)
        for value in paper["setup"].values():
            if value:
                self.assertIn(index.cell(value), rows[0])

    def test_local_note_links_match_translated_titles_once(self):
        paper = self.example
        with TemporaryDirectory() as tmp, patch.object(index, "ROOT", Path(tmp)):
            topic = index.ROOT / "topics/adjacent/links.md"
            topic.parent.mkdir(parents=True)
            topic.write_text(f"# 专题\n[译名](../../{paper['deep']}#实验) · [速读](../../{paper['card']})")
            related = index.related_readings([paper])
        self.assertEqual(related[paper["id"]], ["[专题](../../topics/adjacent/links.md)"])

    def test_dual_route_and_llm_tag(self):
        entry = dict(self.example, routes=["llm-agent", "llm-formula"], tags=["memory"])
        self.assertTrue(index.validate([entry], self.taxonomy))
        self.assertEqual(index.validate([dict(entry, tags=["llm"])], self.taxonomy), [])

    def test_contribution_example_can_be_rendered(self):
        guide = (index.ROOT / "CONTRIBUTING.md").read_text()
        entries = yaml.safe_load(guide.split("```yaml\n")[1].split("```")[0])
        self.assertEqual(index.validate(entries, self.taxonomy), [])
        self.assertIn(entries[0]["url"], index.render_index(entries, self.taxonomy, {}))

    def test_evidence_may_use_earlier_version_but_must_match_source(self):
        paper = dict(self.example, arxiv="2409.05144", versions="v1；v2；v3")
        text = "> 文献依据：[arXiv v2](https://arxiv.org/pdf/2409.05144v2)"
        self.assertEqual(index.check_source(paper, "card", text), [])
        for invalid in ("", text.replace("v2)", ")"), text.replace("05144", "05145"),
                        text.replace("v2]", "v1]"), text.replace("v2", "v4")):
            self.assertTrue(index.check_source(paper, "card", invalid), invalid)
        self.assertTrue(index.check_source(dict(paper, arxiv=None), "deep", "> - 文献版本：正式版"))
