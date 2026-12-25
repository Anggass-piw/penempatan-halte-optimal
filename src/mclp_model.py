"""Maximum Coverage Location Problem (MCLP) untuk penempatan halte."""
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd
import pulp

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def load_data():
    geo = json.loads((ROOT / "data/population_grid.geojson").read_text())
    pop = pd.DataFrame([{"grid_id": f["properties"]["grid_id"], "population": f["properties"]["population"],
                         "lon": f["geometry"]["coordinates"][0], "lat": f["geometry"]["coordinates"][1]}
                        for f in geo["features"]])
    nodes = pd.read_csv(ROOT / "data/street_nodes.csv")
    return pop, nodes


def coverage_matrix(pop, nodes, radius_km=1.2):
    d = haversine(pop["lat"].to_numpy()[:, None], pop["lon"].to_numpy()[:, None],
                  nodes["lat"].to_numpy()[None, :], nodes["lon"].to_numpy()[None, :])
    return d <= radius_km, d


def solve_mclp(p=6, radius_km=1.2, pop=None, nodes=None):
    if pop is None or nodes is None:
        pop, nodes = load_data()
    covered, dist = coverage_matrix(pop, nodes, radius_km)
    I, J = range(len(pop)), range(len(nodes))
    prob = pulp.LpProblem("mclp_halte", pulp.LpMaximize)
    x = pulp.LpVariable.dicts("buka", J, cat="Binary")
    y = pulp.LpVariable.dicts("cakup", I, cat="Binary")
    prob += pulp.lpSum(pop.loc[i, "population"] * y[i] for i in I)
    for i in I:
        prob += y[i] <= pulp.lpSum(x[j] for j in J if covered[i, j])
    prob += pulp.lpSum(x[j] for j in J) == p
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    chosen = [j for j in J if pulp.value(x[j]) > 0.5]
    cov_pop = float(sum(pop.loc[i, "population"] for i in I if pulp.value(y[i]) > 0.5))
    return {"status": pulp.LpStatus[prob.status], "chosen_idx": chosen, "covered_pop": cov_pop,
            "total_pop": float(pop["population"].sum()), "covered_ratio": cov_pop / float(pop["population"].sum()),
            "covered": covered, "dist": dist}


if __name__ == "__main__":
    pop, nodes = load_data()
    res = solve_mclp(6, 1.2, pop, nodes)
    print("status:", res["status"], "| halte terpilih:", [nodes.loc[j, "node_id"] for j in res["chosen_idx"]])
    print("penduduk tercakup: %.1f%%" % (100 * res["covered_ratio"]))
