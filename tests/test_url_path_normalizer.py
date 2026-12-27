import unittest
from url_path_normalizer import normalize_url, remove_dot_segments

class NormalizeTests(unittest.TestCase):
    def test_full_url_and_components(self):
        self.assertEqual(normalize_url("https://example.test/a/../b?q=1#top"), "https://example.test/b?q=1#top")
    def test_relative_segments(self):
        self.assertEqual(remove_dot_segments("a/b/../../c"), "/c")
    def test_rfc_examples(self):
        self.assertEqual(remove_dot_segments("/a/b/./../../c/"), "/c/")
        self.assertEqual(remove_dot_segments("/a//b/../c"), "/a//c")
    def test_encoded_dots_are_preserved(self):
        self.assertEqual(remove_dot_segments("/%2e%2e/x"), "/%2e%2e/x")
    def test_query_only_input(self):
        self.assertEqual(normalize_url("/a/./b?x=/../y#f"), "/a/b?x=/../y#f")

    def test_empty_query_and_fragment_delimiters_are_preserved(self):
        self.assertEqual(normalize_url("https://example.test/a/../b?"), "https://example.test/b?")
        self.assertEqual(normalize_url("https://example.test/a/../b#"), "https://example.test/b#")
        self.assertEqual(normalize_url("https://example.test/a/../b?#"), "https://example.test/b?#")

if __name__ == "__main__": unittest.main()
