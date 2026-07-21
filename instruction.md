An Apache-style web server access log is located at `/app/access.log`. Analyze the traffic and parse the log file to generate a JSON summary report at `/app/report.json`.

The JSON report must contain the following top-level keys:
- `total_requests`: The total number of request lines in `/app/access.log` (integer).
- `unique_ips`: The number of unique client IP addresses (integer).
- `top_path`: The requested URL path with the highest request count (string).

Success Criteria:
1. `/app/report.json` exists, is valid JSON, and contains all required keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` matches the total number of request lines in `/app/access.log`.
3. `unique_ips` matches the count of unique client IP addresses in `/app/access.log`.
4. `top_path` matches the requested path with the highest frequency in `/app/access.log`.
