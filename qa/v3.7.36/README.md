# DealFinder QA — v3.7.36

Public synthetic-only QA for the Next.js collection detail route. It contains no production page models, product records, offers, prices, affiliate credentials, private ROOT, or database snapshots.

The workflow builds 196 static routes (28 collection slugs x 7 market/language variants), runs TypeScript checks, and compares each generated Next.js fragment against its independent synthetic PHP-reference HTML using parsed DOM tokens. It is not evidence of live production parity.
