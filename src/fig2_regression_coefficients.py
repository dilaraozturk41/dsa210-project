"""Figure 2 - Coefficient (forest) plot of the multiple regression:
friendship points ~ gift volume + gift quality  (z-scored, 95% CI, HC3 robust SE).

Usage:  python fig2_regression_coefficients.py --save stardew_save_data.xml --quality-csv quality.csv
   or:  python fig2_regression_coefficients.py --save ... --tastes NPCGiftTastes.json --objects Objects.json
"""
from stardew_common import *


def main():
    args = parse_args("Figure 2: regression coefficients")
    d = get_data(args)
    model = fit_ols(d)
    tab = coef_table(model)
    print(tab.round(3))

    fig, ax = plt.subplots(figsize=(8, 3.6))
    forest(ax, tab, C_MAIN)
    ax.axvline(0, color="k", lw=1)
    ypos = np.arange(len(tab))[::-1]
    ax.set_yticks(ypos)
    ax.set_yticklabels([LABELS[i] for i in tab.index])
    ax.set_ylim(-0.6, len(tab) - 0.4)
    for y, (_, r) in zip(ypos, tab.iterrows()):
        ax.text(r["coef"], y + .2, f"β = {r['coef']:.2f}  ({fmt_p(r['p'])})",
                ha="center", va="bottom", fontsize=8.5, color=C_GREY)
    ax.set(xlabel="Standardized coefficient (β), 95% confidence interval",
           title=f"Multiple regression (n={len(d)}, R²={model.rsquared:.2f})")
    ax.grid(axis="y", visible=False)
    fig.text(0.01, -0.11, "Filled marker: 95% CI excludes zero (significant). "
             "Hollow marker: not significant. HC3 robust SE.", fontsize=8, color=C_GREY)
    fig.savefig(outpath(args, "fig2_regression_coefficients.png"))
    print("saved fig2_regression_coefficients.png")


if __name__ == "__main__":
    main()
