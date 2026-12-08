from pathlib import Path
import json, statistics, math
ROOT = Path(__file__).resolve().parents[1] / "results" / "2026-12-08"
for name in ("accuracy120", "pipeline", "rules", "np1-c1", "np1-c2", "np1-c4", "np1-c8", "np1-c16", "np4-c1", "np4-c2", "np4-c4", "np4-c8", "np4-c16", "burst-c32", "burst-c64"):
    obj = json.loads((ROOT / (name+".json")).read_text())
    rows = obj["rows"]; n = len(rows)
    correct = sum(x.get("pred")==x.get("gold") for x in rows)
    ms = sorted(x["ms"] for x in rows)
    print(f"{name:16} {correct:3}/{n:<3} p50={statistics.median(ms):.3f} ms p95={ms[math.ceil(.95*n)-1]:.3f} ms")
