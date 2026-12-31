# Ready-set survey v2 - deployment receipt

Date: 2026-12-31 18:27 CET, redeployed 2026-12-31 18:34 CET. No export key and no secret maps in this file.

## Live

- Survey: https://research-first-human-eval-v2-antydizajns-projects.vercel.app/
- Also assigned: https://research-first-human-eval-v2.vercel.app/
- Vercel project: research-first-human-eval-v2 (prj_g8uqpjZh6vYdYpDSCG9i6IyHfiqG), team antydizajns-projects, separate from the v1 project research-first-human-eval.
- Deployment: dpl_2vMbpUnfqgNsduHzwf1zrri1vjHq, target production, readyState READY, region fra1, deployment URL https://research-first-human-eval-v2-qnzvi9w9q-antydizajns-projects.vercel.app/, aliases research-first-human-eval-v2.vercel.app and research-first-human-eval-v2-antydizajns-projects.vercel.app. Previous deployment: dpl_EDfE78HxCkYBtawiCEL7pCzejAkn.
- Deployed runtime files from human-eval-v2-app/: index.html, items.json, package.json, api/gold.js, api/submit.js, api/export.js.

## Storage and environment

- Blob store: research-first-human-eval-v2-ratings (store_RE0omjSeiNuOyOrZ), private, region fra1, connected to the v2 project at creation.
- BLOB_READ_WRITE_TOKEN was created by the store connection (encrypted, production/preview/development), not entered manually. Value not read or recorded here.
- Production-only sensitive env vars set: GOLD_JSON (64 entries, keys V2R001-V2R064 matching items.json), ARM_MAP_JSON (64 entries, same keys), EXPORT_KEY (randomly generated, handed to Paulina separately, not in this file).
- Secret maps stayed in /tmp and in Vercel env only: not in the deployed files, not in this receipt.
- SSO protection: disabled (enabled false). Password protection: disabled. Public raters need no Vercel login.

## Verification (live, 2026-12-31)

- GET / : 200, 10674 bytes, sha256 4b24de4c2ec68fadfb801d754b73604f4291043817848378a9637603a93add66, byte-identical to local index.html.
- GET /items.json : 200, 64 records, V2R001 to V2R064.
- Playwright mobile viewport 390x844 (~/workspace/tools/playwright-check/v2-click-test.mjs), rater code test-v2-mybu5l1n: answer judgement selected (Poprawna), reveal enabled, gold revealed non-empty with source link, answer buttons locked after reveal, gold judgement selected (Tak), save succeeded, progress 0/64 to 1/64, message Zapisano, no horizontal scroll. CLICK_TEST_PASS. Gold and save buttons were tapped via touchscreen coordinates after scrollIntoView, because locator click hit pointer-intercept timeouts in mobile emulation; earlier buttons used normal clicks. One console 404 (favicon) only.
- A first successful click run (test-v2-mybu57x2) also saved one rating; both test ratings are excluded from export.
- Export: GET /api/export without key 401, with wrong key 401, with EXPORT_KEY 200. Coverage: records_total 64, records_with_2plus_raters 0, ratings_total 0, excluded_test_or_invalid 2, raters []. CSV format also 200.
- Kappa: export pairwise_cohen_kappa is empty until real (non-test) raters rate overlapping records, which is expected now. Kappa math verified on a synthetic 2-rater CSV via kappa.py: n=8, agreement 0.750, kappa 0.6, matching the hand-computed value.

## Known issues, fixed after deploy

- README.md and README.pl.md now describe 64 records in both languages and carry licence attribution. kappa.py prints the denominator as 64. No favicon: browsers log one 404. Cosmetic.

## Redeploy verification (live, 2026-12-31 18:34 CET)

- Redeploy of the same 6 runtime files (index.html with the licence attribution footer, items.json, package.json, api/gold.js, api/submit.js, api/export.js) to the same project research-first-human-eval-v2, target production. Env vars GOLD_JSON, ARM_MAP_JSON, EXPORT_KEY and the Blob store were not changed; no key value was read or recorded.
- Deployment dpl_2vMbpUnfqgNsduHzwf1zrri1vjHq reached readyState READY with both aliases assigned.
- GET / : 200, 10806 bytes, sha256 63741943eca577b36a57a623556d90073277ca175c091f8b2a1a6d6c3b515773, byte-identical to local index.html, licence attribution footer present.
- GET /items.json : 200, 64 records, V2R001 to V2R064, sha256 97e1b0dd42b0cac1230095bffe36255a1bc19ab985584aad1d5a7ad92b18a3d7.
- Playwright mobile viewport 390x844 (~/workspace/tools/playwright-check/v2-click-test.mjs), rater code test-v2-mybufevl, one record (V2R043): answer judgement selected (Poprawna), reveal enabled, gold revealed non-empty with source link, answer buttons locked after reveal, gold judgement selected (Tak), save succeeded, progress 0/64 to 1/64, message Zapisano, no horizontal scroll. CLICK_TEST_PASS. One console 404 (favicon) only. This test rating is excluded from export like the earlier test ratings.
- Export: GET /api/export without key 401.
