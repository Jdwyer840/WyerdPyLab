# Extendable web scraper algorithm (pseudocode only)
#
# Common packages to consider:
# - requests or httpx: HTTP requests
# - beautifulsoup4 (bs4): HTML parsing
# - lxml: optional fast parser backend
# - urllib.robotparser: robots.txt checks
# - tenacity: optional configurable retries
# - pydantic: optional validation of extracted records
# - pytest with responses/respx: testing parsers and HTTP behavior
#
# Design for extension:
# - Fetcher: transport, headers, timeouts, retries, and per-host throttling.
# - Parser: extracts records and links; register implementations by site/type.
# - Pipeline: validates, transforms, enriches, and stores records.
# - Scheduler: provides seed URLs and determines crawl order.
#
# ALGORITHM
#
# 1. Load configuration
#    - Read seed URLs, allowed domains, user agent, timeout, and crawl limits.
#    - Configure rate limits, retry policy, output adapter, and parser registry.
#    - Keep secrets and site-specific settings out of source code.
#
# 2. Initialize
#    - Create a URL queue from the seed URLs and an empty set of visited URLs.
#    - Initialize fetcher, parser registry, storage pipeline, and crawl statistics.
#
# 3. Crawl while the queue has URLs and configured limits are not reached
#    - Dequeue, normalize, and canonicalize a URL; skip it if already visited.
#    - Enforce allowed-domain, path, depth, and page-count rules.
#    - Check robots.txt; identify the scraper with its configured user agent.
#    - Apply per-host delay/rate limiting before making a request.
#    - Fetch with a timeout and bounded retries for transient failures.
#    - Handle HTTP errors; verify the content type and record failures.
#    - Select the suitable parser from the registry and parse the response.
#    - Validate and normalize extracted records, then run pipeline transforms.
#    - Send records to the storage adapter (for example JSONL, CSV, or a database).
#    - Resolve discovered links relative to the page; enqueue eligible unseen URLs.
#    - Mark the URL visited and update statistics.
#
# 4. Finish
#    - Flush and close storage resources, including when an error interrupts crawling.
#    - Report pages fetched, records saved, URLs skipped, and errors encountered.
#
# EXTENSION AND SAFETY NOTES
# - Keep fetching, parsing, scheduling, and storage independent and replaceable.
# - Put site-specific selectors in separate parser implementations.
# - Deduplicate canonical URLs and records; test using saved HTML fixtures and mocks.
# - Prefer official APIs when available; respect site terms, robots rules, and access
#   controls. Do not overwhelm sites or collect sensitive data unnecessarily.