"""Regenerate all figures of task A2 from the CSV files in results/.

Usage (from the repository root):  python scripts/make_figures.py
No manual editing: every figure is produced by this script only.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RES, FIG = ROOT / "results", ROOT / "figures"
FIG.mkdir(exist_ok=True)

H = 24
ALPHA = 0.10
# ablation_conformal.csv model names -> short labels
MODELS = {"split": "split", "rolling_W30": "rolling 30d", "rolling_W90": "rolling 90d",
          "rolling_W180": "rolling 180d", "aci_W90_g0.005": "ACI g=0.005",
          "aci_W90_g0.02": "ACI g=0.02"}
GROUPS = ["all", "winter", "episode"]
COLORS = ["#4c78a8", "#9ecae9", "#b8b8b8", "#7f7f7f", "#f58518", "#e45756"]
plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 9})


def load_ablation():
    d = pd.read_csv(RES / "ablation_conformal.csv")
    m = d["metric"].str.extract(r"^(?P<kind>[a-z]+)_(?P<group>.+)_h(?P<h>\d+)$")
    d = pd.concat([d, m], axis=1)
    d["h"] = d["h"].astype(int)
    return d[d["model"].isin(MODELS)]


def agg(d, kind, group):
    x = d[(d.kind == kind) & (d.group == group) & (d.h == H)]
    g = x.groupby("model")["value"].agg(["mean", "std"])
    return g.reindex(list(MODELS))


def grouped_bars(ax, d, kind, groups, ylabel):
    w = 0.8 / len(MODELS)
    for i, (mod, lab) in enumerate(MODELS.items()):
        mu = [agg(d, kind, g).loc[mod, "mean"] for g in groups]
        sd = [agg(d, kind, g).loc[mod, "std"] for g in groups]
        ax.bar(np.arange(len(groups)) + (i - 2.5) * w, mu, w, yerr=sd,
               color=COLORS[i], label=lab, capsize=1.5, error_kw={"lw": 0.7})
    ax.set_xticks(range(len(groups)), groups)
    ax.set_ylabel(ylabel)


def fig_coverage(d):
    fig, ax = plt.subplots(figsize=(7, 3.8))
    grouped_bars(ax, d, "coverage", GROUPS, "empirical coverage")
    ax.axhline(1 - ALPHA, color="k", ls="--", lw=1)
    ax.set_ylim(0.3, 1.0)
    ax.set_xlim(-0.5, 3.15)
    ax.text(2.5, 1 - ALPHA + 0.01, "target 0.90", va="bottom", fontsize=8)
    ax.set_title(f"Coverage by group, horizon {H} h (mean ± sd over 5 seeds)")
    ax.legend(ncol=6, fontsize=7, frameon=False, loc="upper center",
              bbox_to_anchor=(0.5, -0.1), columnspacing=1.0, handlelength=1.2)
    fig.tight_layout(); fig.savefig(FIG / "fig1_coverage_by_group.png"); plt.close(fig)


def fig_width_winkler(d):
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.4))
    grouped_bars(axs[0], d, "width", GROUPS, "mean interval width (ug/m3)")
    axs[0].set_title("Interval width")
    grouped_bars(axs[1], d, "winkler", GROUPS, "Winkler score (lower is better)")
    axs[1].set_title("Winkler score")
    axs[1].legend(fontsize=7, frameon=False)
    fig.suptitle(f"Horizon {H} h", y=1.0)
    fig.tight_layout(); fig.savefig(FIG / "fig2_width_winkler.png"); plt.close(fig)


def fig_by_level():
    lv = pd.read_csv(RES / "coverage_by_level_h24.csv")
    labels = list(dict.fromkeys(lv["level"]))
    fig, ax = plt.subplots(figsize=(6, 3.4))
    for m, c, name in [("split", COLORS[0], "split"), ("aci_g0.02", COLORS[5], "ACI g=0.02")]:
        s = lv[lv.method == m].set_index("level").loc[labels]
        ax.plot(labels, s["coverage"], "o-", color=c, label=name)
    ax.axhline(1 - ALPHA, color="k", ls="--", lw=1)
    ax.set_xlabel("predicted PM2.5 level (ug/m3)")
    ax.set_ylabel("empirical coverage")
    ax.set_title(f"Coverage by predicted level, horizon {H} h")
    ax.legend(frameon=False)
    fig.tight_layout(); fig.savefig(FIG / "fig3_coverage_by_level.png"); plt.close(fig)


def fig_episode():
    e = pd.read_csv(RES / "example_episode_h24_seed0.csv", parse_dates=["origin_time", "target_time"])
    fig, axs = plt.subplots(2, 1, figsize=(9, 5), sharex=True, sharey=True)
    for ax, m, name, c in [(axs[0], "split", "split conformal", COLORS[0]),
                           (axs[1], "aci_g0.02", "ACI g=0.02", COLORS[5])]:
        ax.fill_between(e.target_time, e[f"lo_{m}"], e[f"hi_{m}"], color=c, alpha=0.3, lw=0,
                        label="90% interval")
        ax.plot(e.target_time, e.y, "k", lw=0.8, label="observed")
        ax.plot(e.target_time, e.pred, color=c, lw=0.8, label="forecast")
        miss = (e.y < e[f"lo_{m}"]) | (e.y > e[f"hi_{m}"])
        ax.plot(e.target_time[miss], e.y[miss], "r.", ms=3, label="outside")
        ax.set_title(f"{name}: coverage in window {1 - miss.mean():.2f}", loc="left", fontsize=9)
        ax.set_ylabel("PM2.5 (ug/m3)")
    axs[0].legend(ncol=4, fontsize=7, frameon=False, loc="upper left")
    fig.suptitle(f"Winter episode window, horizon {H} h, seed 0")
    fig.autofmt_xdate(); fig.tight_layout()
    fig.savefig(FIG / "fig4_episode_intervals.png"); plt.close(fig)


if __name__ == "__main__":
    d = load_ablation()
    fig_coverage(d); fig_width_winkler(d); fig_by_level(); fig_episode()
    print("figures written to", FIG)
