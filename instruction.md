You have an Apache-style access log at `/app/access.log`. Parse it and produce a JSON report at `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

1. `total_requests` — an integer counting every request line in the log.
2. `unique_ips` — an integer counting the distinct client IP addresses.
3. `top_path` — a string giving the most-requested URL path (e.g. `"/index.html"`). If there is a tie, any of the tied paths is acceptable.

No other keys are required. Write the file as valid JSON with no surrounding text.
