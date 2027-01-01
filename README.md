# mithqal.ma

Static website for MITHQAL (FR / EN / AR), served by GitHub Pages at https://mithqal.ma.

After changing any page, rebuild the search indexes:

    python3 _tools/build_search.py

Pages built by script (run in this order after editing texts in `_tools/grow_text.py`):

    python3 _tools/asset_version.py --strip   # FIRST: remove ?v= from asset URLs (generators match plain tags)
    node _tools/grow_numbers.js > /tmp/mq_numbers.json
    python3 _tools/grow.py /tmp/mq_numbers.json
    python3 -m http.server 8811 &   # needed by og.py for fonts and images
    python3 _tools/og.py            # share images (assets/og/)
    python3 _tools/build_search.py

When you change cached assets, bump the cache name `V` in `sw.js` so installed copies refresh.

Content lot 1 (net salary by amount + year-end bonus), after any rule change:

    node _tools/lot1_numbers.js > /tmp/mq_lot1.json
    python3 _tools/lot1.py /tmp/mq_numbers.json /tmp/mq_lot1.json
    then og.py (share images) and build_search.py, in that order.

Content lots 2 and 3 (seniority bonus, income tax scale, auto-entrepreneur; family allowances, paid leave, CNSS retirement,
end of contract, direct social aid), then the "keep reading" guide cards on every guide:

    node _tools/lot1_numbers.js > /tmp/mq_lot1.json
    node _tools/lot2_numbers.js > /tmp/mq_lot2.json && python3 _tools/lot2.py /tmp/mq_numbers.json /tmp/mq_lot2.json
    node _tools/lot3_numbers.js > /tmp/mq_lot3.json && python3 _tools/lot3.py /tmp/mq_numbers.json /tmp/mq_lot3.json
    python3 _tools/reads.py /tmp/mq_lot1.json /tmp/mq_lot2.json /tmp/mq_lot3.json
    node _tools/lot6_numbers.js > /tmp/mq_lot6.json && python3 _tools/lot6.py /tmp/mq_numbers.json /tmp/mq_lot6.json   # vignette + rental income tax
    node _tools/lot7_numbers.js > /tmp/mq_lot7.json && python3 _tools/lot7.py /tmp/mq_numbers.json /tmp/mq_lot7.json   # property sale tax + VAT
    node _tools/lot8_numbers.js > /tmp/mq_lot8.json && python3 _tools/lot8.py /tmp/mq_numbers.json /tmp/mq_lot7.json /tmp/mq_lot8.json   # tools for accounting firms (texts: firm_text.py, rules: assets/engine/firm.js; year-end tools: firm_closing_text.py, pcm_text.py, pcm_accounts.txt, assets/engine/closing.js; review tools: firm_review_text.py, assets/engine/review.js); the calendar year is YEAR in lot8.py
    python3 _tools/app_pages.py      # /salary/ and /budget/ sales pages (then grow.py re-inserts the install box)
    python3 _tools/blog_guides.py
    python3 _tools/seniority_ui.py   # ALWAYS after grow.py: seniority-bonus selector on the salary calculator
    python3 _tools/fake_door.py      # ALWAYS after grow.py (grow.py rebuilds the salary calculator and drops it); « PDF bientôt » demand-test button (salary calculator + home loan); --remove to take it off   # « Guides pratiques » list on the blog index
    python3 _tools/og.py --missing && python3 _tools/build_search.py

January 2027 articles (French and Arabic only; texts in articles_jan27_text.py), before quality.py:

    node _tools/articles_jan27_numbers.js > /tmp/mq_jan27.json && python3 _tools/articles_jan27.py /tmp/mq_numbers.json /tmp/mq_jan27.json

Quality (AdSense "low-value content", 24/12/2026): run LAST among the generators, before build_search.py. Never add one page per amount again:

    python3 _tools/quality.py /tmp/mq_numbers.json /tmp/mq_lot1.json

Privacy: after any generator, run `python3 _tools/clean_url.py` (keeps calculator amounts out of the address before Google tags load).

Cache busting: ALWAYS finish with `python3 _tools/asset_version.py` (adds ?v=<hash> to every .js/.css URL),
otherwise visitors keep an old calc.js from the service worker / browser cache and new form fields are ignored.
