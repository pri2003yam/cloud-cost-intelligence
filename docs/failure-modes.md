# Failure Modes & Mitigations

This document identifies ways the system can fail and how we defend against each.

## F1: Duplicate Events

**Symptom**: Same event (same ID, timestamp, amount) processed twice → costs counted twice.

**Root Causes**:
- Cloud provider sends duplicate (exactly-once delivery not guaranteed)
- Consumer retries on network error
- Manual replay (backfill)

**Mitigation**:
- **Deduplication stage** in stream processor
- Maintain event ID → (amount, timestamp) set
- If ID already seen recently, skip
- Careful: must not drop *legitimate* retries (e.g., same event ID with different amount)

**Test**: Send same event 10 times; assert cost counted once.

---

## F2: Late-Arriving Data

**Symptom**: Event arrives 2 hours after it occurred → aggregates for that time window are incomplete/wrong.

**Root Causes**:
- Network delay
- Cloud provider clock skew
- Batch job processing delay

**Mitigation**:
- **Windowing strategy**: Use event timestamp, not arrival time
- **Allowed lateness**: Accept events up to 24 hours late; recompute affected windows
- **Watermarks**: Track progress; know when a window is "closed"
- **Snapshots**: Emit intermediate results, mark as "provisional" until window closes

**Test**: Ingest event from yesterday; assert it updates the correct historical window, not today's.

---

## F3: Out-of-Order Events

**Symptom**: Event E2 arrives before E1, even though E1 occurred first → time-series is scrambled.

**Root Causes**:
- Multiple data sources with different latencies
- Parallel processing

**Mitigation**:
- **Order by event timestamp, not arrival time** (see F2)
- **Windowing absorbs disorder**: All events in a window are aggregated regardless of arrival order
- **Replay capability**: If logic changes, replay all events in correct order

**Test**: Ingest events in reverse order; assert final aggregates are correct.

---

## F4: Partial Data Loss (Source Outage)

**Symptom**: AWS Cost Explorer API unreachable for 1 hour → gap in cost data.

**Root Causes**:
- Cloud provider outage
- Network partition
- Authentication failure

**Mitigation**:
- **Separate concerns**: Ingest layer doesn't fail entire system if one source fails
- **Per-source tracking**: Mark which sources have reported recently
- **Alerting**: Alert ops if a source stops reporting
- **Backfill capability**: Run backfill job after source recovers
- **State preservation**: Keep running on partial data; don't crash

**Test**: Simulate source outage (stop producing events); assert system keeps running, alerts fire.

---

## F5: Bad Event Data (Schema Violation)

**Symptom**: Event missing required field, or field is negative cost → system crashes or produces garbage.

**Root Causes**:
- Cloud provider API change
- Bug in producer code
- Malformed input

**Mitigation**:
- **Validation**: Check schema, types, constraints *before* processing
- **Rejection**: Bad events go to a dead-letter queue, not into main pipeline
- **Logging**: Log every rejected event (what was wrong, why)
- **Monitoring**: Alert if rejection rate spikes

**Test**: Send events with missing fields, invalid types, negative costs; assert all rejected, none crash system.

---

## F6: State Corruption (Concurrent Writes)

**Symptom**: Two threads update cost aggregate simultaneously → lost update or race condition.

**Root Causes**:
- Concurrent event processing (if we add threads later)
- Lack of locking
- Non-atomic updates

**Mitigation**:
- **Single-threaded initially**: No concurrency, no races
- **Atomic operations**: When we parallelize, use immutable state or locks
- **Version vectors**: Track state version; reject stale writes
- **Snapshots**: Periodically persist consistent state

**Test**: (Deferred until we add concurrency)

---

## F7: Cost Anomaly False Positives

**Symptom**: Normal usage variation triggers "spend spike" alert → alert fatigue, ignored alerts.

**Root Causes**:
- Baseline too low
- Seasonality not modeled (e.g., higher spend on weekdays)
- Insufficient confidence interval

**Mitigation**:
- **Statistical rigor**: Use percentiles, not simple moving average
- **Seasonal adjustment**: Model day-of-week, time-of-month effects
- **Tunable thresholds**: 95th percentile for production, 80th for dev
- **Baseline burn-in**: Don't alert on first week of data

**Test**: Generate normal data with expected variation; assert <5% of days alert.

---

## F8: Policy Action Cascade (Unintended Consequences)

**Symptom**: Policy triggers action (scale down) that causes service degradation → business impact.

**Root Causes**:
- Rule is too aggressive
- Doesn't consider dependencies
- No dry-run before action

**Mitigation**:
- **Dry-run mode**: Evaluate rules, log what *would* happen, don't execute
- **Staged rollout**: Start with alerting only; add actions after validation
- **Guards**: Each action has prerequisites (e.g., can't scale down below minimum)
- **Audit trail**: Log every action, who approved, what happened after

**Test**: Add rule "if spend > $5/min, scale down"; validate it logs intent but doesn't auto-execute.

---

## F9: Persistence Layer Failure

**Symptom**: Database is down → system can't save state; events are lost.

**Root Causes**:
- Database crash
- Disk full
- Network partition

**Mitigation**:
- **Write-ahead logging**: Log events to disk before processing
- **In-memory buffer**: Keep recent state in memory even if persistent store is down
- **Graceful degradation**: Keep running, warn that persistence is offline
- **Replay on recovery**: When store comes back, replay events from log

**Test**: (Will implement with storage layer)

---

## F10: Forecast Drift (Model Assumptions Break)

**Symptom**: Forecast model trained on old data; new deployments change cost pattern → forecast is wrong.

**Root Causes**:
- Feature launch (new service consumes more)
- Infrastructure change (instance type swap)
- Seasonal change not in training data

**Mitigation**:
- **Continuous monitoring**: Track prediction error; alert if diverging
- **Retraining schedule**: Retrain models weekly or on-demand
- **Uncertainty bands**: Wider confidence intervals account for drift
- **Expert override**: Humans can adjust forecast if they see structural change

**Test**: (Will implement with forecasting module)

---

## Fault Tolerance Principles

1. **Fail fast, recover gracefully**: Better to reject bad data than silently corrupt state.
2. **Observability**: Every failure is logged with context for debugging.
3. **Isolation**: Failure in one module doesn't crash the system.
4. **Audit trail**: All decisions and state changes are persisted.
5. **Testability**: Each failure mode has a corresponding test.

---

**Next: See `roadmap.md` for the development schedule and order of implementation.**
