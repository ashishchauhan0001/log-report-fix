# Log Report

The file `/app/access.log` contains an Apache-style HTTP access log.
Parse it and produce a **JSON summary report** at `/app/report.json`.

## Success Criteria

The report **must** satisfy every condition below:

1. The output file is written to **`/app/report.json`** and is valid JSON.
2. The JSON object contains a key **`total_requests`** (integer) — the total number of log lines that represent an HTTP request.
3. The JSON object contains a key **`unique_ips`** (integer) — the count of distinct client IP addresses seen in the log.
4. The JSON object contains a key **`top_path`** (string) — the request path (e.g. `/index.html`) that appears most frequently. If there is a tie, any of the tied paths is acceptable.

No other keys are required, but extra keys are allowed.
