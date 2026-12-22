# QA for independently authored adaptations 3.7.46

This is **synthetic public QA only**, not code from the operational application and not release/hosting or production equivalence. There are no provider calls, live accounts, commercial records, secrets, database dumps or private source in the test. The public expected manifest pins the exact curated adapted files and the root README SHA-256. It contains only adapted paths, not original file paths or original hashes.

## Run locally

```sh
bash run.sh /path/to/public-adapted/v3.7.46/
```

Requires Python 3, Node 20+ (built-in test runner), PHP CLI 8.0+ (actual local native evidence PHP 8.4.28; no claim PHP 8.0 execution). No package installation. Run inside a network-denied namespace if available. The approved explicit synthetic commands have no network calls. Optional browser test is separate and not run by this no-dependency gate; generated Composer autoload is likewise not tested.

## Coverage

- Exact adapted manifest paths, sizes, SHA-256, root metadata; no extra files. Static text patterns check recognized keys and URLs (only synthetic endpoints and namespaces allowed), SVG XML structure/safe references, JSON format.
- PHP and JavaScript syntax; fixture PHP logic, JavaScript component logic and synthetic DOM, visual SVG assets, synthetic OpenAPI/standalone contract and local worker behavior.
- These tests cannot establish actual vendor licensing by hash alone, complete secret absence, visual equivalence to a deployed site, PHP8.0 execution, user authorization, provider behavior, cash/price/retention logic, server hosting or migration. The exact application remains in private QA.

## CI installation

Place the non-private gate files under `qa/adapted-subset-v3.7.46/` and the workflow under `.github/workflows/`. Do **not** publish the private folder or the coverage mappings. Fill `canonical-commit.txt` with the verified immutable canonical commit SHA. The workflow fails closed on placeholder. It fetches only exact public Git commits via HTTPS and then runs under network isolation; does not use external Actions, credentials or uploaded artifacts. The original-subset workflow is separate and unchanged. CI logs runner PHP version; no unverified PHP8.0 matrix is represented.
