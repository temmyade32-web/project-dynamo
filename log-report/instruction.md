There is an Apache-style access log at /app/access.log. Analyze the traffic and write a JSON summary report to /app/report.json.

The report must be a single JSON object with exactly these keys:
- "total_requests": the number of non-empty log lines
- "unique_ips": the number of distinct client IP addresses (the first field of each line)
- "top_path": the request path that appears most frequently (the path in the quoted request, e.g. /index.html)

Success criteria:
1. /app/report.json exists and contains valid JSON with the three keys above.
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the count of distinct client IPs in the log.
4. top_path is the most frequently requested path in the log.
