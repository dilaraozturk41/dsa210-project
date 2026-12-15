"""Figure 3 - Sensitivity analysis: same regression on all NPCs vs. with Shane & Leah removed.

Usage:  python fig3_sensitivity_analysis.py --save stardew_save_data.xml --quality-csv quality.csv
"""
from stardew_common import *


def main():
    args = parse_args("Figure 3: sensitivity analysis")
    d = get_data(args)
    d_ex = d[~d["npc"].isin(OUTLIERS)]
    tab_all, tab_ex = coef_table(fit_ols(d)), coef_table(fit_ols(d_ex))
    print("All NPCs:\n", tab_all.round(3))
    print(f"Without {OUTLIERS}:\n", tab_ex.round(3))

    fig, ax = plt.subplots(figsize=(8.5, 4.0))
    forest(ax, tab_all, C_MAIN, +.12, f"All characters (n={len(d)})")
    forest(ax, tab_ex, C_ALT, -.12, f"Excluding {' & '.join(OUTLIERS)} (n={len(d_ex)})")
    ax.axvline(0, color="k", lw=1)
    ax.set_yticks(np.arange(2)[::-1])
    ax.set_yticklabels([LABELS[i] for i in tab_all.index])
    ax.set_ylim(-0.6, 1.6)
    ax.set(xlabel="Standardized coefficient (β), 95% confidence interval",
           title="Sensitivity analysis: do the exceptional characters change the result?")
    ax.legend(frameon=False, loc="center right")
    ax.grid(axis="y", visible=False)
    fig.savefig(outpath(args, "fig3_sensitivity_analysis.png"))
    print("saved fig3_sensitivity_analysis.png")


if __name__ == "__main__":
    main()
