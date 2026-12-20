"""Anomaly detection using a robust (median/MAD) rolling z-score.

Why median/MAD instead of mean/std? A single huge spike inflates the mean and
std, which hides the spike itself. Median and MAD are barely affected by
outliers, so spikes stand out clearly.
"""
import numpy as np
import pandas as pd


def _robust_z(series: pd.Series, window: int) -> pd.Series:
    # Rolling stats use only PAST days (shift(1)) so today's value never
    # contaminates its own baseline.
    past = series.shift(1)
    med = past.rolling(window, min_periods=window // 2).median()
    mad = (past - med).abs().rolling(window, min_periods=window // 2).median()
    # 1.4826 makes MAD comparable to a standard deviation for normal data.
    return (series - med) / (1.4826 * mad.replace(0, np.nan))


def detect_anomalies(df: pd.DataFrame, window: int = 14, threshold: float = 3.5) -> pd.DataFrame:
    """Flag days whose cost deviates strongly from the recent per-service baseline.

    Input columns: date, service, cost. Returns the same rows + z_score, is_anomaly.
    """
    out = df.sort_values(["service", "date"]).copy()
    out["z_score"] = out.groupby("service")["cost"].transform(lambda s: _robust_z(s, window))
    out["is_anomaly"] = out["z_score"] > threshold  # only cost INCREASES matter
    return out.reset_index(drop=True)


def evaluate(df_flagged: pd.DataFrame) -> dict:
    """Precision/recall against the injected ground truth (synthetic data only)."""
    truth = df_flagged["is_injected_anomaly"]
    pred = df_flagged["is_anomaly"]
    tp = int((truth & pred).sum())
    fp = int((~truth & pred).sum())
    fn = int((truth & ~pred).sum())
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return {"tp": tp, "fp": fp, "fn": fn,
            "precision": round(precision, 3), "recall": round(recall, 3)}
