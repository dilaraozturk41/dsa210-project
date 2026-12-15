"""
Shared helpers for the Stardew Valley friendship analysis.
Used by fig1..fig4 scripts (keep this file in the same folder).
"""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

CAP = 2749                      # in-game friendship points ceiling (Pam, Willy sit exactly here)
OUTLIERS = ["Shane", "Leah"]    # exceptional characters removed in the sensitivity analysis
TASTE_SCORE = {"love": 2, "like": 1, "neutral": 0, "dislike": -1, "hate": -2}

C_MAIN, C_ALT, C_WARN, C_GREY = "#2b6cb0", "#dd6b20", "#c53030", "#718096"
LABELS = {"gifts": "Gift volume", "quality": "Gift quality"}

plt.rcParams.update({
    "figure.dpi": 120, "savefig.dpi": 200, "savefig.bbox": "tight",
    "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "axes.titleweight": "bold",
})


# ----------------------------------------------------------------------------
# Command line
# ----------------------------------------------------------------------------
def parse_args(description, needs_quality=True):
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("--save", required=True, help="Stardew save file (XML)")
    ap.add_argument("--outdir", default="assets/figures")
    if needs_quality:
        ap.add_argument("--quality-csv", help="CSV with columns: npc,quality")
        ap.add_argument("--tastes", help="NPCGiftTastes.json (unpacked game data)")
        ap.add_argument("--objects", help="Objects.json (unpacked game data)")
    return ap.parse_args()


# ----------------------------------------------------------------------------
# Save file -> DataFrame
# ----------------------------------------------------------------------------
def load_save(path):
    """One row per NPC: points, status, total gifts, unique items, item counts."""
    root = ET.parse(path).getroot()

    def first_filled(tag):          # the file contains empty duplicates of these tags
        for el in root.iter(tag):
            if len(el):
                return el
        raise ValueError(f"<{tag}> not found")

    friendship = {}
    for it in first_filled("friendshipData").findall("item"):
        f = it.find("value/Friendship")
        friendship[it.find("key/string").text] = {
            "points": int(f.find("Points").text),
            "status": f.find("Status").text,
        }

    gifts = {}
    for it in first_filled("giftedItems").findall("item"):
        gifts[it.find("key/string").text] = {
            x.find("key/string").text: int(x.find("value/int").text)
            for x in it.findall("value/dictionary/item")
        }

    rows = []
    for npc, info in friendship.items():
        items = gifts.get(npc, {})
        rows.append({"npc": npc, **info, "gifts": sum(items.values()),
                     "unique_items": len(items), "items": items})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------
# Gift quality
# ----------------------------------------------------------------------------
def _ids(s):
    return set(s.split()) if s else set()


def _taste_of(item_id, category, npc_t, uni_t):
    """Simplified lookup: NPC item > universal item > NPC category > universal category > neutral."""
    levels = ["love", "like", "dislike", "hate"]
    for key in (item_id, category):
        for src in (npc_t, uni_t):
            for lv in levels:
                if key in src[lv]:
                    return lv
    return "neutral"


def quality_from_tastes(df, tastes_path, objects_path):
    """Quality = gift-weighted mean of Love=+2 ... Hate=-2 over all gifts given to an NPC.
    Change TASTE_SCORE (or this formula) if your assignment defines quality differently."""
    tastes = json.load(open(tastes_path, encoding="utf-8"))
    objs = json.load(open(objects_path, encoding="utf-8"))
    cat = {str(k): str(v.get("Category", "")) for k, v in objs.items()} if isinstance(objs, dict) else {}
    uni = {lv: _ids(tastes.get(f"Universal_{lv.capitalize()}", ""))
           for lv in ("love", "like", "dislike", "hate")}

    def npc_tastes(npc):
        p = tastes[npc].split("/")
        return {"love": _ids(p[1]), "like": _ids(p[3]), "dislike": _ids(p[5]), "hate": _ids(p[7])}

    out = {}
    for _, r in df.iterrows():
        if r["gifts"] == 0 or r["npc"] not in tastes:
            out[r["npc"]] = np.nan
            continue
        t = npc_tastes(r["npc"])
        total = sum(TASTE_SCORE[_taste_of(i, cat.get(i, ""), t, uni)] * n for i, n in r["items"].items())
        out[r["npc"]] = total / r["gifts"]
    return pd.Series(out, name="quality")


def get_data(args, need_quality=True):
    """Return the NPC table; adds a 'quality' column and drops NPCs without gifts if need_quality."""
    df = load_save(args.save)
    if not need_quality:
        return df
    if args.quality_csv:
        q = pd.read_csv(args.quality_csv).set_index("npc")["quality"]
    elif args.tastes and args.objects:
        q = quality_from_tastes(df, args.tastes, args.objects)
    else:
        raise SystemExit("Gift quality is not in the save file. Provide either "
                         "--quality-csv kalite.csv  or  --tastes NPCGiftTastes.json --objects Objects.json")
    df["quality"] = df["npc"].map(q)
    return df.dropna(subset=["quality"]).reset_index(drop=True)


# ----------------------------------------------------------------------------
# Statistics
# ----------------------------------------------------------------------------
def fit_ols(d):
    """points ~ gifts + quality on z-scored variables (coefficients are comparable:
    effect of +1 SD). HC3 robust standard errors because n is small."""
    z = lambda s: (s - s.mean()) / s.std(ddof=1)
    X = sm.add_constant(pd.DataFrame({"gifts": z(d["gifts"]), "quality": z(d["quality"])}))
    return sm.OLS(z(d["points"]), X).fit(cov_type="HC3")


def coef_table(model):
    ci = model.conf_int().loc[["gifts", "quality"]]
    return pd.DataFrame({"coef": model.params[["gifts", "quality"]],
                         "lo": ci[0], "hi": ci[1],
                         "p": model.pvalues[["gifts", "quality"]]})


def fmt_p(p):
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


def forest(ax, tab, color, offset=0.0, label=None):
    """Draw coefficient + 95% CI rows. Filled marker = CI excludes zero (significant)."""
    ypos = np.arange(len(tab))[::-1] + offset
    for k, (y, (_, r)) in enumerate(zip(ypos, tab.iterrows())):
        sig = r["lo"] > 0 or r["hi"] < 0
        ax.errorbar(r["coef"], y, xerr=[[r["coef"] - r["lo"]], [r["hi"] - r["coef"]]],
                    fmt="o", color=color, mfc=color if sig else "white",
                    capsize=4, lw=2, ms=8, label=label if k == 0 else None)
    return ypos


def outpath(args, name):
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    return out / name
