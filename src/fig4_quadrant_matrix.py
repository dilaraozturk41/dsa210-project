"""Figure 4 - 2x2 quadrant summary (median split): gift volume (few/many) x gift quality (low/high).
Each cell shows the number of characters, the median friendship points and the top names.

Usage:  python fig4_quadrant_matrix.py --save stardew_save_data.xml --quality-csv quality.csv
"""
from stardew_common import *


def main():
    args = parse_args("Figure 4: quadrant matrix")
    d = get_data(args)
    med_g, med_q = d["gifts"].median(), d["quality"].median()
    d = d.assign(hi_g=d["gifts"] > med_g, hi_q=d["quality"] > med_q)

    meds = d.groupby(["hi_g", "hi_q"])["points"].median()
    vmin, vmax = meds.min(), meds.max()
    cmap = plt.get_cmap("Blues")

    fig, ax = plt.subplots(figsize=(8, 6.2))
    for hi_g in (True, False):              # top row = many gifts
        for hi_q in (False, True):          # left column = low quality
            sub = d[(d.hi_g == hi_g) & (d.hi_q == hi_q)]
            x, y = int(hi_q), 1 - int(not hi_g)
            med = sub["points"].median() if len(sub) else np.nan
            shade = (med - vmin) / (vmax - vmin + 1e-9) if len(sub) else 0
            ax.add_patch(plt.Rectangle((x, y), 1, 1, color=cmap(.15 + .6 * shade), ec="white", lw=3))
            names = ", ".join(sub.sort_values("points", ascending=False)["npc"].head(6))
            ax.text(x + .5, y + .62, f"{len(sub)} characters", ha="center", fontsize=15, weight="bold")
            ax.text(x + .5, y + .42, f"Median points: {med:,.0f}" if len(sub) else "-",
                    ha="center", fontsize=11)
            ax.text(x + .5, y + .12, names, ha="center", fontsize=7.5, color="#1a202c")

    ax.set_xlim(0, 2); ax.set_ylim(0, 2)
    ax.set_xticks([.5, 1.5]); ax.set_xticklabels(["Low quality", "High quality"])
    ax.set_yticks([.5, 1.5]); ax.set_yticklabels(["Few gifts", "Many gifts"])
    ax.tick_params(length=0); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Four-quadrant summary (median split)")
    fig.text(0.01, 0.0, f"Thresholds: gift volume median = {med_g:.0f}, quality median = {med_q:.2f}. "
             "Darker = higher median friendship points.", fontsize=8, color=C_GREY)
    fig.savefig(outpath(args, "fig4_quadrant_matrix.png"))
    print("saved fig4_quadrant_matrix.png")


if __name__ == "__main__":
    main()
