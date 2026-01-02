# Development Roadmap

This document outlines the sequence of module development, dependencies, and validation criteria.

## Phase 1: Foundation (Modules: Ingest, Storage Basics)

**Goal**: Establish a working data pipeline. Events in → Events persisted and queryable.

### Ingest Module (Deliverable 1.1)
- [ ] Define event schema (cost event, usage event, policy event)
- [ ] Implement validator (type checking, required fields, constraints)
- [ ] Create event producer (generate synthetic events)
- [ ] Implement in-memory event queue
- [ ] Write unit tests for validation

**Acceptance**:
- Can ingest 1000 events without errors
- Duplicate IDs are detected
- Invalid events are rejected with reason
- Can list/query ingested events

---

### Storage Layer (Deliverable 1.2)
- [ ] Define event schema (what's persisted)
- [ ] Implement file-based event log (append-only)
- [ ] Implement in-memory snapshot cache
- [ ] Implement cache invalidation strategy
- [ ] Write integration tests (ingest → storage → query)

**Acceptance**:
- Events are persisted to disk
- Can query events by ID, timestamp range, source
- Process restart doesn't lose events
- Can replay all events to reconstruct state

---

## Phase 2: Real-Time Processing (Modules: Stream Processor)

**Goal**: Handle messy data (duplicates, late, out-of-order).

### Deduplication (Deliverable 2.1)
- [ ] Implement event ID tracking
- [ ] Implement duplicate detection
- [ ] Define TTL for dedup (how long do we remember old IDs?)
- [ ] Write tests: send same event 10x, assert counted once

**Acceptance**:
- Duplicate events are silently dropped
- Legitimate retries (same ID, new data) are... rejected (for now; we'll refine this)

---

### Windowing & Aggregation (Deliverable 2.2)
- [ ] Define window types (1 min, 1 hour, 1 day)
- [ ] Implement aggregation (sum cost, count events, by dimension)
- [ ] Handle late-arriving events (recompute affected windows)
- [ ] Implement watermarks (know when window is closed)
- [ ] Write tests: late event updates historical window correctly

**Acceptance**:
- Can aggregate events by time window
- Late events (up to 24h) recompute the correct window
- Watermarks prevent aggregates from drifting

---

### Replay Mechanism (Deliverable 2.3)
- [ ] Implement replay from event log
- [ ] Recompute all aggregates from scratch
- [ ] Verify results match original (deterministic)
- [ ] Write integration test: replay matches forward pass

**Acceptance**:
- Replay from day 1 to present produces identical state to forward processing
- Can use replay to validate logic changes

---

## Phase 3: Attribution & Context (Modules: Attribution)

**Goal**: Understand *why* costs changed, not just that they changed.

### Cost Mapping (Deliverable 3.1)
- [ ] Define cost center / team mapping
- [ ] Implement mapper (event → cost center)
- [ ] Write tests for mapping logic

**Acceptance**:
- Each cost event is mapped to exactly one team
- Unmapped events go to "unallocated"

---

### Baseline & Correlation (Deliverable 3.2)
- [ ] Compute rolling average (7-day)
- [ ] Compute percentiles (10th, 50th, 90th)
- [ ] Implement seasonal adjustment (day-of-week)
- [ ] Write tests: baseline matches historical pattern

**Acceptance**:
- Baseline for day D matches average of days D-7 to D-1
- Seasonal factors are correct (weekday > weekend)

---

## Phase 4: Anomaly Detection (Modules: Anomaly)

**Goal**: Separate real problems from normal variation.

### Detectors (Deliverable 4.1)
- [ ] Implement Z-score detector (actual vs baseline)
- [ ] Implement percentile detector (is spend in top 5%?)
- [ ] Implement rate-of-change detector (how fast is it growing?)
- [ ] Write tests for each detector

**Acceptance**:
- Z-score correctly identifies outliers
- False positive rate < 5% on normal data
- True positive rate > 80% on synthetic anomalies

---

### Severity & Alerting (Deliverable 4.2)
- [ ] Define severity levels (info, warning, critical)
- [ ] Implement severity score (based on detection methods)
- [ ] Implement alert rule (if severity > threshold, alert)
- [ ] Write tests: normal data doesn't alert, anomalies do

**Acceptance**:
- Severity scores are monotonic (higher = worse)
- Alerts are deterministic (same input → same alert)

---

## Phase 5: Forecasting (Modules: Forecasting)

**Goal**: Predict future spend with uncertainty quantified.

### Baseline Models (Deliverable 5.1)
- [ ] Implement naive forecast (repeat last 7 days)
- [ ] Implement linear regression (trend)
- [ ] Implement seasonal decomposition (additive)
- [ ] Write tests for each model

**Acceptance**:
- Forecast is smooth (doesn't spike randomly)
- MAPE (mean absolute percentage error) < 15% on validation set

---

### Confidence Intervals (Deliverable 5.2)
- [ ] Compute prediction error distribution
- [ ] Compute 80% and 95% confidence bands
- [ ] Write tests: actual values fall within bands 95% of time

**Acceptance**:
- 95% bands are wider than 80% bands
- Bands widen when uncertainty is high

---

## Phase 6: Policy Engine (Modules: Policy)

**Goal**: Define and enforce spend policies safely.

### Rules & Evaluation (Deliverable 6.1)
- [ ] Define policy rule format (if-then-else, conditions on spend)
- [ ] Implement evaluator (test each rule against state)
- [ ] Implement dry-run mode (log what would happen, don't act)
- [ ] Write tests: rules evaluate correctly

**Acceptance**:
- Can write a rule "if team spend > $10k/day, alert"
- Can run rule in dry-run mode
- Evaluation is deterministic

---

### Actions (Deliverable 6.2)
- [ ] Define action types (alert, scale-down, notify, auto-approve)
- [ ] Implement action executor (audit logging)
- [ ] Implement guards (can't scale below minimum)
- [ ] Write tests: actions execute safely

**Acceptance**:
- Actions are logged before execution
- Guards prevent unsafe actions
- All actions are reversible (dry-run, then confirm)

---

## Phase 7: API Layer (Modules: API)

**Goal**: Expose insights and controls to users.

### Query Routes (Deliverable 7.1)
- [ ] GET /cost (current spend by team)
- [ ] GET /cost/history (historical spend)
- [ ] GET /anomalies (current anomalies)
- [ ] GET /forecast (predicted spend)
- [ ] Write integration tests

**Acceptance**:
- All routes return consistent JSON
- Responses are within 100ms (cached data)

---

### Admin Routes (Deliverable 7.2)
- [ ] POST /policies (define new policy)
- [ ] PUT /policies/{id} (update policy)
- [ ] DELETE /policies/{id} (remove policy)
- [ ] POST /policies/{id}/dry-run (test policy)
- [ ] Write integration tests with auth

**Acceptance**:
- Policies are validated before acceptance
- Dry-run doesn't modify state
- All policy changes are logged

---

## Phase 8: Infrastructure & Operations (Modules: Infra, Scripts)

**Goal**: Make the system reproducible and testable at scale.

### Docker & Compose (Deliverable 8.1)
- [ ] Create Dockerfile
- [ ] Create docker-compose.yml
- [ ] Write startup scripts
- [ ] Document how to run locally

**Acceptance**:
- `docker-compose up` starts the system
- All services healthy after 10 seconds
- Can ingest events and query API

---

### Seed Data & Load Test (Deliverable 8.2)
- [ ] Implement seed script (generates 1 week of data)
- [ ] Implement backfill script (if reprocessing needed)
- [ ] Implement load test (1000 events/sec for 1 hour)
- [ ] Write performance benchmarks

**Acceptance**:
- Seed script produces deterministic data
- Load test completes without errors
- P99 latency stays under 10ms at 1k events/sec

---

## Validation & Review Points

After each phase, we will:

1. **Run full test suite** (unit + integration)
2. **Review code** (clarity, comments, tradeoffs)
3. **Verify contracts** (inputs/outputs match spec)
4. **Load test** (scale and stability)
5. **Document** (what worked, what didn't, why)

---

## Timeline Estimate

- **Phase 1**: 2-3 hours (foundation)
- **Phase 2**: 3-4 hours (real-time processing)
- **Phase 3**: 2-3 hours (attribution)
- **Phase 4**: 2-3 hours (anomalies)
- **Phase 5**: 2-3 hours (forecasting)
- **Phase 6**: 2-3 hours (policy)
- **Phase 7**: 2-3 hours (API)
- **Phase 8**: 1-2 hours (infra + ops)

**Total**: ~16-24 hours of focused engineering

---

**Status**: Ready to start Phase 1.
