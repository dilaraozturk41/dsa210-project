<p align="center">
  <img src="assets/sprites/banner.jpeg" alt="Stardew Valley Friendship Mechanics Banner" width="100%">
</p>

<h1 align="center">
  <img src="assets/sprites/chicken.png" width="38" alt="Chicken icon">
  Stardew Valley Friendship Mechanics: Gift Quality vs. Volume
</h1>

<p align="center">
  <img src="[https://img.shields.io/badge/Python-3.9%2B%20(3.10%2B%20recommended)-3776AB?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.9%2B%20(3.10%2B%20recommended)-3776AB?logo=python&logoColor=white)" alt="Python">
  <img src="[https://img.shields.io/badge/Game%20Version-Stardew%20Valley%201.6.15-4E9A06](https://img.shields.io/badge/Game%20Version-Stardew%20Valley%201.6.15-4E9A06)" alt="Game Version">
  <img src="[https://img.shields.io/badge/Pipeline-EDA%20%7C%20ML%20%7C%20Unsupervised%20%7C%20Causal-0A66C2](https://img.shields.io/badge/Pipeline-EDA%20%7C%20ML%20%7C%20Unsupervised%20%7C%20Causal-0A66C2)" alt="Pipeline">
  <img src="[https://img.shields.io/badge/Course-DSA%20210%20Term%20Project-orange](https://img.shields.io/badge/Course-DSA%20210%20Term%20Project-orange)" alt="Course">
</p>

<p align="center">
  An end-to-end empirical, statistical, and machine learning study of <b>82.4 hours (209 in-game days)</b> of personal gameplay data (<code>stardew_save_data.xml</code>) across all <b>33 villagers</b>, investigating whether NPC friendship scores are driven primarily by <b>gift quality</b> or <b>consistent gift volume</b>—and stress-testing that relationship across supervised models, clustering, causal sensitivity checks, and time-series readiness.
</p>

---

## Table of Contents
1. [Project Motivation & Domain Context](#1-project-motivation--domain-context)
2. [Research Questions & Headline Findings](#2-research-questions--headline-findings)
3. [Dataset & Feature Dictionary](#3-dataset--feature-dictionary)
4. [Repository Structure](#4-repository-structure)
5. [Villager Case Studies (Strategy Quadrants)](#5-villager-case-studies-strategy-quadrants)
6. [Core Statistical Report & Figures](#6-core-statistical-report--figures)
7. [Four-Stage DSA 210 Pipeline](#7-four-stage-dsa-210-pipeline)
8. [Methodological Safeguards & Limitations](#8-methodological-safeguards--limitations)
9. [Reproducibility & Execution Order](#9-reproducibility--execution-order)
10. [Future Work](#10-future-work)
11. [Author & Credits](#11-author--credits)

---

## <img src="assets/sprites/prismatic.png" width="26"> 1. Project Motivation & Domain Context

For readers unfamiliar with *Stardew Valley*:
- **Friendship System:** Players build relationships with **33 villagers** through daily interactions and gifting. Every **250 friendship points** equals **1 heart** on the relationship scale.
- **Weekly Gift Constraint:** Each villager can receive at most **2 gifts per in-game week** (outside of birthdays and spouse exceptions).
- **Preference Tiers:** Every gifted item maps to one of five preference tiers scored from **−2 to +2**: *Loved* (`+2`), *Liked* (`+1`), *Neutral* (`0`), *Disliked* (`−1`), and *Hate* (`−2`).
- **Ceiling & Marriage Mechanics:** Standard friendship progression caps at **2,749 points** for non-marriageable villagers, whereas marriage mechanics allow spouses (such as Shane) to exceed that standard cap.

**Why this matters as a data science problem:** With a hard weekly gifting limit and varying item rarity, players face an optimization trade-off between **consistency** (giving whatever is on hand frequently) and **precision** (waiting to give fewer *Loved* items). Personal save-file XML data offers a rich, real-world-style observational dataset complete with outliers, censoring, confounding, zero-variance features, and target-leakage traps.

---

## 2. Research Questions & Headline Findings

| Stage | Guiding Question | Summary Finding / Outcome |
| :--- | :--- | :--- |
| **Core Regression (OLS + HC3)** | Holding the other factor constant, does gift volume or gift quality better explain friendship points? | **Gift volume dominates** ($\beta = 0.72, p < 0.001, R^2 = 0.70$, Pearson $r = 0.82$), while **gift quality is not independently significant** ($\beta = 0.21, p = 0.148$). |
| **Sensitivity & Quadrants** | Are results driven solely by married/romance outliers? | Dropping **Shane** and **Leah** ($n = 31$) keeps the conclusion unchanged. In the median split, *Many Gifts + Low Quality* (median **2,017 pts**) outperforms *Few Gifts + High Quality* (median **1,405 pts**). |
| **Stage 1 — EDA & Testing** | How are features distributed, and do group differences hold non-parametrically? | Rank/distribution-aware tests and correlation heatmaps document skewness, status gaps, and the 2,749-point ceiling without relying on fragile normality assumptions. |
| **Stage 2 — Supervised ML** | Can we predict `friendship_points` and `hearts >= 8` without leakage? | Leak-free `ColumnTransformer` + `Pipeline` workflows benchmark `Dummy` baselines against Linear/Polynomial regression and Logistic, k-NN, Decision Tree, and Random Forest classifiers with 5-fold CV. |
| **Stage 3 — Unsupervised ML** | Do villagers naturally cluster from behavioral/status attributes alone? | K-Means (Elbow & Silhouette over $K \in \{2..6\}$), DBSCAN noise detection, PCA scree/loadings, and 2D t-SNE uncover structural groups without seeing target labels. |
| **Stage 4 — Causal & Time Series** | Is gifting effect confounded, and is chronological forecasting valid? | Stratified checks, clipped Hajek IPW, and Ridge outcome models serve as observational sensitivity checks. AR/ARIMA forecasting is **intentionally skipped** because the dataset is a single cross-sectional snapshot. |

---

## 3. Dataset & Feature Dictionary

- **Source File:** Personal *Stardew Valley* save file (`stardew_save_data.xml`, game version `1.6.15`)
- **Gameplay Span:** **82.4 hours** / **209 in-game days**
- **Sample Size:** **$n = 33$ villagers**
- **Processed CSV Tables (`data/processed/`):**
  - `npc_features.csv` — Villager-level modeling table used across Stages 1–4
  - `raw_gift_items.csv` — Extracted gift-item records from the XML save
  - `quality.csv` — Villager-level preference quality scores (`−2` to `+2`) used in the HC3 report and quadrant matrix

### Feature Dictionary (`npc_features.csv`)

| Column | Type | Role in ML Pipeline | Description & Handling |
| :--- | :--- | :--- | :--- |
| `npc_name` | String | Identifier (excluded) | Villager name used for labeling, plots, and outlier inspection |
| `friendship_points` | Numeric | **Regression Target ($y_{\text{reg}}$)** | Cumulative friendship points (capped at 2,749 for non-spouses; spouses can exceed) |
| `hearts` | Integer | **Excluded (Leakage)** | Deterministic step transformation of `friendship_points` (250 pts/heart); used solely to derive Stage 2 binary classification label `hearts >= 8` |
| `gift_count` | Numeric | Feature (`X`) | Total gifts given to the villager; primary behavioral volume feature |
| `gifts_today` | Numeric | **Excluded (Zero Variance)** | Constant `0` across all 33 rows in this save snapshot; automatically filtered out (`nunique() > 1` guard) |
| `talked_today` | Boolean | Feature (`X`) | Whether the player interacted with the villager on the snapshot day |
| `is_marriageable` | Boolean | Feature (`X`) / Confounder | Whether the villager is eligible for romance/marriage |
| `status` | Categorical | Feature (`X`) / Confounder | Relationship status (one-hot encoded with `handle_unknown="ignore"`) |

---

## <img src="assets/sprites/chest.png" width="26"> 4. Repository Structure

```text
dsa210-project/
├── assets/
│   ├── figures/                                # Report figures (fig1..fig4)
│   │   ├── fig1_volume_vs_points.png
│   │   ├── fig2_regression_coefficients.png
│   │   ├── fig3_sensitivity_analysis.png
│   │   └── fig4_quadrant_matrix.png
│   └── sprites/                                # Banner, UI icons & 12 villager portraits
├── data/
│   ├── raw/
│   │   └── stardew_save_data.xml               # Personal XML save snapshot (optional to ignore for privacy)
│   └── processed/
│       ├── npc_features.csv                    # Parsed modeling table (33 NPCs)
│       ├── raw_gift_items.csv                  # Raw parsed gift items
│       └── quality.csv                         # Gift preference quality table
├── images/                                     # Stage 1–4 notebook diagnostic figures
│   ├── gifts_vs_friendship.png
│   ├── correlation_heatmap.png
│   ├── regression_model_comparison.png
│   ├── regression_residuals.png
│   ├── classification_confusion_matrices.png
│   ├── classification_f1_scores.png
│   ├── decision_tree_close_friend.png
│   ├── stage3_feature_overview.png
│   ├── kmeans_k_selection.png
│   ├── kmeans_dbscan_profiles.png
│   ├── pca_scree_loadings.png
│   ├── pca_vs_tsne_clusters.png
│   ├── causal_confounding_check.png
│   ├── causal_dag.png
│   ├── causal_ps_overlap_ate.png
│   └── timeseries_snapshot_note.png
├── notebooks/
│   ├── 01_eda_and_hypothesis_tests.ipynb       # Stage 1: EDA & non-parametric tests
│   ├── 02_ml_regression_classification.ipynb   # Stage 2: Regression, CV & classification
│   ├── 03_clustering_pca_causal.ipynb          # Stage 3: K-Means, DBSCAN, PCA, t-SNE & confounding
│   ├── 04_causal_and_timeseries.ipynb          # Stage 4: DAG, IPW/Ridge ATE & snapshot audit
│   └── analysis.ipynb                          # Legacy initial exploration notebook
├── src/
│   ├── parse_save.py                           # Modular XML-to-CSV parser
│   ├── fig1_volume_vs_points.py
│   ├── fig2_regression_coefficients.py
│   ├── fig3_sensitivity_analysis.py
│   └── fig4_quadrant_matrix.py
└── README.md
```

---

## <img src="assets/sprites/bouquet.png" width="26"> 5. Villager Case Studies (Strategy Quadrants)

Twelve representative villagers (**3 per strategy quadrant**) illustrate how gifting volume and quality interact in actual gameplay:

| Portrait | Villager | Strategy Quadrant | Gifts Given | Quality Score | Friendship Points |
| :---: | :--- | :--- | :---: | :---: | :---: |
| <img src="assets/sprites/shane.png" width="44" alt="Shane"> | **Shane** | Many Gifts + High Quality *(Married)* | 58 | +1.38 | **3,581** *(Uncapped)* |
| <img src="assets/sprites/pam.png" width="44" alt="Pam"> | **Pam** | Many Gifts + High Quality | 33 | +0.73 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/willy.png" width="44" alt="Willy"> | **Willy** | Many Gifts + High Quality | 34 | +0.71 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/lewis.png" width="44" alt="Lewis"> | **Lewis** | Many Gifts + Low Quality | 17 | +0.29 | **2,417** |
| <img src="assets/sprites/clint.png" width="44" alt="Clint"> | **Clint** | Many Gifts + Low Quality | 29 | +0.24 | **2,297** |
| <img src="assets/sprites/marnie.png" width="44" alt="Marnie"> | **Marnie** | Many Gifts + Negative Quality *(Quantity Wins)* | 22 | -0.18 | **2,079** |
| <img src="assets/sprites/wizard.png" width="44" alt="Wizard"> | **Wizard** | Few Gifts + High Quality *(Quality Trap)* | 3 | +1.00 | **1,572** |
| <img src="assets/sprites/haley.png" width="44" alt="Haley"> | **Haley** | Few Gifts + High Quality | 12 | +0.83 | **1,510** |
| <img src="assets/sprites/harvey.png" width="44" alt="Harvey"> | **Harvey** | Few Gifts + High Quality | 14 | +0.93 | **1,187** |
| <img src="assets/sprites/pierre.png" width="44" alt="Pierre"> | **Pierre** | Few Gifts + Low Quality *(Baseline)* | 9 | +0.33 | **1,166** |
| <img src="assets/sprites/george.png" width="44" alt="George"> | **George** | Few Gifts + Negative Quality *(Baseline)* | 5 | -0.40 | **901** |
| <img src="assets/sprites/maru.png" width="44" alt="Maru"> | **Maru** | Few Gifts + Negative Quality *(Baseline)* | 10 | -0.40 | **335** |

> Showing 12 representative villagers across the four gift-strategy quadrants. Full dataset ($n = 33$) is available in [`data/processed/npc_features.csv`](data/processed/npc_features.csv) and [`data/processed/quality.csv`](data/processed/quality.csv).

---

## <img src="assets/sprites/stardrop.png" width="26"> 6. Core Statistical Report & Figures

### Figure 1 — Friendship Points Rise with Gift Volume
![Gift Volume vs Friendship Points](assets/figures/fig1_volume_vs_points.png)
- **Strong Positive Correlation:** Total gift count correlates strongly with friendship scores ($r = 0.82$).
- **Game Ceiling & Spouse Effect:** Non-marriageable villagers flatten at **2,749 points** (e.g., Pam, Willy), while spouse mechanics let **Shane** (58 gifts, **3,581 points**) push above the standard cap.

### Figure 2 — Multiple Regression Coefficients (HC3 Robust SE)
![Multiple Regression Coefficients](assets/figures/fig2_regression_coefficients.png)
- **Volume Outweighs Quality:** With both standardized predictors jointly modeled ($n = 33, R^2 = 0.70$) using HC3 heteroscedasticity-consistent standard errors, **gift volume** ($\beta = 0.72, p < 0.001$) is strongly significant while **gift quality** ($\beta = 0.21, p = 0.148$) has a confidence interval crossing zero.

### Figure 3 — Sensitivity Analysis (Outlier & Romance Check)
![Sensitivity Analysis](assets/figures/fig3_sensitivity_analysis.png)
- **Robustness Confirmed:** Excluding exceptional romance villagers (**Shane** and **Leah**, leaving $n = 31$) preserves the core finding—gift volume remains statistically significant while gift quality remains non-significant.

### Figure 4 — Four-Quadrant Summary (Median Split)
![Four-Quadrant Summary](assets/figures/fig4_quadrant_matrix.png)
- **Quantity Beats Quality in Practice:** Villagers receiving **many gifts with low quality** (e.g., Lewis, Clint, Marnie, Robin; median **2,017 points**) substantially outperform those receiving **few gifts with high quality** (e.g., Wizard, Vincent, Haley; median **1,405 points**).

---

## 7. Four-Stage DSA 210 Pipeline

Each stage notebook lives in `notebooks/`, resolves the repository root dynamically (`find_project_root`), sets `RANDOM_STATE = 42`, and exports diagnostics directly to `images/`.

### Stage 1 — EDA & Hypothesis Tests (`notebooks/01_eda_and_hypothesis_tests.ipynb`)
- **Focus:** Distributional inspection, missingness/constant-column audit, bivariate scatter/boxplot checks by relationship status, correlation heatmap, and non-parametric hypothesis testing suited to small, skewed samples ($n = 33$).
- **Key Outputs:** `images/gifts_vs_friendship.png`, `images/correlation_heatmap.png`.

<details>
<summary><b>View Stage 1 Diagnostic Plots</b></summary>
<br>
<img src="images/gifts_vs_friendship.png" alt="Gifts vs Friendship" width="90%">
<br><br>
<img src="images/correlation_heatmap.png" alt="Correlation Heatmap" width="60%">
</details>

### Stage 2 — Supervised Learning: Regression & Classification (`notebooks/02_ml_regression_classification.ipynb`)
- **Regression (`friendship_points`):** Compares `DummyRegressor (mean)`, Multiple Linear Regression, and Degree-2 Polynomial Regression (polynomial expansion restricted to `gift_count` to avoid exploding one-hot dimensions). Evaluated with Test MAE, RMSE, $R^2$, **5-fold CV RMSE**, and residual diagnostics (`test_size = 0.25`).
- **Classification (`hearts >= 8`):** Uses stratified splitting to benchmark `DummyClassifier`, Logistic Regression, k-NN ($k=5$), depth-limited Decision Tree (`max_depth=3`), and Random Forest (`n_estimators=200`) across Precision, Recall, Specificity, F1, confusion matrices, and tree feature importances.
- **Leakage Guard:** Drops `npc_name`, `hearts`, and zero-variance `gifts_today`; all scalers/encoders sit inside `Pipeline`/`ColumnTransformer`.

<details>
<summary><b>View Stage 2 Diagnostic Plots</b></summary>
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

### Stage 3 — Unsupervised Learning & Confounding Check (`notebooks/03_clustering_pca_causal.ipynb`)
- **Clustering:** Excludes `friendship_points` and `hearts` to segment purely on behavioral/status features; selects $K \in \{2, 3, 4, 5, 6\}$ via Elbow (WCSS/inertia) and Silhouette Score, profiles clusters *post-hoc*, and flags outliers via `DBSCAN(eps=1.4, min_samples=3)`.
- **Dimensionality Reduction:** Inspects PCA scree plot and PC1/PC2 feature loadings, then compares 2D PCA against 2D t-SNE (`perplexity = min(8, n - 1)`) with top-5 NPC annotations.
- **Confounding Check:** Compares crude vs. `is_marriageable`-stratified mean differences in `friendship_points` for gifting activity (`gift_count > 0`).

<details>
<summary><b>View Stage 3 Diagnostic Plots</b></summary>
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

### Stage 4 — Causal Inference & Time Series Audit (`notebooks/04_causal_and_timeseries.ipynb`)
- **Causal DAG & Estimators:** Maps `status`, `is_marriageable`, and `talked_today` as confounders between treatment $T$ (`gift_quality` if available, otherwise weekly gifting proxy `gift_count >= 1`) and outcome `friendship_points`. Compares Naive Difference, clipped Hajek **IPW** ($e(x) \in [0.05, 0.95]$) with propensity overlap histogram, and **Ridge** ($\alpha = 1.0$) outcome adjustment.
- **Time Series Gate:** Programmatically counts XML save files under `data/`. Because only **1 cross-sectional snapshot** exists, AR/ARIMA forecasting is intentionally omitted rather than fabricating a pseudo-timeline.

<details>
<summary><b>View Stage 4 Diagnostic Plots</b></summary>
<br>
<img src="images/causal_dag.png" alt="Causal DAG" width="75%">
<br><br>
<img src="images/causal_ps_overlap_ate.png" alt="Propensity Score Overlap and ATE" width="85%">
<br><br>
<img src="images/timeseries_snapshot_note.png" alt="Time Series Snapshot Audit" width="85%">
</details>

---

## <img src="assets/sprites/joja.png" width="26"> 8. Methodological Safeguards & Limitations

- **Observational Scope vs. Game Rules:** Because gifting mechanically grants friendship points in *Stardew Valley*, regression and causal checks represent an empirical strategy comparison under actual play constraints—not a randomized controlled trial.
- **Small Sample Variance ($n = 33$):** With 33 villagers total (~8 in a 25% test split), single-split test metrics and propensity weights can swing sharply; **5-fold CV**, HC3 robust standard errors, and qualitative error inspection are prioritized alongside point estimates.
- **Target Leakage & Zero-Variance Pruning:** `hearts` is excluded from all predictive and clustering feature matrices, and constant columns (`gifts_today = 0`) are automatically dropped prior to scaling.
- **Right-Censoring & Unlogged Events:** Non-marriageable villagers plateau at **2,749 points**. Daily conversations (+20 pts), birthday multipliers ($8\times$), item star quality (silver/gold/iridium), and quest rewards lack full timestamped logs in a single save XML, contributing to the ~30% unexplained variance in OLS.
- **Single-Snapshot Constraint:** Without longitudinal multi-day XML backups, time-series models (AR/ARIMA) are scientifically inappropriate and intentionally excluded.
- **t-SNE & DBSCAN Sensitivity:** t-SNE plots reflect local neighborhoods rather than global distances, and DBSCAN noise labels (`-1`) depend strongly on `eps` and `min_samples` at $n = 33$.

---

## <img src="assets/sprites/scepter.png" width="26"> 9. Reproducibility & Execution Order

### 1) Environment Setup
Python **3.10+** is recommended (notebooks also run on Python 3.9 with a VS Code kernel EOL warning):

```bash
git clone https://github.com/dilaraozturk41/dsa210-project.git
cd dsa210-project
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pandas numpy matplotlib seaborn scipy scikit-learn statsmodels jupyter
```

### 2) Parse the Save File & Run All Four Notebooks
Run the parser first (requires `data/raw/stardew_save_data.xml`), then open and execute the stage notebooks in sequence via **Kernel → Restart & Run All**:

```bash
python3 src/parse_save.py
```

Execution order:
1. `notebooks/01_eda_and_hypothesis_tests.ipynb`
2. `notebooks/02_ml_regression_classification.ipynb`
3. `notebooks/03_clustering_pca_causal.ipynb`
4. `notebooks/04_causal_and_timeseries.ipynb`

*(Note: `notebooks/analysis.ipynb` is retained strictly as legacy exploratory work.)*

### 3) Regenerate Standalone Report Figures (`fig1`–`fig4`)
```bash
python3 src/fig1_volume_vs_points.py --save data/raw/stardew_save_data.xml --outdir assets/figures
python3 src/fig2_regression_coefficients.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig3_sensitivity_analysis.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig4_quadrant_matrix.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
```

---

## 10. Future Work
- **Longitudinal Save Collection:** Archive daily or weekly `stardew_save_data.xml` backups to construct a true panel dataset and evaluate naive vs. AR/ARIMA forecasting with time-ordered splits.
- **Richer Interaction Logs:** Parse or record birthday multipliers, item star tiers, and conversation streaks to shrink unexplained variance and strengthen causal adjustment.
- **Cross-Playthrough Comparison:** Pool multiple save files across different playstyles (e.g., speedrun vs. casual farming) to increase sample size beyond $n = 33$ and test generalizability.

---

## 11. Author & Credits
- **Author:** Dilara Öztürk — DSA 210 Term Project, Sabancı University (`dilaraozturk41/dsa210-project`)
- **Artwork & Icons:** Character portraits and UI sprites courtesy of the [Stardew Valley Wiki](https://stardewvalleywiki.com/Stardew_Valley_Wiki) (ConcernedApe).