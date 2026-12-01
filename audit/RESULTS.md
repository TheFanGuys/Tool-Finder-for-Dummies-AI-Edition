# Live destination check

Initial HTTP attempts: **121,407 of 121,407** catalog records. After 14 redundant URL variants were removed, the catalog contains **121,393** records.
Among current catalog records: **110,519 responded**, **2,800 returned 404/410 after GET fallback**, and **8,074 were blocked, timed out, or otherwise inconclusive**.

URLs with a responding redirect: **18,184**. Redirects are listed in [redirects.json](redirects.json) for review; they are not automatically substituted.

Confirmed 404/410 responses are listed in [broken-links.json](broken-links.json). A 404 can still be a temporary or access-dependent response, so review a replacement before changing the catalog.

## HTTP responses

| Response | Count |
| --- | ---: |
| 200 | 110,063 |
| 403 | 4,440 |
| 404 | 2,770 |
| URLError | 2,487 |
| 202 | 284 |
| TimeoutError | 250 |
| 503 | 241 |
| 204 | 142 |
| 429 | 132 |
| RemoteDisconnected | 83 |
| 500 | 79 |
| 502 | 49 |
| 520 | 49 |
| ConnectionResetError | 43 |
| 401 | 40 |
| 402 | 31 |
| 410 | 30 |
| 400 | 29 |
| 521 | 23 |
| 530 | 22 |
| 301 | 16 |
| 526 | 13 |
| 523 | 13 |
| 302 | 10 |
| 405 | 8 |
| 525 | 8 |
| 303 | 6 |
| 409 | 5 |
| 418 | 5 |
| 203 | 5 |

An HTTP response only tests availability at check time. It does not validate descriptions, categories, instructions, images, safety, or whether another website uses the tool. A 403, 429, timeout, or anti-bot response is inconclusive.

Normal browsing withholds the 2,800 confirmed 404/410 URLs. The audit keeps them for replacement review. Source-page metadata filled 7,176 short descriptions; 12,721 still need a description review. Illustrations, instructions, category fit, and independently verified use examples remain separate editorial checks.
