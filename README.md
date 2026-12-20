# CloudCostGuard

**Cloud cost anomaly detection and right-sizing** — 3SVK Season 4 (Cloud Engineering track), powered by Adaption Labs.

Author: Embadi Akash (IIIT Sri City, ECE) · akashvarma8897@gmail.com

## Problem
Teams often find out about cloud cost spikes (a runaway job, a misconfigured autoscaler) only when the monthly bill arrives. Many VMs are also over-provisioned and quietly waste money.

## Solution
1. **Anomaly detection**: a rolling robust z-score (median + MAD) per service flags unusual cost increases using only past data.
2. **Right-sizing**: finds VMs with low p95 CPU and recommends halving vCPUs when it is safe, with an estimated monthly saving.
3. **REST API + CLI + Docker + CI**, so it is deployable like a real cloud service.

## Architecture
```
 billing data ──> detect.py (robust z-score) ──┐
 VM metrics   ──> rightsize.py ────────────────┼──> FastAPI (api.py) ──> Docker ──> any cloud
 (synthetic / your CSV)   adaption_adapter.py ─┘          ^
                                                      GitHub Actions CI
```

## Quick start (Windows, PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:PYTHONPATH="src"
python -m cloudcostguard.cli        # CLI demo
pytest -q                           # tests (expect: 3 passed)
uvicorn cloudcostguard.api:app --reload   # API at http://127.0.0.1:8000/docs
```

## Docker
```
docker build -t cloudcostguard .
docker run -p 8000:8000 cloudcostguard
```

## API
| Method | Path | Purpose |
|---|---|---|
| GET | /health | liveness check |
| GET | /demo/anomalies | detection on synthetic data + precision/recall |
| POST | /anomalies | detect on your own `[{date, service, cost}]` records |
| GET | /demo/rightsizing | downsize recommendations + savings |

## Results (synthetic data, seed 42)
Precision 1.0, recall 1.0 on injected spikes; about 27 of 40 VMs flagged for downsizing. Caveat: synthetic data is easier than real billing data, so this is a proof of concept, not a production claim.

## Adaption Labs
`adaption_adapter.py` is an optional integration point (set `ADAPTION_API_KEY` in a local `.env`). Fill it in using the official Adaption docs.

## Limitations & future work
Real billing exports (AWS CUR / Azure), seasonality beyond weekly cycles, memory/network metrics for right-sizing, alerting (email/Slack).

## Paper
See [`docs/RESEARCH_PAPER.md`](docs/RESEARCH_PAPER.md).

## License
MIT
