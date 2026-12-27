<p align="center">
  <img src="assets/sprites/banner.jpeg" alt="Stardew Valley Friendship Mechanics Banner" width="100%">
</p>

<h1 align="center">
  <img src="assets/sprites/chicken.png" width="38" alt="Chicken">
  Stardew Valley Friendship Mechanics: Gift Quality vs. Volume
  <img src="assets/sprites/stardrop.png" width="34" alt="Stardrop">
</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B%20(3.10%2B%20recommended)-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Game%20Version-Stardew%20Valley%201.6.15-4E9A06" alt="Game Version">
  <img src="https://img.shields.io/badge/Pipeline-EDA%20%7C%20ML%20%7C%20Unsupervised%20%7C%20Causal-0A66C2" alt="Pipeline">
  <img src="https://img.shields.io/badge/Course-DSA%20210%20Term%20Project-orange" alt="Course">
</p>

<p align="center">
  An end-to-end empirical, statistical, and machine learning study of <b>82.4 hours (209 in-game days)</b> of personal gameplay data (<code>stardew_save_data.xml</code>) across all <b>33 villagers</b>—testing whether NPC friendship is driven more by <b>gift quality</b> or <b>consistent gift volume</b>.
</p>

---

## <img src="assets/sprites/prismatic.png" width="24" alt="Prismatic Shard"> Project Overview

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="#motivation">
        <img src="assets/sprites/bouquet.png" width="28" alt="Bouquet"><br>
        <b>Motivation</b>
      </a><br><br>
      Why this research matters. Turning a real 82.4-hour playthrough dilemma into a data-driven optimization question.
    </td>
    <td width="33%" valign="top">
      <a href="#data-sources">
        <img src="assets/sprites/chest.png" width="28" alt="Chest"><br>
        <b>Data Sources</b>
      </a><br><br>
      Personal XML save snapshot (v1.6.15, 33 villagers, 87 parsed items) integrated with Stardew Valley Wiki gift preferences.
    </td>
    <td width="33%" valign="top">
      <a href="#methodology">
        <img src="assets/sprites/scepter.png" width="28" alt="Scepter"><br>
        <b>Methodology</b>
      </a><br><br>
      End-to-end pipeline from raw XML parsing to leakage-safe, ML-ready features, validation, and causal sensitivity checks.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="#exploratory-data-analysis">
        <img src="assets/sprites/prismatic.png" width="28" alt="Prismatic Shard"><br>
        <b>Exploratory Data Analysis</b>
      </a><br><br>
      Distributions, correlations, ceiling effects, and Stage 1–4 visual diagnostics saved across <code>assets/figures/</code> and <code>images/</code>.
    </td>
    <td width="33%" valign="top">
      <a href="#findings">
        <img src="assets/sprites/stardrop.png" width="28" alt="Stardrop"><br>
        <b>Findings</b>
      </a><br><br>
      Non-parametric tests, OLS/HC3 regression, outlier sensitivity (n = 31), and quadrant medians showing volume beats quality.
    </td>
    <td width="33%" valign="top">
      <a href="#ml-results">
        <img src="assets/sprites/wizard.png" width="28" alt="Wizard"><br>
        <b>ML Results</b>
      </a><br><br>
      Regression, classification, K-Means/DBSCAN, PCA/t-SNE, IPW checks, and why small-n forecasting remains constrained.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="#interactive-explorer">
        <img src="assets/sprites/chicken.png" width="28" alt="Chicken"><br>
        <b>Interactive Explorer</b>
      </a><br><br>
      <i>Planned showcase:</i> lightweight GitHub Pages explorer to filter all 33 villagers and inspect strategy quadrants interactively.
    </td>
    <td width="33%" valign="top">
      <a href="#case-studies">
        <img src="assets/sprites/shane.png" width="28" alt="Shane"><br>
        <b>Villager Case Studies</b>
      </a><br><br>
      Side-by-side portraits of 12 representative villagers across all four gifting strategy quadrants.
    </td>
    <td width="33%" valign="top">
      <a href="#reproducibility">
        <img src="assets/sprites/joja.png" width="28" alt="Joja"><br>
        <b>Limits &amp; Reproducibility</b>
      </a><br><br>
      Game-cap censoring, single-snapshot limits, repository tree, and step-by-step commands to rerun every stage.
    </td>
  </tr>
</table>

---

<a id="motivation"></a>
## <img src="assets/sprites/bouquet.png" width="26" alt="Bouquet"> 1. Motivation & Domain Context

After **82.4 hours (209 in-game days)** in *Stardew Valley*, every player hits the same practical bottleneck: each villager can receive at most **2 gifts per week**. Should you hold onto scarce *Loved* items and gift rarely, or hand out ordinary items consistently?

- **Friendship Scale:** Relationships span **33 villagers**, where every **250 friendship points** equals **1 heart**.
- **Preference Tiers:** Gifted items score from **−2 to +2** (*Loved* = `+2`, *Liked* = `+1`, *Neutral* = `0`, *Disliked* = `−1`, *Hate* = `−2`).
- **Ceiling & Marriage Rules:** Non-marriageable villagers flatten at a **2,749-point** cap in this save, whereas spouses (e.g., Shane) exceed that standard ceiling.
- **Why It Fits Data Science:** A personal XML save behaves like a messy observational dataset—complete with right-censoring, romance outliers, confounding, zero-variance fields, and target-leakage traps.

---

<a id="data-sources"></a>
## <img src="assets/sprites/chest.png" width="26" alt="Chest"> 2. Data Sources & Feature Dictionary

### Sources & Collection Method
| Source | Coverage | Collection & Role |
| :--- | :--- | :--- |
| **Personal Save XML** (`stardew_save_data.xml`, v1.6.15) | **209 in-game days**, **33 villagers**, **87 parsed items** | Parsed locally with `src/parse_save.py` into clean villager-level and item-level CSV tables |
| **Stardew Valley Wiki Preference Map** | 5 tiers (`−2` to `+2`) | Maps each gifted item to a numerical preference score to build `quality.csv` |

### Processed Tables (`data/processed/`)
- `npc_features.csv` — Villager-level modeling table used across Stage 1–4 notebooks (`n = 33`)
- `raw_gift_items.csv` — Extracted gift-item records from the XML save
- `quality.csv` — Per-villager gift quality scores (`−2` to `+2`) used in HC3 regression and quadrant plots

### Modeling Schema (`npc_features.csv`)
| Column | Type | ML Role | Notes & Safeguards |
| :--- | :--- | :--- | :--- |
| `npc_name` | String | Identifier (excluded) | Used for plot labels and outlier inspection |
| `friendship_points` | Numeric | **Target ($y_{\text{reg}}$)** | Cumulative score; capped at 2,749 for non-spouses |
| `hearts` | Integer | **Excluded (Leakage)** | Deterministic function of `friendship_points` (250 pts/heart); used only to define `hearts >= 8` target |
| `gift_count` | Numeric | Feature (`X`) | Primary gift-volume predictor |
| `gifts_today` | Numeric | **Excluded (Zero Variance)** | Constant `0` across all 33 rows; automatically pruned (`nunique() > 1`) |
| `talked_today` | Boolean | Feature (`X`) | Snapshot-day interaction indicator |
| `is_marriageable` | Boolean | Feature (`X`) / Confounder | Romance/marriage eligibility flag |
| `status` | Categorical | Feature (`X`) / Confounder | Relationship status (`OneHotEncoder(handle_unknown="ignore")`) |

---

<a id="methodology"></a>
## <img src="assets/sprites/scepter.png" width="26" alt="Scepter"> 3. Methodology & Analysis Pipeline

```text
Raw Save XML (v1.6.15) + Wiki Preference Map
        │
        ▼  src/parse_save.py
Processed CSVs (npc_features.csv, raw_gift_items.csv, quality.csv)
        │
        ▼  Leakage & Variance Guards
Drop npc_name, hearts (leakage), gifts_today (zero variance)
        │
        ├──► Stage 1: EDA & Non-Parametric Hypothesis Tests   (01_eda_and_hypothesis_tests.ipynb)
        ├──► Stage 2: Leak-Free Pipelines & 5-Fold CV         (02_ml_regression_classification.ipynb)
        ├──► Stage 3: Clustering, PCA, t-SNE & Confounding    (03_clustering_pca_causal.ipynb)
        └──► Stage 4: DAG, IPW/Ridge ATE & Snapshot Audit     (04_causal_and_timeseries.ipynb)
```

- **Strict Leakage Prevention:** Every `StandardScaler`, `PolynomialFeatures`, and `OneHotEncoder` runs inside `ColumnTransformer` + `Pipeline`.
- **Reproducibility:** Fixed `RANDOM_STATE = 42` across splits, CV folds, clustering, and t-SNE, plus dynamic project-root path resolution (`find_project_root`).
- **Evaluation Discipline:** Because $n = 33$ leaves only ~8 villagers in a 25% test split, 5-fold CV RMSE, HC3 robust standard errors, and residual/error inspection carry primary weight.

---

<a id="exploratory-data-analysis"></a>
## <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard"> 4. Exploratory Data Analysis

Stage 1 (`notebooks/01_eda_and_hypothesis_tests.ipynb`) and the core plotting scripts produce **20 visual diagnostics** across the repo (4 core figures in `assets/figures/` + 16 stage notebook figures in `images/`), checking skewness, status-group differences, zero-variance features, and the 2,749-point ceiling.

![Gift Volume vs Friendship Points](assets/figures/fig1_volume_vs_points.png)

<details>
<summary><b><img src="assets/sprites/prismatic.png" width="18" alt=""> Expand Stage 1 Notebook Diagnostics</b></summary>
<br>
<img src="images/gifts_vs_friendship.png" alt="Gifts vs Friendship" width="90%">
<br><br>
<img src="images/correlation_heatmap.png" alt="Correlation Heatmap" width="60%">
</details>

---

<a id="findings"></a>
## <img src="assets/sprites/stardrop.png" width="26" alt="Stardrop"> 5. Findings & Hypothesis Testing Results

| Analysis | Core Result | Practical Interpretation |
| :--- | :--- | :--- |
| **Linear Correlation** | Pearson **$r = 0.82$** | Higher total gift count strongly tracks higher friendship points |
| **Multiple Regression (OLS + HC3 SE)** | **$R^2 = 0.70$**; Volume **$\beta = 0.72, p < 0.001$** vs. Quality **$\beta = 0.21, p = 0.148$** | Gift volume drives friendship independently; gift quality CI crosses zero |
| **Outlier Sensitivity ($n = 31$)** | Dropping **Shane** and **Leah** leaves conclusions unchanged | Result is **not** an artifact of married/romance outliers |
| **Quadrant Median Split** | *Many Gifts + Low Quality*: **2,017 pts** vs. *Few Gifts + High Quality*: **1,405 pts** | Consistent average gifting beats sporadic *Loved* gifts in real play |
| **Non-Parametric Group Checks** | Distribution-aware rank tests (`Stage 1`) | Validates differences without fragile normality assumptions at $n = 33$ |

### Multiple Regression Coefficients (HC3 Robust SE)
![Multiple Regression Coefficients](assets/figures/fig2_regression_coefficients.png)

### Sensitivity Analysis & Four-Quadrant Matrix
<p align="center">
  <img src="assets/figures/fig3_sensitivity_analysis.png" alt="Sensitivity Analysis" width="49%">
  <img src="assets/figures/fig4_quadrant_matrix.png" alt="Four-Quadrant Summary" width="49%">
</p>

---

<a id="case-studies"></a>
## <img src="assets/sprites/bouquet.png" width="24" alt="Bouquet"> Villager Case Studies (12 Representative Characters)

Three villagers per strategy quadrant illustrate the trade-off directly from the save file:

| Portrait | Villager | Strategy Quadrant | Gifts Given | Quality Score | Friendship Points |
| :---: | :--- | :--- | :---: | :---: | :---: |
| <img src="assets/sprites/shane.png" width="44" alt="Shane"> | **Shane** | Many Gifts + High Quality *(Married)* | 58 | +1.38 | **3,581** *(Uncapped)* |
| <img src="assets/sprites/pam.png" width="44" alt="Pam"> | **Pam** | Many Gifts + High Quality | 33 | +0.73 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/willy.png" width="44" alt="Willy"> | **Willy** | Many Gifts + High Quality | 34 | +0.71 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/lewis.png" width="44" alt="Lewis"> | **Lewis** | Many Gifts + Low Quality | 17 | +0.29 | **2,417** |
| <img src="assets/sprites/clint.png" width="44" alt="Clint"> | **Clint** | Many Gifts + Low Quality | 29 | +0.24 | **2,297** |
| <img src="assets/sprites/marnie.png" width="44" alt="Marnie"> | **Marnie** | Many Gifts + Negative Quality *(Quantity Wins)* | 22 | −0.18 | **2,079** |
| <img src="assets/sprites/wizard.png" width="44" alt="Wizard"> | **Wizard** | Few Gifts + High Quality *(Quality Trap)* | 3 | +1.00 | **1,572** |
| <img src="assets/sprites/haley.png" width="44" alt="Haley"> | **Haley** | Few Gifts + High Quality | 12 | +0.83 | **1,510** |
| <img src="assets/sprites/harvey.png" width="44" alt="Harvey"> | **Harvey** | Few Gifts + High Quality | 14 | +0.93 | **1,187** |
| <img src="assets/sprites/pierre.png" width="44" alt="Pierre"> | **Pierre** | Few Gifts + Low Quality *(Baseline)* | 9 | +0.33 | **1,166** |
| <img src="assets/sprites/george.png" width="44" alt="George"> | **George** | Few Gifts + Negative Quality *(Baseline)* | 5 | −0.40 | **901** |
| <img src="assets/sprites/maru.png" width="44" alt="Maru"> | **Maru** | Few Gifts + Negative Quality *(Baseline)* | 10 | −0.40 | **335** |

> Full dataset ($n = 33$) is stored in [`data/processed/npc_features.csv`](data/processed/npc_features.csv) and [`data/processed/quality.csv`](data/processed/quality.csv).

---

<a id="ml-results"></a>
## <img src="assets/sprites/wizard.png" width="26" alt="Wizard"> 6. ML Results & Why Forecasting Is Constrained

### Stage 2 — Supervised Learning (`02_ml_regression_classification.ipynb`)
- **Regression (`friendship_points`):** Compares `DummyRegressor (mean)`, Multiple Linear Regression, and Degree-2 Polynomial Regression (`gift_count` only) using Test MAE, RMSE, $R^2$, **5-fold CV RMSE**, and residual diagnostics.
- **Classification (`hearts >= 8`):** Stratified split comparing `DummyClassifier`, Logistic Regression, k-NN ($k=5$), Decision Tree (`max_depth=3`), and Random Forest (`n_estimators=200`) across Precision, Recall, Specificity, F1, confusion matrices, and feature importances.

<details>
<summary><b><img src="assets/sprites/wizard.png" width="18" alt=""> Expand Stage 2 Supervised Plots</b></summary>
<br>
<img src="images/regression_model_comparison.png" alt="Regression Model Comparison" width="80%">
<br><br>
<img src="images/regression_residuals.png" alt="Regression Residuals" width="85%">
<br><br>
<img src="images/classification_confusion_matrices.png" alt="Confusion Matrices" width="98%">
<br><br>
<img src="images/classification_f1_scores.png" alt="F1 Scores" width="75%">
<br><br>
<img src="images/decision_tree_close_friend.png" alt="Decision Tree Close Friend" width="98%">
</details>

### Stage 3 — Unsupervised Learning & Confounding (`03_clustering_pca_causal.ipynb`)
- **Clustering:** Excludes target labels (`friendship_points`, `hearts`); selects $K \in \{2..6\}$ using Elbow (WCSS) & Silhouette Score, profiles clusters *post-hoc*, and flags anomalies with `DBSCAN(eps=1.4, min_samples=3)`.
- **Dimensionality Reduction:** PCA scree plot and PC1/PC2 loadings paired with 2D PCA vs. 2D t-SNE (`perplexity = min(8, n - 1)`).
- **Confounding Check:** Compares crude vs. `is_marriageable`-stratified mean differences for gifting activity (`gift_count > 0`).

<details>
<summary><b><img src="assets/sprites/prismatic.png" width="18" alt=""> Expand Stage 3 Clustering, PCA & t-SNE Plots</b></summary>
<br>
<img src="images/stage3_feature_overview.png" alt="Stage 3 Feature Overview" width="85%">
<br><br>
<img src="images/kmeans_k_selection.png" alt="K-Means K Selection" width="85%">
<br><br>
<img src="images/kmeans_dbscan_profiles.png" alt="K-Means and DBSCAN Profiles" width="85%">
<br><br>
<img src="images/pca_scree_loadings.png" alt="PCA Scree and Loadings" width="85%">
<br><br>
<img src="images/pca_vs_tsne_clusters.png" alt="PCA vs t-SNE" width="90%">
<br><br>
<img src="images/causal_confounding_check.png" alt="Causal Confounding Check" width="85%">
</details>

### Stage 4 — Causal Inference & Snapshot Audit (`04_causal_and_timeseries.ipynb`)
- **Causal Sensitivity:** Maps `status`, `is_marriageable`, and `talked_today` as confounders in a DAG; compares Naive Difference, clipped Hajek **IPW** ($e(x) \in [0.05, 0.95]$), and **Ridge** ($\alpha = 1.0$) adjustment.
- **Why Time-Series Forecasting Is Intentionally Skipped:** Programmatic scan confirms only **1 XML snapshot** exists in `data/`. Fitting AR/ARIMA to a single cross-section would fabricate chronology, so forecasting is deferred until longitudinal save backups are collected.

<details>
<summary><b><img src="assets/sprites/scepter.png" width="18" alt=""> Expand Stage 4 Causal & Snapshot Plots</b></summary>
<br>
<img src="images/causal_dag.png" alt="Causal DAG" width="75%">
<br><br>
<img src="images/causal_ps_overlap_ate.png" alt="Propensity Score Overlap and ATE" width="85%">
<br><br>
<img src="images/timeseries_snapshot_note.png" alt="Time Series Snapshot Audit" width="85%">
</details>

---

<a id="interactive-explorer"></a>
## <img src="assets/sprites/chicken.png" width="26" alt="Chicken"> 7. Interactive Explorer *(Roadmap)*

Currently all results are browsable inside the executed Jupyter notebooks and static PNG figures. A lightweight single-page **GitHub Pages** explorer is planned as an optional showcase layer:
- **Search & Filter Table:** Browse all 33 villagers by status, marriageability, gift count, and strategy quadrant.
- **Interactive Scatter & Projections:** Hover over villager portraits inside the Gift Volume vs. Friendship Points quadrant chart and 2D PCA/t-SNE maps.
- **Live Methodology Notes:** Surface the 2,749-point ceiling, zero-variance pruning, and single-snapshot caveat directly alongside each chart.

---

<a id="reproducibility"></a>
## <img src="assets/sprites/joja.png" width="26" alt="Joja"> 8. Limitations, Structure & Reproducibility

### Key Limitations
- **Observational Scope vs. Game Mechanics:** Gifting mechanically awards points; regression and IPW/Ridge checks evaluate gifting *strategy* under actual play constraints rather than an experimental trial.
- **Small Sample ($n = 33$):** Single-split metrics and IPW weights have high variance; favor 5-fold CV and HC3 robust SEs.
- **Right-Censoring & Unlogged Events:** Non-marriageable caps (**2,749 pts**), daily talks (+20 pts), birthday multipliers ($8\times$), star tiers (silver/gold/iridium), and quest rewards are not fully timestamped in a single save XML, contributing to ~30% unexplained OLS variance.
- **Unsupervised & Temporal Bounds:** t-SNE captures local neighborhoods rather than global distances; DBSCAN `-1` noise labels shift with `eps`/`min_samples`; AR/ARIMA requires multi-day XML backups.

### Repository Tree
```text
dsa210-project/
├── assets/
│   ├── figures/        # fig1..fig4 high-resolution report figures
│   └── sprites/        # Banner, item icons & 12 villager portraits
├── data/
│   ├── raw/            # Personal stardew_save_data.xml (optionally gitignored)
│   └── processed/      # npc_features.csv, raw_gift_items.csv, quality.csv
├── images/             # 16 Stage 1–4 diagnostic plots
├── notebooks/
│   ├── 01_eda_and_hypothesis_tests.ipynb
│   ├── 02_ml_regression_classification.ipynb
│   ├── 03_clustering_pca_causal.ipynb
│   ├── 04_causal_and_timeseries.ipynb
│   └── analysis.ipynb  # Legacy initial exploration
├── src/
│   ├── parse_save.py
│   └── fig1..fig4_*.py
└── README.md
```

### Run Everything Locally
```bash
git clone [https://github.com/dilaraozturk41/dsa210-project.git](https://github.com/dilaraozturk41/dsa210-project.git)
cd dsa210-project
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pandas numpy matplotlib seaborn scipy scikit-learn statsmodels jupyter

# 1. Parse raw XML save into data/processed/
python3 src/parse_save.py

# 2. Open and run notebooks 01 → 04 via Kernel → Restart & Run All

# 3. Regenerate standalone report figures (fig1..fig4)
python3 src/fig1_volume_vs_points.py --save data/raw/stardew_save_data.xml --outdir assets/figures
python3 src/fig2_regression_coefficients.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig3_sensitivity_analysis.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig4_quadrant_matrix.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
```

---

## <img src="assets/sprites/scepter.png" width="22" alt="Scepter"> Author & Credits
- **Author:** Dilara Öztürk — DSA 210 Term Project, Sabancı University (`dilaraozturk41/dsa210-project`)
- **Sprites & Reference:** Character portraits and game icons courtesy of the [Stardew Valley Wiki](https://stardewvalleywiki.com/Stardew_Valley_Wiki) (ConcernedApe).