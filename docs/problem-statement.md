# Problem Statement

## The Challenge

Large organizations spend hundreds of thousands to millions of dollars monthly on cloud infrastructure. Yet most have:

1. **Reactive Cost Management**: They see the bill at month-end, too late to act.
2. **Attribution Blind Spots**: They know *how much* was spent, not *why* or *what caused changes*.
3. **Noisy Signals**: Cost data arrives late, out of order, with duplicates and gaps. Baseline variability is often larger than the anomalies we want to catch.
4. **Policy Enforcement Gaps**: Rules are manual or crude. Actions (scaling down, terminating resources) are risky without proper safeguards.
5. **Forecast Uncertainty**: Simple linear extrapolation doesn't account for seasonality, platform changes, or feature launches.

## What This System Does

A **Cloud Cost Intelligence & Control System** that:

- **Ingests** continuous cost and usage events from (simulated) cloud providers
- **Processes** messy, late, duplicate data in real-time using windowing and deduplication
- **Attributes** costs to services, features, deployments, and teams
- **Detects** abnormal behavior with statistical rigor
- **Forecasts** future spend with uncertainty bounds
- **Enforces** budget policies through controlled, auditable actions
- **Persists** all state and decisions for compliance and learning

## Real-World Constraints We Model

1. **Late-Arriving Data**: Events can arrive hours or days after they occurred.
2. **Duplicates**: The same event can be delivered multiple times.
3. **Out-of-Order**: Events arrive in unpredictable sequence.
4. **Partial Failures**: Some data sources fail temporarily; the system must heal.
5. **Noisy Signals**: Normal usage variation can dwarf anomalies; statistical rigor is essential.
6. **Governance**: Every decision must be auditable and reversible.

## Why This Matters for Engineering

This project demonstrates:

- How to design systems that tolerate real-world data quality issues
- How to separate concerns (ingestion → processing → attribution → decision-making)
- How to quantify uncertainty and act despite it
- How to make systems observable and debuggable
- How to balance engineering pragmatism with correctness

---

**This is not a cost dashboard. This is a decision-making system.**
