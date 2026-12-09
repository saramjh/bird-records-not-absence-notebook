"""Execute the author-review notebook's cells without Jupyter or network access."""
import json
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as ET

HERE=Path(__file__).resolve().parent
BOOK=HERE/'doi_nsmk_unknown_precision_prototype.ipynb'
DATA=HERE/'verified_unknown_precision_grid_candidate.json'
FIG=HERE/'doi_nsmk_unknown_precision_grid_comparison.svg'
assert BOOK.is_file() and DATA.is_file()
book=json.loads(BOOK.read_text(encoding='utf-8'))
assert book.get('nbformat')==4 and book.get('nbformat_minor')>=5
assert len(book['cells'])==8
assert len([c for c in book['cells'] if c['cell_type']=='code'])==4
assert all(c.get('execution_count') is None and c.get('outputs')==[] for c in book['cells'] if c['cell_type']=='code')
combined='\n'.join(c['source'] for c in book['cells'] if c['cell_type']=='code')
assert 'requests.' not in combined and 'urllib.request' not in combined and 'http.client' not in combined
assert 'gbifID' not in combined and 'occurrenceID' not in combined
ns={}
import os
old=os.getcwd()
os.chdir(HERE)
try:
    for c in book['cells']:
        if c['cell_type']=='code':
            compile(c['source'],str(BOOK)+'#'+c['id'],'exec')
            exec(c['source'],ns,ns)
finally:
    os.chdir(old)
assert ns['source']['accepted_count']==3207
assert len(ns['fine'])==206 and len(ns['coarse'])==49
assert sum(n for x,y,n in ns['fine'])==sum(n for x,y,n in ns['coarse'])==3207
assert ns['source']['coordinates_are_verified_to_grid_resolution'] is False
assert FIG.is_file() and FIG.stat().st_size>10000
svg=FIG.read_text(encoding='utf-8')
ET.fromstring(svg)
assert svg.count('<rect ')>=257
assert 'blank' in svg.lower() and 'not establish' in svg.lower()
assert '206 occupied' in svg and '49 occupied' in svg
print(json.dumps({'status':'PRIVATE_DOI_BASED_NSMK_NOTEBOOK_ALL_CELLS_EXECUTED','codeCells':4,'markdownCells':4,'records':3207,'occupied10km':206,'occupied50km':49,'svgBytes':FIG.stat().st_size,'svgSha256':sha256(FIG.read_bytes()).hexdigest(),'bookSha256':sha256(BOOK.read_bytes()).hexdigest(),'datasetSha256':sha256(DATA.read_bytes()).hexdigest(),'rawArchiveExcludedFromNotebook':True,'tests':'PASS','externalWrites':0},sort_keys=True))
