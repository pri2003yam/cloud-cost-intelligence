# Architecture Decisions

This document records key choices, alternatives considered, and tradeoffs.

## D1: Sequential Module Development (Not Big Bang)

**Decision**: Build and test one module at a time, establishing clear contracts before moving downstream.

**Why**: 
- Reduces integration risk
- Makes debugging tractable (isolation)
- Allows pausing/feedback between modules
- Each module can be validated independently

**Alternative**: Build entire system at once
- Pro: See full system behavior early
- Con: Hard to debug; failures cascade; unclear which module is wrong

**Tradeoff**: Takes longer up-front to see the system run, but faster to debug and iterate.

---

## D2: In-Memory Event Queue (For Now)

**Decision**: Use a simple list/deque for event buffering during initial development.

**Why**:
- No external dependencies (no Kafka, Redis yet)
- Behavior is deterministic and easy to test
- Real persistence comes later with explicit design

**Alternative**: Use a message broker (Kafka, RabbitMQ)
- Pro: Scales to millions of events/sec; durable; decouples producers/consumers
- Con: Adds operational complexity; hard to debug

**Tradeoff**: Current approach is fine for single-threaded prototyping. We'll add persistence and async when needed.

---

## D3: Simulated Events, Not Real AWS

**Decision**: All events are generated locally; no real AWS credentials or API calls.

**Why**:
- No cost; no account compromise risk
- Reproducible; same seed produces same events
- Focused on system logic, not cloud SDK integration
- Real integrations are a wrapper around this core

**Alternative**: Pull real cost data from AWS Cost Explorer API
- Pro: Real data surface
- Con: Slow, expensive, tied to specific cloud provider

**Tradeoff**: Current approach is pure. If needed, wrap the system with AWS adapters later.

---

## D4: Python (Not Go, Rust, Java)

**Decision**: Use Python 3.11+ with minimal external dependencies.

**Why**:
- Fast to write and iterate
- Excellent for data processing (numpy, pandas-ready later)
- Readable; code is documentation
- Matches the problem domain (data engineering, analytics)

**Alternative**: Go or Rust
- Pro: Compiled; fast; great for distributed systems
- Con: Overkill for this phase; slower iteration

**Tradeoff**: Python may need optimization later. For correctness and clarity, it's the right choice now.

---

## D5: No Framework (Flask/FastAPI Yet)

**Decision**: Implement API by hand (HTTP + routing), no web framework initially.

**Why**:
- Understand HTTP and routing explicitly
- No "magic" hiding the real logic
- Minimal dependencies
- Can add Flask/FastAPI cleanly once core logic is stable

**Alternative**: Use FastAPI from day one
- Pro: Async-ready; automatic OpenAPI docs
- Con: Hides routing logic; overkill if we don't need async yet

**Tradeoff**: Will be slightly verbose. But clarity > convenience now.

---

## D6: Event-Sourcing for Auditability

**Decision**: Store raw events forever; derive state from replaying events.

**Why**:
- Complete audit trail (who did what, when, why)
- Can replay to recompute state if logic changes
- Supports "what-if" scenarios
- Natural fit for cost & policy decisions

**Alternative**: Store only computed snapshots
- Pro: Smaller storage footprint
- Con: Can't answer "what changed my policy decision yesterday?" without events

**Tradeoff**: Event log grows; we'll need archival/TTL policy later.

---

## D7: State Separation: Hot vs. Cold Data

**Decision**: Recent state is in-memory (cache); older state is in persistent storage.

**Why**:
- API latency: hot queries are instant
- Resilience: persistent store survives process crashes
- Scalability: cache can be distributed later

**Alternative**: Everything in persistent store; query on demand
- Pro: Single source of truth
- Con: Latency; complexity

**Tradeoff**: Need to keep cache and store consistent. We'll implement invalidation strategy later.

---

## D8: Synchronous Processing (Initially)

**Decision**: Events are processed sequentially, blocking on each stage.

**Why**:
- Easier to reason about state
- Debugging is simpler
- Errors don't hide in async tasks
- Good enough for initial throughput targets

**Alternative**: Async/await or true parallelism
- Pro: Higher throughput; non-blocking
- Con: Harder to debug; race conditions; state consistency is complex

**Tradeoff**: We'll add async when throughput demands it. Start simple.

---

## D9: No Real-Time ML (Stateless Baselines)

**Decision**: Use statistical baselines (e.g., rolling average, percentiles) for anomaly detection and forecasting.

**Why**:
- Interpretable; no black boxes
- Fast to compute
- Easy to test and debug
- Sufficient for cost anomalies (smooth signal, not high-frequency)

**Alternative**: Deep learning models
- Pro: Captures complex patterns
- Con: Needs lots of data; hard to debug; "why did it alert?" is unclear

**Tradeoff**: May miss subtle patterns. Better to have simple, understandable detection first.

---

## D10: Policy Engine as Expression Evaluator

**Decision**: Policies are expressed as simple rules evaluated sequentially, not a full rules engine (Drools, etc.).

**Why**:
- Rules are human-readable (Python or structured data)
- Auditable: each rule's match/action is logged
- Fast; no overhead
- Extensible without complexity

**Alternative**: Rete network or specialized rules engine
- Pro: Optimized for many rules; sophisticated matching
- Con: Overkill; hidden evaluation logic; harder to debug

**Tradeoff**: Current approach doesn't scale to thousands of rules, but we're not there.

---

## D11: Minimal Concurrency (Single-Threaded Process)

**Decision**: One Python process, no threads or multiprocessing initially.

**Why**:
- No race conditions or locks needed
- State is simple (one writer, one reader)
- Easier to test
- GIL doesn't matter
- Can scale horizontally later (multiple processes)

**Alternative**: Multithreaded or async event loop
- Pro: Can handle multiple requests concurrently
- Con: Introduces synchronization complexity early

**Tradeoff**: Single-threaded limits throughput. Add concurrency when benchmarks say we need it.

---

## D12: Thin API, Thick Business Logic

**Decision**: API routes are thin (parse input, call business logic, format output). All intelligence is in modules.

**Why**:
- Business logic is testable without HTTP
- Routes are easy to change (add gRPC, GraphQL later)
- Logic is language-agnostic
- Clear separation of concerns

**Alternative**: Business logic embedded in routes
- Pro: Faster to write initially
- Con: Hard to test; hard to reuse; locks us into HTTP

**Tradeoff**: Slightly more boilerplate. But worth it for flexibility.

---

**Next: See `failure-modes.md` for what can go wrong and how we'll defend against it.**
