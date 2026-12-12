"""Synthetic tests for the generic read-only file inventory."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH=Path(__file__).resolve().parents[1]/"scripts"/"ecu_file_forensics.py"
SPEC=importlib.util.spec_from_file_location("ecu_file_forensics",MODULE_PATH)
MODULE=importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

class FileForensicsTests(unittest.TestCase):
    def test_unknown_binary_is_not_called_damaged(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); sample=root/"sample.bin"
            sample.write_bytes(bytes(range(256))*4)
            row=MODULE.inspect_file(sample,root)
            self.assertEqual(row["read_status"],"read_ok")
            self.assertEqual(row["classification"],"readable_unclassified_binary")
            self.assertEqual(row["structure_status"],"not_validated")

    def test_identical_content_is_grouped_without_source_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); (root/"a.bin").write_bytes(b"opaque sample")
            (root/"b.bin").write_bytes(b"opaque sample")
            rows=MODULE.scan(root,root/"reports")
            self.assertEqual(len(rows),2)
            self.assertEqual({r["duplicate_count"] for r in rows},{2})
            self.assertEqual((root/"a.bin").read_bytes(),b"opaque sample")

    def test_pdf_without_eof_is_suspected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); sample=root/"sample.pdf"
            sample.write_bytes(b"%PDF-1.4\nsynthetic content")
            row=MODULE.inspect_file(sample,root)
            self.assertEqual(row["classification"],"suspected_damaged")

    def test_pdf_with_eof_is_limited_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); sample=root/"sample.pdf"
            sample.write_bytes(b"%PDF-1.4\nsynthetic\n%%EOF\n")
            row=MODULE.inspect_file(sample,root)
            self.assertEqual(row["classification"],"validated_limited")

if __name__=="__main__": unittest.main()
