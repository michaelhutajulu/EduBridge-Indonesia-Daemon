"""Create a self-contained Streamlit tree from a narrow allow-list. Never publish anything."""
from pathlib import Path
import sys,shutil,hashlib,argparse
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.analytics.core import INPUTS,load

def write_manifest(dest):
    manifest=dest/'MANIFEST_SHA256.txt'
    paths=sorted(p for p in dest.rglob('*') if p.is_file() and p!=manifest and '__pycache__' not in p.parts)
    manifest.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(dest).as_posix()+'\n' for p in paths),encoding='utf-8',newline='\n')

def copy(rel,dest,new=None):
    source=ROOT/rel
    if source.is_symlink() or not source.resolve().is_relative_to(ROOT):
        raise ValueError('Sumber tidak valid')
    target=dest/(new or rel)
    target.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(source,target)

def prepare(dest,dataset=False):
    load()
    if dest.exists() and any(dest.iterdir()):
        raise SystemExit('Folder tujuan terisi. Pilih folder baru agar karya sebelumnya tetap utuh.')
    dest.mkdir(exist_ok=True,parents=True)
    for n in INPUTS:copy('data/processed/'+n,dest)
    for n in ['DATA_SOURCES.md','DATA_DICTIONARY.md','GEO_AUDIT.md','education_inventory.csv','geospatial_inventory.csv','input_inventory.csv','education_crosscheck.csv']:
        copy('docs/'+n,dest)
    for n in ['data/external/geospatial/DATA_LICENSE.md','data/external/education/README.md','scripts/verify.py']:
        copy(n,dest)
    if dataset:
        copy('data/processed/province_map_crosswalk.csv',dest)
        copy('data/external/poverty_bps_table8.csv',dest)
        copy('docs/DATASET_README.md',dest,'README.md')
        for n in ['scores.csv','stability_SMA.csv','stability_SMK.csv','TEMUAN.md']:
            copy('reports/eda/'+n,dest)
    else:
        for n in ['.streamlit/config.toml','dashboard.py','docs/LICENSE_PLOTLY.txt','tests/test_engine.py','reports/preliminary_priority_scenarios.csv','docs/METODE.md']:
            copy(n,dest)
        for n in sorted((ROOT/'src').rglob('*')):
            if n.is_file() and n.suffix in ['.py','.js','.css','.ttf'] or n.name=='OFL.txt':
                copy(n.relative_to(ROOT),dest)
        copy('docs/RUNTIME_README.md',dest,'README.md')
        deps=[x for x in (ROOT/'requirements.txt').read_text().splitlines() if x and not x.startswith(('pypdf','openpyxl'))]
        (dest/'requirements.txt').write_text('\n'.join(deps)+'\n',encoding='utf8')
        (dest/'.gitignore').write_text('.venv/\n__pycache__/\n*.pyc\n.env*\n.streamlit/secrets.toml\nEduBridge.html\n',encoding='utf8')
        (dest/'.gitattributes').write_text('* -text\n',encoding='utf8')
    write_manifest(dest)
    print('Paket siap:',dest.name)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--dataset',action='store_true')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    prepare(args.output or (ROOT/('dataset-baru' if args.dataset else 'deploy-baru')),args.dataset)
