# Phase 1.1: Event Ingestion Module — Ready to Build

## Status
✓ **Foundation complete** — Directory structure, documentation, decisions locked in  
→ **Next**: Implement Phase 1.1

## What We're Building

**Goal**: Define and validate cloud cost events. Establish the contract that everything else depends on.

**Data Flow** (this phase):
```
Event JSON Input
       ↓
  [SCHEMA]  — TypedDict: event_id, timestamp, amount, service, account, etc.
       ↓
  [VALIDATE] — Type checking, required fields, constraints (amount > 0, etc.)
       ↓
  [PRODUCE] — Generator that creates deterministic synthetic events
       ↓
  [QUEUE]   — Simple in-memory list/deque
       ↓
  Valid Events → Ready for Phase 2
```

## Files to Create

```
ingest/
├── __init__.py                          (already exists, has docstring)
├── event-schema/
│   ├── __init__.py
│   ├── events.py                       Event TypedDicts and constraints
│   └── validators.py                   Validation logic
├── event-producer/
│   ├── __init__.py
│   ├── synthetic.py                    Deterministic event generator
│   └── fixtures.py                     Test data generators
└── validator/
    ├── __init__.py
    └── service.py                      Main validation service
```

## Event Schema

A cost event looks like this:

```python
{
    "event_id": "evt-20240101-us-east-1-ec2-001",  # Unique ID (dedup key)
    "timestamp": 1704067200,                        # Unix timestamp (event time, not arrival)
    "cost_usd": 125.47,                             # Amount (must be > 0)
    "usage_units": 744,                             # e.g., hours for compute
    "service": "EC2",                               # Service name
    "account_id": "123456789012",                   # AWS account
    "region": "us-east-1",                          # Region
    "resource_type": "t3.medium",                   # e.g., instance type
    "resource_id": "i-0abcd1234efgh5678",          # e.g., instance ID
    "cost_center": "engineering",                   # Team/org (may be absent initially)
    "tags": {"environment": "prod", "app": "api"}, # Metadata
}
```

## Acceptance Criteria (Tests)

After Phase 1.1 is complete, these tests must pass:

### Schema Tests
- [ ] Valid event passes validation
- [ ] Event with negative cost rejected
- [ ] Event with missing required field rejected
- [ ] Event with invalid timestamp rejected
- [ ] Event with non-numeric amount rejected
- [ ] Event with service="" rejected

### Producer Tests
- [ ] Synthetic producer generates valid events
- [ ] Same seed produces same sequence (deterministic)
- [ ] Events have unique IDs
- [ ] Timestamps are in valid range
- [ ] Can generate 1000 events without error

### Queue Tests
- [ ] Queue stores events
- [ ] Can retrieve events in order
- [ ] Queue size is correct
- [ ] Can iterate over events

### Integration Tests
- [ ] Produce → Validate → Queue → Query works end-to-end
- [ ] Invalid event is rejected, not queued
- [ ] Can list all queued events
- [ ] Can find event by ID

## Why This Design

**TypedDict over dataclass?**  
- Explicitly matches JSON schema we'll receive
- Can be converted to/from dict easily
- Type hints work with mypy

**Separate validation?**  
- Business logic (validation rules) is independent of data structure
- Easy to change validation without changing schema
- Can be tested without HTTP

**Synthetic producer?**  
- No AWS credentials needed
- Reproducible (same seed = same events)
- Can test with known patterns (spikes, seasonality, etc.)

**In-memory queue?**  
- No external dependencies
- Perfect for single-threaded processing
- Later we'll swap with persistent queue (but interface stays same)

## How to Validate Completion

```bash
# Install test dependencies
pip install -r requirements.txt

# Run tests
pytest tests/unit/test_ingest.py -v

# Validation should show:
# ✓ test_schema_valid_event
# ✓ test_schema_rejects_negative_cost
# ✓ test_schema_rejects_missing_field
# ✓ test_producer_deterministic
# ✓ test_queue_stores_and_retrieves
# ✓ ... (all tests pass)
```

## Files to Review Before Starting

1. `docs/decisions.md` — D2 (in-memory queue), D3 (simulated), D4 (Python)
2. `docs/failure-modes.md` — F5 (bad event data), F3 (out-of-order)
3. `docs/roadmap.md` — Phase 1.1 acceptance criteria

## Ready to Build?

**Before proceeding, confirm:**
- [ ] You understand the event schema
- [ ] You understand what validation rules we need
- [ ] You understand why we're doing this before Phase 2
- [ ] You're ready to write tests first, then implementation

---

**Type "ready" when you want to start Phase 1.1 implementation.**
