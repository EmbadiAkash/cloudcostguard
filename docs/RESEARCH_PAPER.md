# Robust Cost Anomaly Detection and Right-Sizing for Cloud Workloads

**Author:** Embadi Akash, IIIT Sri City

## Abstract
(150 words: problem, method, result, contribution.) Cloud spend spikes are usually discovered late. We present CloudCostGuard, which applies a rolling median/MAD z-score to per-service daily cost and a utilisation-based right-sizing rule. On synthetic billing data with injected spikes it reached precision 1.0 and recall 1.0. (Update with your final numbers.)

## 1. Introduction
Why cloud cost control matters; gap: late detection and over-provisioning.

## 2. Related Work
(Add 4-6 real references: cloud cost management, robust statistics, anomaly detection in time series. Cite only papers you have actually read.)

## 3. Method
### 3.1 Robust rolling z-score
z_t = (x_t - median(past W days)) / (1.4826 * MAD(past W days)); flag if z_t > 3.5. Only past values are used.
### 3.2 Right-sizing rule
Downsize when p95 CPU < 40% and 2 x p95 < 80%.

## 4. Experiments
Dataset (synthetic, seed 42, 90 days, 4 services, 6 injected spikes). Metrics: precision, recall. Compare against a plain mean/std z-score baseline (TODO: run it and add a table).

## 5. Results and Discussion
Table of results; where it fails (spikes in the first window, gradual drift).

## 6. Limitations
Synthetic data; CPU only.

## 7. Conclusion and Future Work

## References
(TODO)
