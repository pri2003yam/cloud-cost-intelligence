# Architecture Overview

## System Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (Routes, Admin)                 │
│              (Query insights, manage policies)               │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│              Decision & Action Layer                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ Policy Engine (Rules, Evaluation, Controlled Actions) │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│            Insight Generation Layer                          │
│  ┌──────────────────┐ ┌──────────────────┐ ┌─────────────┐ │
│  │ Attribution      │ │ Anomaly Detection│ │ Forecasting │ │
│  │ (Why costs)      │ │ (What's abnormal)│ │ (What's next)│ │
│  └──────────────────┘ └──────────────────┘ └─────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│            Real-Time Processing Layer                        │
│  ┌──────────────────┐ ┌──────────────────┐ ┌─────────────┐ │
│  │ Windowing        │ │ Aggregation      │ │ Dedup       │ │
│  │ (Time slices)    │ │ (Roll-ups)       │ │ (Cleanup)   │ │
│  └──────────────────┘ └──────────────────┘ └─────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│               Ingestion & Validation Layer                   │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ Event Schema (Contracts)                               │ │
│  │ Event Producer (Sources)                               │ │
│  │ Validator (Correctness)                                │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│            Persistence & Caching Layer                       │
│  ┌──────────────────┐ ┌──────────────────┐ ┌─────────────┐ │
│  │ Events (Log)     │ │ State (Snapshots)│ │ Cache       │ │
│  │ (Raw data)       │ │ (Aggregates)     │ │ (Hot data)  │ │
│  └──────────────────┘ └──────────────────┘ └─────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

```
Simulated Cloud Events
        │
        ▼
   [INGEST]
   ├─ Validate schema
   ├─ Reject bad events
   └─ Enqueue valid events
        │
        ▼
   [STREAM PROCESS]
   ├─ Deduplicate (same event ID → drop)
   ├─ Handle late data (recompute windows)
   ├─ Aggregate by dimension (service, account, team)
   └─ Emit summaries to downstream
        │
        ▼
   [ATTRIBUTE]
   ├─ Map cost to cost centers
   ├─ Correlate usage with deployments
   └─ Build baseline expectations
        │
        ▼
   [DETECT ANOMALIES]
   ├─ Compare actual vs. baseline
   ├─ Compute severity scores
   └─ Raise alerts if thresholds breached
        │
        ▼
   [FORECAST]
   ├─ Model trend, seasonality
   ├─ Quantify uncertainty
   └─ Update confidence intervals
        │
        ▼
   [POLICY ENGINE]
   ├─ Evaluate rules (if spend > budget, then...)
   ├─ Plan actions (scale down, send alert, etc.)
   └─ Execute with audit trail
        │
        ▼
   [API]
   ├─ Query current state
   ├─ Query history
   └─ Manage policies (admin)
        │
        ▼
   [STORAGE]
   ├─ Persist events
   ├─ Update snapshots
   └─ Cache hot results
```

## Module Responsibilities

| Module | Input | Output | Key Logic |
|--------|-------|--------|-----------|
| **Ingest** | Raw cloud events (JSON) | Valid events | Schema validation, rejection |
| **Stream** | Events (possibly late/dup) | Aggregates, state updates | Windowing, dedup, buffering |
| **Attribution** | Aggregates + metadata | Cost per dimension | Mapping rules, correlation |
| **Anomaly** | Historical + current cost | Severity scores, alerts | Statistical tests, baselines |
| **Forecast** | Historical cost time-series | Future spend, confidence bands | Time-series models, uncertainty |
| **Policy** | Spend state + rules | Actions, decisions | Rule evaluation, action planning |
| **API** | User queries + policy changes | JSON responses | CRUD, auth, audit logging |
| **Storage** | State updates | Persisted/cached state | Event log, snapshots, indexes |

## Key Design Principles

1. **Separation of Concerns**: Each module has a clear input/output contract.
2. **Explicit Over Implicit**: Logic is visible; magic is avoided.
3. **Correctness First**: Better to be slow and right than fast and wrong.
4. **Observability**: Every decision is logged and traceable.
5. **Testable**: Modules are independent; unit tests mock their dependencies.

---

**Next: See `decisions.md` for why we made specific architecture choices.**
