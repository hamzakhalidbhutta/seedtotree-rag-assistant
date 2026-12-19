import sys, unittest
sys.path.insert(0, "src")
from rag import Document, TfidfIndex, answer, build_prompt, chunk_document

DOCS = [Document("a", "Study in Türkiye", "https://example.com/a",
                 "Turkish university admissions require transcripts, a passport and diploma documents."),
        Document("b", "AI Automation", "https://example.com/b",
                 "AI automation workflows use LLMs, retrieval and human approval to save time.")]

class RagTests(unittest.TestCase):
    def setUp(self):
        self.index = TfidfIndex([c for d in DOCS for c in chunk_document(d)])

    def test_retrieval_ranks_relevant_doc_first(self):
        hits = self.index.search("documents for Turkish university admissions")
        self.assertEqual(hits[0][0].doc_id, "a")

    def test_answer_has_citations(self):
        result = answer("How do AI automation workflows work?", self.index)
        self.assertIn("[1]", result["answer"])
        self.assertTrue(result["citations"][0]["url"].startswith("https://"))

    def test_prompt_is_grounded(self):
        prompt = build_prompt("q?", self.index.search("automation"))
        self.assertIn("ONLY the sources", prompt)

    def test_no_results_is_honest(self):
        self.assertEqual(answer("quantum chromodynamics lattice", self.index)["citations"], [])

if __name__ == "__main__":
    unittest.main()
