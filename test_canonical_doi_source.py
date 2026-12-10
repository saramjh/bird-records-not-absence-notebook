"""Checks that the canonical notebook uses the fixed DOI teaching aggregate, not live first-page data."""
import unittest,json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
F=P/'notebook.ipynb'
A=P/'research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json'
class CanonicalDOISourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nb=json.loads(F.read_text(encoding='utf-8'))
        cls.data=json.loads(A.read_text(encoding='utf-8'))
    def test_four_source_checked_code_cells(self):
        self.assertEqual(len([x for x in self.nb['cells'] if x['cell_type']=='code']),4)
    def test_no_live_api_requests_or_original_record_exports(self):
        code='\n'.join(x['source'] if isinstance(x['source'],str) else ''.join(x['source']) for x in self.nb['cells'] if x['cell_type']=='code')
        self.assertNotIn('LIVE_GBIF',code)
        self.assertNotIn('urllib.request',code)
        self.assertNotIn('requests.get(',code)
        self.assertNotIn('occurrenceID',code)
        self.assertIn("Path('research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json')",code)
    def test_doi_and_source_hash(self):
        self.assertEqual(self.data['source_download_doi'],'10.15468/dl.u7tcq5')
        self.assertEqual(self.data['source_dataset_doi'],'10.15468/ya2fjz')
        self.assertEqual(hashlib.sha256(A.read_bytes()).hexdigest(),'f0bbc8817770fd950715ff218ca8b7a6e020b1ac0de683f2c953858edfd8e4a3')
    def test_counts_and_uncertainty(self):
        self.assertEqual(self.data['accepted_count'],3207)
        self.assertEqual(self.data['unreported_coordinate_uncertainty_count'],3207)
        self.assertFalse(self.data['coordinates_are_verified_to_grid_resolution'])
        self.assertFalse(self.data['original_record_ids_released'])
        self.assertFalse(self.data['original_coordinates_released'])
        self.assertEqual(len(self.data['grid_10km']),206)
        self.assertEqual(len(self.data['grid_50km']),49)
    def test_prep_not_publication(self):
        text='\n'.join(x['source'] if isinstance(x['source'],str) else ''.join(x['source']) for x in self.nb['cells'] if x['cell_type']=='markdown')
        self.assertIn('not yet submitted for EiC review',text)
        self.assertIn('not peer reviewed or published',text.lower())
        self.assertIn('AI disclosure',text)
if __name__=='__main__':unittest.main()
