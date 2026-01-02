"""
Stream processor module: Real-time event processing.

Responsibilities:
- Handle late-arriving events (recompute affected windows)
- Deduplicate events
- Aggregate by time windows and dimensions
- Emit summaries to downstream modules
"""
