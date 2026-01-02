# Cloud Cost Intelligence & Control System

A production-style distributed system for monitoring, understanding, and controlling cloud infrastructure costs in near real-time.

## Overview

This project demonstrates backend engineering principles through a complete system that:

- **Ingests** continuous cloud cost and usage events (simulated)
- **Processes** messy, real-world data (duplicates, late arrivals, out-of-order)
- **Attributes** costs to services, features, and teams
- **Detects** abnormal spend behavior with statistical rigor
- **Forecasts** future costs with uncertainty quantified
- **Enforces** budget policies through controlled, auditable actions
- **Persists** all state and decisions for compliance and learning

**Not a dashboard.** A decision-making system.

## Key Characteristics

### Production-Oriented
- Clear separation of concerns (ingestion → processing → attribution → decisions)
- Explicit error handling and failure modes
- Comprehensive audit logging
- Testable, observable, debuggable

### Real-World Constraints
- Late-arriving data (events hours after they occurred)
- Duplicates (same event delivered multiple times)
- Out-of-order events (arrive in unpredictable sequence)
- Partial failures (data sources outage)
- Noisy signals (variation larger than anomalies)

### Engineering Discipline
- Correctness over premature optimization
- Clarity over clever code
- Documented tradeoffs for every design decision
- Minimal external dependencies

## Documentation

Start here:

1. **[Problem Statement](docs/problem-statement.md)**: What problem are we solving and why?
2. **[Architecture](docs/architecture.md)**: System layers, data flow, module responsibilities.
3. **[Decisions](docs/decisions.md)**: Why we made specific choices; alternatives considered.
4. **[Failure Modes](docs/failure-modes.md)**: What can go wrong and how we defend against it.
5. **[Roadmap](docs/roadmap.md)**: Development sequence, validation criteria, timeline.

## Project Structure

```
├── ingest/              Event ingestion, validation, schema
├── stream-processor/    Windowing, deduplication, aggregation
├── attribution/         Cost mapping, correlation, baselines
├── anomaly/             Detectors, severity scoring, alerts
├── forecasting/         Models, confidence intervals, drift detection
├── policy-engine/       Rules, evaluation, action execution
├── api/                 HTTP routes, auth, admin controls
├── storage/             Event log, snapshots, caching
├── infra/               Docker, compose, configurations
├── scripts/             Seed data, backfill, load testing
├── tests/               Unit and integration tests
└── docs/                Architecture, decisions, troubleshooting
```

## Getting Started

*(To be filled as we build each phase)*

### Prerequisites
- Python 3.11+
- No external services required (fully self-contained for now)

### Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Start the system
python main.py

# In another terminal, test ingest
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{"event_id": "evt-1", "timestamp": 1672531200, "cost": 100.50, "service": "compute"}'
```

## Development Phases

We build sequentially. Each phase is complete before moving to the next.

### Phase 1: Foundation (Ingest & Storage)
- Event schema and validation
- In-memory and persistent event storage
- Basic query interface

### Phase 2: Real-Time Processing
- Deduplication (handle duplicates)
- Windowing and aggregation (handle late/out-of-order)
- Replay capability (recompute from events)

### Phase 3: Attribution
- Cost mapping (who owns this cost?)
- Baselines and correlation
- Seasonal adjustment

### Phase 4: Anomaly Detection
- Statistical detectors (Z-score, percentile, rate-of-change)
- Severity scoring
- Alert generation

### Phase 5: Forecasting
- Baseline models (naive, linear regression, seasonal)
- Confidence intervals
- Drift detection

### Phase 6: Policy Engine
- Policy rules (if-then-else on spend)
- Action execution (alert, scale, notify)
- Dry-run and audit logging

### Phase 7: API Layer
- Query endpoints (cost, anomalies, forecasts)
- Admin endpoints (policy management)
- Authentication

### Phase 8: Operations
- Docker containerization
- Load testing and benchmarking
- Operational scripts

## Testing

Each module is independently testable. Run tests:

```bash
pytest tests/unit/     # Fast, isolated tests
pytest tests/integration/  # Cross-module tests
pytest -v              # Verbose output
```

## Design Principles

1. **Separation of Concerns**: Each module has a clear input/output contract.
2. **Explicit Over Implicit**: Logic is visible; no hidden behavior.
3. **Correctness First**: Better to be slow and right than fast and wrong.
4. **Observable**: Every decision is logged and traceable.
5. **Testable**: Modules are independent; unit tests mock their dependencies.

## Assumptions & Limitations

**Assumptions**:
- Events are JSON-serializable
- Single-threaded processing (initially)
- In-memory state fits in RAM (for prototyping)
- Simulated events only (no real AWS APIs)

**Limitations**:
- No persistence yet (see Phase 1.2)
- No backpressure handling (see later phases)
- No monitoring/metrics (see Phase 8)
- No UI (focus is backend engineering)

## Contributing

This is a sequential build. Before starting work on a new module:

1. Ensure all tests for prior modules pass
2. Read the module's responsibility in the architecture doc
3. Write tests first (before implementation)
4. Document assumptions and tradeoffs
5. Pause and get feedback before moving upstream

## License

MIT
