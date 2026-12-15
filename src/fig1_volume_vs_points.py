"""Figure 1 - Scatter plot: gift volume vs. friendship points, with the 2,749 in-game cap.
Needs only the save file (no gift-quality data).

Usage:  python fig1_volume_vs_points.py --save stardew_save_data.xml
"""
from stardew_common import *


def main():
    args = parse_args("Figure 1: gift volume vs friendship points", needs_quality=False)
    df = get_data(args, need_quality=False)

    fig, ax = plt.subplots(figsize=(9, 6))
    special = df["status"].isin(["Married", "Dating"])
    ax.scatter(df.loc[~special, "gifts"], df.loc[~special, "points"],
               s=55, color=C_MAIN, alpha=.85, label="Friend", zorder=3)
    ax.scatter(df.loc[special, "gifts"], df.loc[special, "points"],
               s=75, color=C_ALT, edgecolor="k", label="Married / dating", zorder=3)

    # linear trend line
    slope, intercept = np.polyfit(df["gifts"], df["points"], 1)
    xs = np.linspace(0, df["gifts"].max() * 1.05, 100)
    r = df["gifts"].corr(df["points"])
    ax.plot(xs, intercept + slope * xs, color=C_GREY, lw=1.6, ls="--",
            label=f"Linear trend (r = {r:.2f})")

    # game ceiling
    ax.axhline(CAP, color=C_WARN, lw=1.4)
    ax.text(df["gifts"].max() * 1.04, CAP + 40, f"Game cap: {CAP:,}",
            color=C_WARN, ha="right", va="bottom", fontsize=9)

    # labels (manual offsets avoid overlap between neighbouring points)
    nudge = {"Pam": (-6, 7, "right"), "Willy": (6, -13, "left"),
             "Emily": (-7, 6, "right"), "Gus": (-7, -12, "right"),
             "Clint": (7, -12, "left"), "Leah": (7, 5, "left")}
    for _, row in df.iterrows():
        if row["points"] >= 2200 or row["gifts"] >= 20 or row["npc"] in OUTLIERS:
            dx, dy, ha = nudge.get(row["npc"], (5, 4, "left"))
            ax.annotate(row["npc"], (row["gifts"], row["points"]),
                        xytext=(dx, dy), textcoords="offset points", fontsize=8, ha=ha)

    ax.set(xlabel="Total number of gifts given", ylabel="Friendship points",
           title="Friendship points rise with gift volume")
    ax.legend(loc="lower right", frameon=False)
    fig.savefig(outpath(args, "fig1_volume_vs_points.png"))
    print("saved fig1_volume_vs_points.png")


if __name__ == "__main__":
    main()
