import unittest
from pathlib import Path

from scripts.check_links import publication_errors


class PublicDocumentTests(unittest.TestCase):
    def test_local_artifacts_are_rejected_even_if_tracked(self):
        for name in ("WORKLOG.md", "tmp_local/cache.json"):
            self.assertTrue(publication_errors(Path(name), ""))

    def test_reader_pages_exclude_work_logs_and_placeholders(self):
        for name in ("CHANGELOG.md", "README.md", "INDEX.md", "digests/2026-01.md",
                     "topics/guide.md", "notes/cards/card.md", "notes/deep/paper.md", "papers.yaml"):
            for marker in ("待写", "下次会话", "WORKLOG.md", "/Users/name/project", "tmp_local/test"):
                self.assertTrue(publication_errors(Path(name), marker), (name, marker))

    def test_scientific_discussion_and_guidelines_are_allowed(self):
        for name, content in (("AGENTS.md", "WORKLOG.md"), ("notes/AGENTS.md", "待写"),
                              ("notes/cards/card.md", "本轮搜索按工具调用次数计费，记录失败试验。")):
            self.assertEqual(publication_errors(Path(name), content), [])

    def test_search_operations_stay_out_of_public_updates(self):
        for page in ("README.md", "digests/2026-01-31.md"):
            for note in ("含起始日重叠去重", "与上一期重叠部分按论文标识去重",
                         "当日及延迟索引的记录可能不完整", "该日记录可能尚未完整覆盖"):
                self.assertTrue(publication_errors(Path(page), note), (page, note))
        self.assertEqual(publication_errors(Path("digests/2026-01-31.md"), "收益窗口重叠，候选按表达式去重。"), [])
