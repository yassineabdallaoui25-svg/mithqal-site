"""Privacy (21/12/2026): links such as /salary-calculator/?b=9000 prefill a calculator. This puts a tiny inline script just
BEFORE the AdSense tag on every page: it keeps the inputs in window.mqQuery (read by the calculators) and removes them from
the address, so AdSense, Google Ads and Analytics never see an amount. Campaign parameters stay in the address.
Idempotent. Run after any generator that rebuilds pages, before asset_version.py:
    python3 _tools/clean_url.py
"""
import glob
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), '..')
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
CODE = ('<!--mq-q--><script>(function(l){window.mqQuery=l.search;if(!l.search)return;try{var u=new URL(l.href),c=0;'
        'Array.from(u.searchParams.keys()).forEach(function(k){'
        'if(!/^(utm_\\w+|gclid|gbraid|wbraid|dclid|gclsrc|gad_\\w+|srsltid|_gl|fbclid|app|mqdebug)$/.test(k)){u.searchParams.delete(k);c=1}});'
        'if(c)history.replaceState(null,"",u)}catch(e){}})(location)</script><!--/mq-q-->')
OLD = re.compile(r'<!--mq-q-->.*?<!--/mq-q-->', re.S)
n = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/social/' in f or '/node_modules/' in f:
        continue
    s = open(f, encoding='utf-8').read()
    t = OLD.sub('', s)
    if t.count(ADS) == 1:
        t = t.replace(ADS, CODE + ADS)
    if t != s:
        open(f, 'w', encoding='utf-8').write(t)
        n += 1
print('ok', n, 'pages')
