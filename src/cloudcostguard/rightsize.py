"""Right-sizing recommendations for under-used virtual machines."""
import pandas as pd

HOURS_PER_MONTH = 730


def recommend(instances: pd.DataFrame, cpu_threshold: float = 40.0) -> pd.DataFrame:
    """Suggest halving vCPUs where p95 CPU is below the threshold.

    Halving is safe if p95 CPU stays under ~80% afterwards:
    new_util = cpu_p95 * 2 (same load on half the cores).
    """
    df = instances.copy()
    df["projected_util"] = df["cpu_p95"] * 2
    can_shrink = (df["cpu_p95"] < cpu_threshold) & (df["projected_util"] < 80) & (df["vcpu"] > 2)
    df["recommended_vcpu"] = df["vcpu"].where(~can_shrink, df["vcpu"] // 2)
    df["monthly_saving"] = 0.0
    df.loc[can_shrink, "monthly_saving"] = df["hourly_cost"] / 2 * HOURS_PER_MONTH
    df["action"] = can_shrink.map({True: "downsize", False: "keep"})
    return df.round(2)
