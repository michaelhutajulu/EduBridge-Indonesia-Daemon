"""Functional tests against the real Streamlit client and the offline export."""
from pathlib import Path
import argparse, csv, json, time
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def check(browser,url,proof=None):
    started=time.monotonic()
    page=browser.new_page(viewport={'width':1440,'height':960},accept_downloads=True)
    page.set_default_timeout(12000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    offline=url.startswith('file:')
    if offline: page.context.set_offline(True)
    page.goto(url)
    def client():
        if not offline:
            page.locator('iframe').last.wait_for()
            c=page.frames[-1]
        else:
            c=page.main_frame
        c.locator('.land').wait_for()
        return c
    c=client()
    print('Render', 'HTML' if offline else 'Streamlit',round(time.monotonic()-started,2),'s',flush=True)
    def shot(key):
        if not proof:return
        page.wait_for_timeout(180)
        page.screenshot(path=str(proof/(key+'.png')))
    def choose(i):
        c.locator(f'.nav [data-page="{i}"]').click()
    def act(k):
        c.locator('[data-act="'+k+'"]').first.click()
    def download(k,n):
        with page.expect_download(timeout=5500) as ev:act(k)
        d=ev.value
        with open(d.path(),encoding='utf-8-sig') as f: rows=list(csv.reader(f))
        assert len(rows)==n+1 and all(len(row)==len(rows[0]) for row in rows)
        return rows
    assert c.locator('[data-geo]').count()==38
    assert '77,91%' in c.locator('.kpis').inner_text()
    shot('01_nasional')
    download('data',38)
    for value in ['dropout_sma_pct','dropout_smk_pct','poverty_mar_2026_pct','sma_students_per_teacher','smk_students_per_teacher','aps_16_18_pct']:
        c.select_option('#metric',value)
        assert c.locator('.focus').inner_text() not in ('','NaN')
    c.locator('[data-geo="KALIMANTAN TENGAH"]').hover()
    assert 'Kalimantan Tengah' in c.locator('#tooltip').inner_text()
    c.locator('[data-geo="KALIMANTAN TENGAH"]').click()
    assert c.input_value('#province')=='KALIMANTAN TENGAH'
    act('zoom0');assert c.locator('.land').get_attribute('viewBox').split()[2]=='480'
    act('zoom2');act('more');assert c.locator('.rankList button').count()==38
    choose(1)
    c.locator('#scaleChart .point').first.wait_for()
    assert c.locator('#povertyChart .point').count()==38
    c.locator('[data-val="SMK"]').click()
    assert '0,652' in c.locator('main').inner_text()
    shot('02_eksplorasi')
    c.locator('#distribution summary').click()
    assert 'Papua Tengah' in c.locator('#distribution').inner_text()
    assert c.locator('#distribution tbody tr').count()==3
    c.locator('#distribution tbody').scroll_into_view_if_needed()
    shot('05_distribusi')
    c.locator('#distribution summary').click()
    c.locator('[data-sort="nama"]').click()
    assert c.locator('#regionTable tbody button').first.inner_text()=='Aceh'
    act('regions');act('none');act('apply')
    assert c.locator('.empty').count()==0 and 'Belum ada provinsi' in c.locator('main').inner_text()
    act('regions');c.fill('#query','Yogyakarta')
    c.locator('.pick:visible input').first.check();act('apply')
    assert 'minimal tiga' in c.locator('main').inner_text()
    assert download('exportFilter',1)[1][0]=='DI YOGYAKARTA'
    act('reset')
    c.locator('#scaleChart .point').first.wait_for()
    assert c.locator('#scaleChart .point').count()==38
    choose(2)
    for prov in ['PAPUA TENGAH','DI YOGYAKARTA','PAPUA SELATAN']:
        c.select_option('#province',prov)
        assert c.input_value('#province')==prov
    assert 'N/A' in c.locator('main').inner_text()
    assert c.locator('.parity').count()==7
    c.select_option('#compare','SUMATERA UTARA')
    c.select_option('#province','PAPUA PEGUNUNGAN')
    assert 'Sumatera Utara' in c.locator('table').first.inner_text()
    assert len(download('exportProfile',2))==3
    shot('03_profil')
    c.locator('.parity').first.scroll_into_view_if_needed()
    shot('06_gender')
    choose(3);act('base')
    assert '89,38' in c.locator('#result').inner_text()
    shot('04_prioritas')
    c.fill('#num0','59')
    assert c.locator('#ranking').count()==0 and c.locator('.warn').is_visible()
    c.fill('#num1','26');assert c.locator('#ranking tbody tr').count()==38
    c.fill('#num2','-1');assert c.locator('.warn').is_visible()
    act('base')
    ref=list(csv.DictReader((ROOT/'reports/preliminary_priority_scenarios.csv').open()))
    for t in ['SMA','SMK']:
        c.locator(f'[data-val="{t}"]').click()
        for i,sc in enumerate(['baseline','access_only_emphasis','retention_emphasis']):
            c.locator(f'[data-group="preset"][data-val="{i}"]').click()
            rows=download('exportRank',38)
            actual={row[0]:dict(zip(rows[0],row)) for row in rows[1:]}
            reference=[r for r in ref if r['school_type']==t and r['scenario']==sc]
            assert len(actual)==len(reference)==38
            for r in reference:
                a=actual[r['province']]
                assert int(a['peringkat'])==int(r['rank']) and abs(float(a['skor'])-float(r['score']))<1e-7
    c.select_option('#rFilter','PAPUA TENGAH')
    assert download('exportRank',1)[1][15]=='2'
    act('clearRank')
    c.locator('[data-group=limit][data-val="5"]').click()
    assert c.locator('#ranking tbody tr').count()==5
    c.locator('#ranking tbody button').first.click()
    assert c.input_value('#province')=='PAPUA PEGUNUNGAN'
    act('method');assert 'Dukcapil' in c.locator('#modal').inner_text()
    act('close')
    for w,h in [(1440,960),(768,1024),(375,812)]:
        page.set_viewport_size({'width':w,'height':h})
        for i in range(4):
            choose(i);page.wait_for_timeout(100)
            assert c.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(i,w)
            assert c.evaluate('document.querySelector("main").innerText.includes("NaN")') is False
            if w==375: shot('hp_'+str(i))
            if w==768 and i==1: shot('tablet')
    page.reload()
    c=client()
    assert c.locator('.kpis .kpi').count()==4
    assert not errors,errors
    print('PASS', 'offline' if offline else 'server','| 4 views x 3 widths, 228 score/rank regressions, CSV, filters, empty states, map, zoom, source, reset, reload. JS exceptions:',len(errors),flush=True)
    page.close()
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--url',default='http://127.0.0.1:8501')
    ap.add_argument('--browser')
    ap.add_argument('--screens',action='store_true')
    a=ap.parse_args()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=a.browser,headless=True)
        print('Chromium',b.version,flush=True)
        check(b,a.url,ROOT/'docs/qa' if a.screens else None)
        check(b,(ROOT/'EduBridge.html').as_uri())
        b.close()
