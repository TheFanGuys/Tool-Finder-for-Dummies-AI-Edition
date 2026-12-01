# Live destination check

HTTP attempts: **121,407 of 121,407** catalog records.
Responded: **110,532**; confirmed 404/410 after GET fallback: **2,800**; blocked, timed out, or otherwise inconclusive: **8,075**.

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
