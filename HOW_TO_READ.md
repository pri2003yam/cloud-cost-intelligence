# How to Read This Project

## Start Here

1. **README.md** - Project overview and phases
2. **docs/problem-statement.md** - Why we're solving this problem
3. **docs/architecture.md** - How the system is organized
4. **docs/decisions.md** - Why we made specific choices
5. **docs/failure-modes.md** - What can go wrong and how we prevent it
6. **docs/roadmap.md** - Development schedule and acceptance criteria

## Understanding the System

### The Question We Answer
**"Why did our cloud costs spike, what's abnormal about it, what should we do, and why did we do that?"**

### The Data Pipeline
```
Raw Cloud Events
        ↓
   [INGEST]  — Validate structure
        ↓
   [PROCESS] — Handle duplicates, late data, out-of-order
        ↓
   [AGGREGATE] — Summarize by time window and dimension
        ↓
   [ATTRIBUTE] — Map costs to teams/services
        ↓
   [DETECT] — Statistical anomaly detection
        ↓
   [FORECAST] — Predict future spend with uncertainty
        ↓
   [POLICY] — Evaluate rules, plan actions
        ↓
   [EXECUTE] — Act with audit trail
        ↓
   [PERSIST] — Store everything forever
```

### Module Responsibilities

| Module | What It Does | Key Input | Key Output |
|--------|-------------|-----------|------------|
| **ingest** | Accept and validate events | JSON events | Valid event objects |
| **stream-processor** | Handle messy data | Raw events (possibly late/dup) | Deduplicated, windowed aggregates |
| **attribution** | Map costs to owners | Aggregates | Cost by team/service |
| **anomaly** | Detect problems | Historical + current cost | Severity scores, alerts |
| **forecasting** | Predict future | Cost time-series | Forecast + confidence bands |
| **policy-engine** | Decide what to do | Rules + spend state | Actions (alert, scale, etc.) |
| **api** | Expose to users | User queries | JSON responses |
| **storage** | Persist everything | State updates | Durable events + snapshots |

## Development Sequence

We build modules in order, not randomly. Each phase has:
- **Clear acceptance criteria** (tests that pass = ready to move on)
- **Independent tests** (module works without downstream being complete)
- **Explicit contracts** (input/output format defined before implementation)

### Phase 1: Foundation (Ingest + Storage)
*Goal: Events in → Persisted and queryable*

### Phase 2: Real-Time Processing
*Goal: Handle duplicates, late arrivals, out-of-order*

### Phase 3: Attribution
*Goal: Understand cost ownership*

### Phase 4: Anomaly Detection
*Goal: Separate signal from noise*

### Phase 5: Forecasting
*Goal: Predict with uncertainty*

### Phase 6: Policy Engine
*Goal: Decide and act safely*

### Phase 7: API Layer
*Goal: Expose everything over HTTP*

### Phase 8: Operations
*Goal: Docker, load testing, production readiness*

## Design Philosophy

1. **Correctness First** — Better slow and right than fast and wrong
2. **Explicit Over Implicit** — Code is clear; no hidden behavior
3. **Testable by Design** — Modules are independent; easy to unit test
4. **Observable** — Every decision is logged and traceable
5. **Minimal Magic** — No frameworks until we need them; understand what's happening

## Key Constraints We Model

- **Late-arriving data**: Events arrive 24+ hours after they occurred
- **Duplicates**: Same event delivered multiple times (different systems)
- **Out-of-order**: Events don't arrive in sequence
- **Partial failures**: Some data sources fail temporarily
- **Noisy signals**: Normal variation is larger than anomalies we want to catch

## What This Is NOT

- Not a dashboard (no UI—focus is backend logic)
- Not real AWS integration (simulated events only)
- Not production-ready without ops work (Phase 8)
- Not a rules engine (simple if-then-else policies)
- Not machine learning (statistical baselines)

## Key Files to Understand Structure

### Documentation (Read First)
- `docs/problem-statement.md` — Context and business case
- `docs/architecture.md` — System design
- `docs/decisions.md` — Why we chose each approach
- `docs/failure-modes.md` — Edge cases and defenses

### Code Structure (Build Later)
- `ingest/event-schema/` — Event definitions and validators
- `stream-processor/` — Windowing, deduplication, aggregation
- `attribution/` — Cost mapping logic
- `anomaly/` — Detection algorithms
- `forecasting/` — Predictive models
- `policy-engine/` — Rule evaluation
- `api/` — HTTP routes
- `storage/` — Persistence layer
- `tests/` — Unit and integration tests

## Quick Reference: Decisions

**Why Python?**  
Fast iteration, readable, good for data processing.

**Why single-threaded?**  
Simplicity, clear state, easier to test. Add async when needed.

**Why in-memory queue?**  
No dependencies yet. Add Kafka/Redis later if needed.

**Why simulated events?**  
Reproducible, no AWS credentials, focused on logic not cloud SDKs.

**Why event-sourced?**  
Audit trail, replay capability, can recompute when logic changes.

**Why no web framework?**  
Understand HTTP routing explicitly. Add Flask/FastAPI when needed.

**Why statistical baselines?**  
Interpretable, debuggable, no black boxes. Better than ML for cost (smooth signal).

**Why separate ingest/process/attribute/detect?**  
Clear responsibilities. Easy to test. Can scale each independently later.

---

## How to Use This Project

1. **Read the docs** (all of them—they're the blueprint)
2. **Understand the contracts** (what each module inputs/outputs)
3. **Look at the roadmap** (which phase to build next)
4. **Run tests** (ensures everything works)
5. **Deploy** (Phase 8)

The code comes last. The thinking comes first.
