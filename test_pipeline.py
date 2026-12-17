import unittest
from app.pipeline import process
from app.security import safe_upload
class T(unittest.TestCase):
    def test_clean_receipt(self):
        r=process({"tenant_id":"t1","document_text":"Adobe\n2026-12-15\nSoftware $54.99 tax 4.50"})
        self.assertEqual(r["agent3"]["decision"],"DONE"); self.assertTrue(r["agent2"]["balanced"])
    def test_missing_amount_review(self):
        r=process({"tenant_id":"t1","document_text":"Unknown shop"})
        self.assertEqual(r["agent3"]["decision"],"NEEDS HUMAN REVIEW")
    def test_tenant_required(self):
        with self.assertRaises(ValueError): process({"document_text":"x"})
    def test_upload_guard(self):
        self.assertTrue(safe_upload("receipt.pdf",1000)); self.assertFalse(safe_upload("evil.exe",1000))
if __name__=="__main__": unittest.main()
