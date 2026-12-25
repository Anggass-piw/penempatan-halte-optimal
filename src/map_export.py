"""Ekspor peta penempatan halte optimal ke PNG."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from coverage_eval import evaluate

ROOT = Path(__file__).resolve().parents[1]


def export_map(out=ROOT / "halte_optimal.png", radius_km=1.2):
    ev = evaluate(radius_km=radius_km)
    pop, nodes, res = ev["pop"], ev["nodes"], ev["solution"]
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.scatter(pop["lon"], pop["lat"], s=pop["population"] / 120, c="#90caf9", edgecolor="#1565c0", alpha=0.7, label="grid penduduk")
    ax.scatter(nodes["lon"], nodes["lat"], marker="x", c="gray", s=30, label="kandidat halte")
    chosen = res["chosen_idx"]
    for j in chosen:
        lat0, lon0 = nodes.loc[j, "lat"], nodes.loc[j, "lon"]
        deg = radius_km / 111.0
        ax.add_patch(Circle((lon0, lat0), deg * 1.15, fill=False, color="#2e7d32", ls="--", lw=1.2))
        ax.scatter(lon0, lat0, marker="H", s=160, c="#2e7d32", edgecolor="black", zorder=4)
        ax.annotate(nodes.loc[j, "name"], (lon0, lat0), textcoords="offset points", xytext=(6, 6), fontsize=8)
    ax.set_title(f"Penempatan {len(chosen)} halte optimal (MCLP, cakupan {100*res['covered_ratio']:.1f}%)")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.legend(loc="lower right"); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    print("peta:", export_map())
