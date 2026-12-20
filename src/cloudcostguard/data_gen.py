"""Synthetic data generators.

Real billing exports (AWS CUR, Azure Cost Mgmt) are private, so we simulate
data with the same shape. A fixed random seed makes results reproducible.
"""
import numpy as np
import pandas as pd

SERVICES = ["compute", "storage", "database", "network"]


def generate_daily_costs(days: int = 90, seed: int = 42) -> pd.DataFrame:
    """Daily cost per service with weekly seasonality and injected spikes.

    Returns columns: date, service, cost, is_injected_anomaly (ground truth).
    """
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2026-01-01", periods=days, freq="D")
    base = {"compute": 400, "storage": 120, "database": 250, "network": 80}
    rows = []
    for service in SERVICES:
        for i, d in enumerate(dates):
            weekly = 1.0 + 0.15 * np.sin(2 * np.pi * i / 7)  # weekly cycle
            noise = rng.normal(0, 0.04 * base[service])
            rows.append([d, service, base[service] * weekly + noise, False])
    df = pd.DataFrame(rows, columns=["date", "service", "cost", "is_injected_anomaly"])

    # Inject a few known spikes so we can measure detection quality.
    for _ in range(6):
        idx = int(rng.integers(20, len(df)))
        df.loc[idx, "cost"] *= float(rng.uniform(2.5, 4.0))
        df.loc[idx, "is_injected_anomaly"] = True
    return df


def generate_instances(n: int = 40, seed: int = 7) -> pd.DataFrame:
    """Fake fleet of VMs with CPU utilisation (p95) and hourly price."""
    rng = np.random.default_rng(seed)
    vcpus = rng.choice([2, 4, 8, 16, 32], size=n)
    return pd.DataFrame({
        "instance_id": [f"i-{k:04d}" for k in range(n)],
        "vcpu": vcpus,
        "hourly_cost": vcpus * 0.048,          # ~ $0.048 per vCPU-hour
        "cpu_p95": np.clip(rng.beta(2, 4, size=n) * 100, 3, 99),
    })
