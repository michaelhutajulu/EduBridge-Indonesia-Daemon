"""Verify stored SHA-256 checksums without extra dependencies."""
import hashlib
from pathlib import Path
def verify(root):
    root=root.resolve()
    lines=(root/'MANIFEST_SHA256.txt').read_text(encoding='utf8').splitlines()
    seen=set()
    for line in lines:
        digest,name=line.split('  ',1)
        p=(root/name).resolve()
        if not p.is_relative_to(root) or p in seen or not p.is_file():
            raise SystemExit('Berkas tidak valid atau hilang: '+name)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
            raise SystemExit('Isi berkas telah berubah: '+name)
        seen.add(p)
    if not seen:
        raise SystemExit('Manifest kosong')
    print(f'PASS SHA-256 | {len(seen)} berkas dalam {root.name}')
if __name__=='__main__':verify(Path(__file__).resolve().parents[1])
