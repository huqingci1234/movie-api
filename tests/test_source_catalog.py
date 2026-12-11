from __future__ import annotations

import unittest
from unittest.mock import patch

from app import source_catalog


class SourceCatalogTests(unittest.TestCase):
    def test_source_summary_handles_missing_config(self):
        with patch.object(source_catalog, "load_config", return_value={}):
            result = source_catalog.source_summary()
        self.assertEqual(result["total"], 0)
        self.assertFalse(result["runtime_ready"])

    def test_list_sources_normalizes_metadata(self):
        sample = {
            "sites": [
                {"key": "alpha", "name": "Alpha", "api": "https://example.org/api", "type": 0},
                {"key": "beta", "name": "Beta", "type": "bad", "disabled": True},
                None,
            ]
        }
        with patch.object(source_catalog, "load_config", return_value=sample):
            result = source_catalog.list_sources()
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["type"], "type-0")
        self.assertTrue(result[0]["has_api"])
        self.assertFalse(result[1]["enabled"])
        self.assertEqual(result[1]["type"], "unknown")


if __name__ == "__main__":
    unittest.main()
