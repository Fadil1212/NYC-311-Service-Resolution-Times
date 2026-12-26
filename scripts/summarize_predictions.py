"""Aggregate already scored requests. Does not train a model or forecast arrivals."""
from pathlib import Path
import argparse
import pandas as pd

def summarize(df: pd.DataFrame):
    required = {"agency", "complaint", "priority", "probability"}
    if missing := required - set(df.columns):
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("No scored requests.")
    x = df.copy()
    for c in ["agency", "complaint", "priority"]:
        x[c] = x[c].fillna("Unknown").astype(str)
    x["probability"] = pd.to_numeric(x["probability"], errors="raise")
    if not x["probability"].between(0, 1).all():
        raise ValueError("Probabilities must be finite numbers between zero and one.")
    if "id" in x and (x["id"].isna().any() or x["id"].duplicated().any()):
        raise ValueError("Request IDs must be nonmissing and unique if supplied.")
    def aggregate(keys):
        out = x.groupby(keys, dropna=False).agg(
            scored_requests=("probability", "size"),
            expected_prolonged_requests=("probability", "sum"),
            expected_prolonged_rate=("probability", "mean"),
        ).reset_index()
        if "predicted_closure_hours" in x:
            x["predicted_closure_hours"] = pd.to_numeric(x["predicted_closure_hours"], errors="raise")
            if (x["predicted_closure_hours"].dropna() < 0).any():
                raise ValueError("Predicted closure hours must be nonnegative.")
            durations = x.groupby(keys, dropna=False)["predicted_closure_hours"].agg(
                mean_predicted_closure_hours="mean", duration_scores="count"
            ).reset_index()
            out = out.merge(durations, on=keys, validate="one_to_one")
        return out

    agencies = aggregate(["agency"]).sort_values(
        ["expected_prolonged_requests", "agency"], ascending=[False, True])
    complaints = aggregate(["agency", "complaint"]).sort_values(
        ["agency", "scored_requests", "complaint"], ascending=[True, False, True])
    complaints = complaints.groupby("agency", sort=False).head(5).copy()
    complaints["volume_rank_within_agency"] = complaints.groupby("agency").cumcount() + 1
    complaints = complaints.merge(agencies[["agency"]].assign(
        agency_risk_rank=range(1, len(agencies) + 1)), on="agency")
    complaints = complaints.sort_values(["agency_risk_rank", "volume_rank_within_agency"])
    priorities = aggregate(["agency", "priority"]).sort_values(
        ["expected_prolonged_requests", "agency", "priority"], ascending=[False, True, True])
    return {"agency_summary": agencies, "top5_complaints": complaints, "agency_priority": priorities}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    df = pd.read_parquet(args.input) if args.input.suffix.lower() == ".parquet" else pd.read_csv(args.input)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, table in summarize(df).items():
        table.to_csv(args.output / f"{name}.csv", index=False)
        print(f"{name}: {len(table)} groups")

if __name__ == "__main__":
    main()
