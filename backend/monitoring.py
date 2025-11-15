from prometheus_client import Counter, Gauge
CTX_QUERIES = Counter('context_queries_total', 'Total context queries')
CTX_FAILURES = Counter('context_failures_total', 'Total context failures', ['reason'])
CTX_COMPACTION_CHARS = Gauge('context_compaction_chars', 'Compaction output character count')
