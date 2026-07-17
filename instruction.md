An Apache-style access log is at /app/access.log. Parse it and write a summary
report as a JSON object to the absolute path /app/report.json. The object must
have exactly these three keys:

1. Write /app/report.json containing a single JSON object with exactly the keys
   "total_requests", "unique_ips", and "top_path" (no other keys).
2. "total_requests" (integer): the number of non-empty request lines in the log.
3. "unique_ips" (integer): the number of distinct client IP addresses, where the
   client IP is the first whitespace-separated field of each line.
4. "top_path" (string): the request target (the path between the HTTP method and
   the protocol in the quoted request line, e.g. "/index.html") that appears in
   the most request lines. If two or more paths tie, choose the lexicographically
   smallest.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
