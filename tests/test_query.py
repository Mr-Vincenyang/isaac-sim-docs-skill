import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from isaac_sim_docs.query_docs import query_docs

class TestQueryDocs(unittest.TestCase):
    def test_search_basic(self):
        result = query_docs("installation", action="search")
        self.assertTrue(result["success"])
        self.assertIn("results", result)
        self.assertGreater(len(result["results"]), 0)
    
    def test_search_no_results(self):
        result = query_docs("xyznonexistent123", action="search")
        self.assertTrue(result["success"])
        self.assertEqual(len(result["results"]), 0)
    
    def test_get_content_valid(self):
        result = query_docs("index.md", action="get_content")
        self.assertTrue(result["success"])
        self.assertIn("content", result)
        self.assertIn("title", result)
        self.assertGreater(result["length"], 0)
    
    def test_get_content_invalid(self):
        result = query_docs("nonexistent.md", action="get_content")
        self.assertFalse(result["success"])
    
    def test_list_categories(self):
        result = query_docs("", action="list_categories")
        self.assertTrue(result["success"])
        self.assertIn("categories", result)
        self.assertGreater(len(result["categories"]), 0)
    
    def test_list_category(self):
        result = query_docs("Installation", action="list_category")
        self.assertTrue(result["success"])
        self.assertIn("files", result)

if __name__ == "__main__":
    unittest.main()
