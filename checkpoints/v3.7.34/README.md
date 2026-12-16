# DealFinder v3.7.34 — QA checkpoint

Date: 16 December 2026. Production baseline remains v3.7.33 until the user installs and confirms the patch.

## Public source / CI references
- Next source branch: `staffyouandus-creator/dealfinder-next`, `work/v3.7.34-category-index`.
- Source commit: `eb3b6f21a349891ee93cf43710e0013bdd14676e`.
- Synthetic CI branch: `staffyouandus-creator/dealfinder-qa`, `qa/v3.7.34-category-index`.
- Synthetic CI run: `49753980964`, success; 14 Chromium fixture cases. No private catalogue model or production ROOT was published.
- Dependency-only artifact used for the private local build: `v3734-node22-linux-dependencies`, retention 1 day; contains pinned public npm dependencies only.

## Private real-source validation (not published)
- User-supplied v3.7.33 ROOT ZIP: 8,560 entries, ZIP integrity pass, SHA-256 `9cefae10e3c0be42f414afd8228b8efc08340aeb7f88d400cf9299eed90dd04f`.
- Internal release manifest confirms v3.7.33.
- Original `app/templates/portal-catalog.php` preimage matches the candidate manifest.
- Real-source model capture: 7 locales/markets, 36 category cards per market.
- Next.js 16.5.1 typecheck and production static build pass.
- Private compiler: 7/7 static route variants; Next/PHP DOM token equality.
- Real-source Chromium fragment comparisons: 21/21 DOM, pixel, links and image checks (7 locales × 3 viewports: 375/768/1280).
- Full-document DOM/SEO comparisons: 21/21, including canonical, hreflang, robots and JSON-LD.
- Route regression probes: /categorie/ (200), category detail (200), invalid category (404), /collezioni/ (200), /offerte/ (200), home (200). Home check compares status and metadata, not its intentionally dynamic hero order.
- PHP bridge: 14 assertions; PHP lint passed.

## Release state
The private installable patch contains 5 files (2 replacements, 3 additions), plus an exact rollback for the 2 replacements. It updates only the release manifest to 3.7.34. No SQL/DDL, CSS/JS, URL, rewrite or SEO-source changes. The private model input, Next `out/`, `.next/`, node_modules, ROOT and local configuration are excluded from public GitHub.

The candidate is prepared but not deployed. The next step is user-controlled installation and production smoke validation. The overall Next.js replatform is not declared complete: v3.7.34 migrates the first complete public route, `/categorie/`, while the remaining route migrations stay in the frozen replatform phase.
