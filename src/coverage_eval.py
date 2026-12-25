"""Evaluasi cakupan halte per node dan kontribusi tiap halte."""
import numpy as np
from mclp_model import load_data, solve_mclp


def evaluate(p=6, radius_km=1.2):
    pop, nodes = load_data()
    res = solve_mclp(p, radius_km, pop, nodes)
    coverage = res["covered"]
    per_site = []
    for j in res["chosen_idx"]:
        idx = np.where(coverage[:, j])[0]
        per_site.append({"node_id": nodes.loc[j, "node_id"], "nama": nodes.loc[j, "name"],
                         "grid_tercakup": int(len(idx)),
                         "penduduk_tercakup": int(pop.loc[idx, "population"].sum())})
    per_site.sort(key=lambda d: -d["penduduk_tercakup"])
    overlapping = int((coverage[:, res["chosen_idx"]].sum(axis=1) > 1).sum())
    return {"solution": res, "per_site": per_site, "overlap_grids": overlapping,
            "nodes": nodes, "pop": pop}


if __name__ == "__main__":
    ev = evaluate()
    print("rasio cakupan: %.1f%%" % (100 * ev["solution"]["covered_ratio"]))
    print("grid terlayani >1 halte:", ev["overlap_grids"])
    for s in ev["per_site"]:
        print(f"  {s['nama']}: {s['penduduk_tercakup']:,} penduduk")
