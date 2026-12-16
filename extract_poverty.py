"""Extract total (urban + rural) poverty rates, BPS national BRS table 8 p. 11."""
import csv
import re
from pathlib import Path
from pypdf import PdfReader
ROOT = Path(__file__).resolve().parent

def extract(pdf):
    page = PdfReader(pdf).pages[10].extract_text(extraction_mode='layout')
    assert 'Tabel 8' in page and 'Persentase Penduduk Miskin Menurut Provinsi' in page
    cell = r'(\d+,\d{2}|[–—-])'
    six = r'\s+'.join([cell] * 6)
    rows = []
    indexes = []
    for line in page.splitlines():
        m = re.match(r'^\s*(\d{1,2})\.\s+(.+?)\s+' + six + r'\s*$', line)
        if m:
            indexes.append(int(m[1]))
            province, sep, mar = m[2], m[7], m[8]
        else:
            m = re.match(r'^\s*(Indonesia)\s+' + six + r'\s*$', line)
            if not m:
                continue
            province, sep, mar = m[1], m[6], m[7]
        rows.append({'province':province.upper(), 'poverty_sep_2025_pct':float(sep.replace(',','.')), 'poverty_mar_2026_pct':float(mar.replace(',','.'))})
    assert indexes == list(range(1,39)), indexes
    assert len(rows) == 39 and rows[-1]['province'] == 'INDONESIA'
    return rows

def write_extract():
    pdfs = list((ROOT/'data/external/sources').glob('*.pdf'))
    assert len(pdfs) == 1
    rows = extract(pdfs[0])
    out = ROOT/'data/external/poverty_bps_table8.csv'
    with out.open('w', newline='', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows

if __name__ == '__main__':
    print(f'Extracted {len(write_extract())} rows from BPS PDF table 8.')
