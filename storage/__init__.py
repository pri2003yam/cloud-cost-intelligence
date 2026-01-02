"""
Storage module: Persistence and caching.

Responsibilities:
- Persist raw events (event log)
- Cache hot data (recent state)
- Manage snapshots (computed aggregates)
- Handle recovery from crash
"""
