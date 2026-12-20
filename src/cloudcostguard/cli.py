"""Command line demo: python -m cloudcostguard.cli"""
from .data_gen import generate_daily_costs, generate_instances
from .detect import detect_anomalies, evaluate
from .rightsize import recommend


def main():
    flagged = detect_anomalies(generate_daily_costs())
    print("=== Anomaly detection ===")
    print(evaluate(flagged))
    print(flagged[flagged["is_anomaly"]][["date", "service", "cost", "z_score"]].to_string(index=False))

    rec = recommend(generate_instances())
    print("\n=== Right-sizing ===")
    print(f"Instances to downsize: {(rec['action'] == 'downsize').sum()}")
    print(f"Estimated monthly saving: ${rec['monthly_saving'].sum():,.2f}")


if __name__ == "__main__":
    main()
