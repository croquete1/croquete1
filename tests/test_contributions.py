import unittest

from scripts.update_contributions import collect, counts, escape_title, update_summary, START, END


def item(number=1, repo="external/project"):
    return {"repository_url": "https://api.github.com/repos/" + repo, "number": number,
            "user": {"login": "croquete1"}, "title": "test | <tag>",
            "updated_at": "2026-12-01T00:00:00Z",
            "pull_request": {"merged_at": "2026-11-30T00:00:00Z"}}


def page(items, total=None, incomplete=False):
    return {"items": items, "total_count": len(items) if total is None else total,
            "incomplete_results": incomplete}


class ContributionTests(unittest.TestCase):
    def test_pagination(self):
        def fetch(query, number):
            self.assertIn("is:public", query)
            self.assertIn("-user:croquete1", query)
            return page([item(n) for n in range(1, 101)] if number == 1 else [item(101)], 101)
        self.assertEqual(len(collect("merged", fetch)), 101)

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            collect("open", lambda *_: page([], incomplete=True))

    def test_search_limit(self):
        with self.assertRaises(ValueError):
            collect("open", lambda *_: page([], 1001))

    def test_own_repo(self):
        with self.assertRaises(ValueError):
            collect("open", lambda *_: page([item(repo="croquete1/private")]))

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            collect("open", lambda *_: page([item(), item()]))

    def test_count_cross_state(self):
        value = collect("merged", lambda *_: page([item()]))
        with self.assertRaises(ValueError):
            counts({"merged": value, "open": value})

    def test_title_escape(self):
        self.assertEqual(escape_title("a | <tag>"), r"a \| &lt;tag&gt;")

    def test_bilingual(self):
        data = {"merged": [], "open": []}
        source = "intro\n" + START + "\nold\n" + END + "\nfooter"
        self.assertIn("0 merged PRs", update_summary(source, data))
        self.assertIn("0 PRs integrados", update_summary(source, data, True))
        with self.assertRaises(ValueError):
            update_summary("no markers", data)


if __name__ == "__main__":
    unittest.main()
