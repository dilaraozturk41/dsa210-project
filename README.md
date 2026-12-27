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
  <img src="https://img.shields.io/badge/Personal%20Data-Stardew%20Valley%20v1.6.15-4E9A06" alt="Personal Data">
  <img src="https://img.shields.io/badge/Pipeline-EDA%20%7C%20ML%20%7C%20Unsupervised%20%7C%20Causal-0A66C2" alt="Pipeline">
  <img src="https://img.shields.io/badge/Course-DSA%20210%20Term%20Project-orange" alt="Course">
</p>

> <img src="assets/sprites/stardrop.png" width="18" alt="Stardrop"> **TL;DR (30-Second Read)**
> - **Question:** Under a strict 2-gifts/week limit, does giving rare *Loved* gifts beat giving frequent ordinary gifts?
> - **Data:** Personal *Stardew Valley* save (`stardew_save_data.xml`, v1.6.15) — **82.4 hours**, **209 in-game days**, **33 villagers**.
> - **Core Finding:** **Gift volume wins.** In OLS with HC3 robust SEs ($R^2 = 0.70, n = 33$), volume strongly predicts friendship ($\beta = 0.72, p < 0.001$), while gift quality shows no significant independent effect ($\beta = 0.21, p = 0.148$).
> - **Engineering Discipline:** Full 4-stage pipeline with leakage prevention (`hearts` excluded), zero-variance pruning (`gifts_today` dropped), outlier sensitivity check ($n = 31$), IPW/Ridge checks, and an intentional skip of invalid single-snapshot AR/ARIMA forecasting.

---

## <img src="assets/sprites/prismatic.png" width="24" alt="Prismatic Shard"> Project Navigation

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="#motivation">
        <img src="assets/sprites/bouquet.png" width="28" alt="Bouquet"><br>
        <b>1. Motivation</b>
      </a><br><br>
      Turning an 82.4-hour gameplay dilemma into a testable optimization question—with context for non-players.
    </td>
    <td width="33%" valign="top">
      <a href="#data-sources">
        <img src="assets/sprites/chest.png" width="28" alt="Chest"><br>
        <b>2. Data Sources</b>
      </a><br><br>
      Personal XML save fingerprint (v1.6.15, 209 days, 33 villagers) joined with Stardew Valley Wiki preference tiers.
    </td>
    <td width="33%" valign="top">
      <a href="#methodology">
        <img src="assets/sprites/scepter.png" width="28" alt="Scepter"><br>
        <b>4. Methodology</b>
      </a><br><br>
      From raw XML to leak-free ML pipelines, plus the reasoning behind every statistical safeguard.
    </td>
  </tr>
  <tr>
    <td colspan="3" align="center">
      <a href="#research-questions">
        <img src="assets/sprites/marnie.png" width="24" alt="Marnie">
        <b>3. Research Questions &amp; Hypotheses</b>
        <img src="assets/sprites/stardrop.png" width="20" alt="Stardrop">
      </a>
      — Formal <code>RQ1–RQ4</code> and <code>H₁–H₄</code> null/alternative hypothesis matrix at α = 0.05.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="#exploratory-data-analysis">
        <img src="assets/sprites/prismatic.png" width="28" alt="Prismatic Shard"><br>
        <b>5. Exploratory Data Analysis</b>
      </a><br><br>
      20 visual diagnostics across <code>assets/figures/</code> and <code>images/</code> examining skewness, ceilings, and status groups.
    </td>
    <td width="33%" valign="top">
      <a href="#findings">
        <img src="assets/sprites/stardrop.png" width="28" alt="Stardrop"><br>
        <b>6. Findings</b>
      </a><br><br>
      OLS/HC3 regression, romance-outlier check (<i>n</i> = 31), and quadrant medians showing consistency beats rarity.
    </td>
    <td width="33%" valign="top">
      <a href="#ml-results">
        <img src="assets/sprites/wizard.png" width="28" alt="Wizard"><br>
        <b>8. ML Results</b>
      </a><br><br>
      Supervised models, K-Means/DBSCAN, PCA/t-SNE, causal sensitivity checks, and snapshot forecasting limits.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="#case-studies">
        <img src="assets/sprites/shane.png" width="28" alt="Shane"><br>
        <b>7. Villager Case Studies</b>
      </a><br><br>
      Portrait-backed comparison of 12 representative villagers across all four gift-strategy quadrants.
    </td>
    <td width="33%" valign="top">
      <a href="#interactive-explorer">
        <img src="assets/sprites/chicken.png" width="28" alt="Chicken"><br>
        <b>9. Interactive Explorer</b>
      </a><br><br>
      Direct GitHub review experience now, plus roadmap for a single-page GitHub Pages quadrant explorer.
    </td>
    <td width="33%" valign="top">
      <a href="#reproducibility">
        <img src="assets/sprites/joja.png" width="28" alt="Joja"><br>
        <b>10. Limits &amp; Reproducibility</b>
      </a><br><br>
      Game-cap censoring, single-snapshot scope, repository tree, and step-by-step commands to rerun everything.
    </td>
  </tr>
</table>

---

<a id="motivation"></a>
## <img src="assets/sprites/bouquet.png" width="26" alt="Bouquet"> 1. Motivation & Domain Context

After **82.4 hours (209 in-game days)** of playing *Stardew Valley*, every player runs into the same practical trade-off: each villager can receive at most **2 gifts per week**. Should you hoard rare *Loved* items and gift sporadically, or hand out whatever you already have consistently?

- **For Non-Players:** Relationships span **33 villagers**, where every **250 friendship points** equals **1 heart**.
- **Preference Scale:** Every gifted item maps to five tiers scored from **−2 to +2**: *Loved* (`+2`), *Liked* (`+1`), *Neutral* (`0`), *Disliked* (`−1`), and *Hate* (`−2`).
- **Ceiling & Marriage Rules:** Non-marriageable villagers flatten at a hard **2,749-point cap** in this save, while married spouses (e.g., Shane) can exceed that standard ceiling.
- **Why It Makes a Strong Data Project:** Personal save XML behaves like a real observational dataset—complete with right-censoring, spouse outliers, confounding, zero-variance fields, and target-leakage traps.

---

<a id="data-sources"></a>
## <img src="assets/sprites/chest.png" width="26" alt="Chest"> 2. Data Sources & Save Fingerprint

This project uses **100% personal gameplay data** paired with public game-rule metadata:

| Attribute | Value |
| :--- | :--- |
| **Primary Source** | Personal save file `stardew_save_data.xml` (*Stardew Valley* `v1.6.15`) |
| **Gameplay Span** | **82.4 hours** / **209 in-game days** (single cross-sectional snapshot) |
| **Population Covered** | **33 villagers** |
| **Secondary Reference** | *Stardew Valley Wiki* preference tiers (`−2` to `+2`) used to construct `quality.csv` |
| **Processed Datasets** | `npc_features.csv` (modeling table), `raw_gift_items.csv` (gift items), `quality.csv` (quality scores) |

### <img src="assets/sprites/chest.png" width="18" alt="Chest"> Feature Dictionary (`data/processed/npc_features.csv`)

| Column | Type | ML Role | Handling & Safeguards |
| :--- | :--- | :--- | :--- |
| `npc_name` | String | Identifier (excluded) | Plot annotations and outlier inspection only |
| `friendship_points` | Numeric | **Regression Target ($y_{\text{reg}}$)** | Cumulative score (2,749 cap for non-spouses) |
| `hearts` | Integer | **Excluded (Leakage)** | Deterministic transform of `friendship_points` (250 pts/heart); used solely to build binary label `hearts >= 8` |
| `gift_count` | Numeric | Feature (`X`) | Primary behavioral gift-volume predictor |
| `gifts_today` | Numeric | **Excluded (Zero Variance)** | Constant `0` across all 33 rows; automatically dropped (`nunique() > 1`) |
| `talked_today` | Boolean | Feature (`X`) / Confounder | Snapshot-day interaction indicator |
| `is_marriageable` | Boolean | Feature (`X`) / Confounder | Romance/marriage eligibility flag |
| `status` | Categorical | Feature (`X`) / Confounder | Relationship status (`OneHotEncoder(handle_unknown="ignore")`) |

---

<a id="research-questions"></a>
## <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard"> 3. Research Questions and Hypotheses

While parsing the save file and scoring gifts in `quality.csv`, a clear structural pattern emerged: favorite and romanced villagers tend to receive both more gifts *and* higher-quality gifts, while non-marriageable villagers hit a hard **2,749-point cap**. For this reason, the analysis evaluates gift volume, gift quality, and relationship status separately—asking not only whether gifting builds friendship, but whether *consistency* or *rarity* drives the gap.

- <img src="assets/sprites/chicken.png" width="16" alt=""> **RQ1.** Is cumulative gift volume (`gift_count`) independently associated with `friendship_points` across the 33 villagers?
- <img src="assets/sprites/prismatic.png" width="16" alt=""> **RQ2.** Holding gift volume constant, does average gift quality (`quality.csv`, `−2` to `+2`) independently predict `friendship_points`?
- <img src="assets/sprites/bouquet.png" width="16" alt=""> **RQ3.** Does the volume–friendship relationship hold after removing romance/marriage exceptions (Shane and Leah, $n = 31$) and adjusting for confounders (`talked_today`, `is_marriageable`, `status`)?
- <img src="assets/sprites/wizard.png" width="16" alt=""> **RQ4.** Without target leakage (`friendship_points` and `hearts` excluded), what distinct villager profiles emerge from unsupervised clustering, and how do they map onto the four gift-strategy quadrants?

| ID | Null Hypothesis ($H_0$) | Alternative Hypothesis ($H_1$) | Where Evaluated |
| :--- | :--- | :--- | :--- |
| **H1** | Cumulative gift volume has no independent association with `friendship_points` ($\beta_{\text{vol}} = 0$). | Cumulative gift volume is independently associated with `friendship_points` ($\beta_{\text{vol}} \neq 0$). | OLS + HC3 SE & Pearson $r$ ([§6](#findings), `fig1`–`fig2`) |
| **H2** | Holding gift volume constant, average gift quality has no independent association with `friendship_points` ($\beta_{\text{qual}} = 0$). | Holding gift volume constant, average gift quality is independently associated with `friendship_points` ($\beta_{\text{qual}} \neq 0$). | OLS + HC3 SE ([§6](#findings), `fig2`) |
| **H3** | After excluding romance/marriage outliers (Shane and Leah, $n = 31$), gift volume is no longer associated with `friendship_points`. | After excluding romance/marriage outliers ($n = 31$), gift volume remains associated with `friendship_points`. | Outlier Sensitivity Check ([§6](#findings), `fig3`) |
| **H4** | Median `friendship_points` do not differ between *Many Gifts + Low Quality* and *Few Gifts + High Quality* strategies. | Median `friendship_points` differ between *Many Gifts + Low Quality* and *Few Gifts + High Quality* strategies. | Median-Split Quadrant Matrix ([§6](#findings), `fig4`) |

*High/low volume and quality groups are defined by splitting villagers at the sample medians of `gift_count` and average `quality` score. Significance level: **$\alpha = 0.05$** (two-sided tests; HC3 heteroscedasticity-consistent standard errors in OLS). Stage 1 non-parametric tests and Stage 4 IPW/Ridge checks provide complementary robustness evaluations.*

---

<a id="methodology"></a>
## <img src="assets/sprites/scepter.png" width="26" alt="Scepter"> 4. Methodology & Why These Choices Matter

```text
Personal Save XML (v1.6.15) + Wiki Preference Tiers
        │
        ▼  src/parse_save.py
Processed CSVs (npc_features.csv, raw_gift_items.csv, quality.csv)
        │
        ▼  Automated Feature Guards
Drop npc_name, hearts (leakage), gifts_today (zero variance)
        │
        ├──► Stage 1: EDA & Non-Parametric Tests          (01_eda_and_hypothesis_tests.ipynb)
        ├──► Stage 2: Leak-Free Pipelines & 5-Fold CV     (02_ml_regression_classification.ipynb)
        ├──► Stage 3: K-Means, DBSCAN, PCA & t-SNE        (03_clustering_pca_causal.ipynb)
        └──► Stage 4: DAG, IPW/Ridge ATE & Snapshot Audit (04_causal_and_timeseries.ipynb)
```

### <img src="assets/sprites/scepter.png" width="18" alt="Scepter"> Engineering Judgment ("Why Not Just Fit Everything?")

| Decision | Problem Prevented | How It Is Handled |
| :--- | :--- | :--- |
| **Target Leakage & Zero-Variance Pruning** | Artificially inflated ML accuracy and useless scaling | `hearts` excluded from all `X` matrices; `gifts_today` auto-filtered (`nunique() > 1`); all scalers/encoders live inside `ColumnTransformer` + `Pipeline` |
| **HC3 Robust SEs & Non-Parametric Tests** | Fragile p-values from small $n$, skewness, and heteroscedasticity | Rank/distribution-aware tests in Stage 1 and HC3 heteroscedasticity-consistent SEs in OLS |
| **Observational Causal Framing** | Overclaiming randomized-trial causality from play logs | Stratified checks, clipped Hajek **IPW**, and **Ridge** adjustment reported strictly as *sensitivity analyses* |
| **Intentional Time-Series Skip** | Fabricating chronology from a single snapshot | Stage 4 programmatically counts XML snapshots under `data/` and skips AR/ARIMA when only 1 snapshot exists |

*All randomized steps fix `RANDOM_STATE = 42` and resolve paths dynamically via `find_project_root`.*

---

<a id="exploratory-data-analysis"></a>
## <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard"> 5. Exploratory Data Analysis

The repository produces **20 visual diagnostics** (**4 core report figures** in `assets/figures/` and **16 stage notebook diagnostics** in `images/`). Stage 1 ([`01_eda_and_hypothesis_tests.ipynb`](notebooks/01_eda_and_hypothesis_tests.ipynb)) inspects distributions, skewness, status gaps, correlations, and the 2,749-point game ceiling.

![Gift Volume vs Friendship Points](assets/figures/fig1_volume_vs_points.png)

<details>
<summary><b><img src="assets/sprites/prismatic.png" width="18" alt=""> Expand Stage 1 Notebook Diagnostics (2 plots)</b></summary>
<br>
<img src="images/gifts_vs_friendship.png" alt="Gifts vs Friendship" width="90%">
<br><br>
<img src="images/correlation_heatmap.png" alt="Correlation Heatmap" width="60%">
</details>

---

<a id="findings"></a>
## <img src="assets/sprites/stardrop.png" width="26" alt="Stardrop"> 6. Findings & Statistical Evidence

| Analysis / Hypothesis | Verified Result | Decision & Takeaway (`α = 0.05`) |
| :--- | :--- | :--- |
| **Correlation & Volume (`H1`)** | Pearson **$r = 0.82$**; OLS + HC3 Volume **$\beta = 0.72, p < 0.001$** ($R^2 = 0.70$) | **Reject $H_0$** — Friendship points climb strongly and independently with cumulative gift count |
| **Gift Quality (`H2`)** | OLS + HC3 Quality **$\beta = 0.21, p = 0.148$** ($R^2 = 0.70$) | **Fail to reject $H_0$** — Quality's confidence interval crosses zero once volume is controlled |
| **Romance / Outlier Sensitivity (`H3`)** | Excluding **Shane** and **Leah** ($n = 31$) keeps result unchanged | **Consistent with H1** — Driven by general gifting behavior, not solely marriage exceptions |
| **Median-Split Quadrant Check (`H4`)** | *Many Gifts + Low Quality*: **2,017 pts** vs. *Few Gifts + High Quality*: **1,405 pts** | **Directional gap (+612 pts)** — Showing up consistently beats hoarding rare *Loved* gifts |

### <img src="assets/sprites/stardrop.png" width="18" alt="Stardrop"> Multiple Regression Coefficients (HC3 Robust SE)
![Multiple Regression Coefficients](assets/figures/fig2_regression_coefficients.png)

### <img src="assets/sprites/prismatic.png" width="18" alt="Prismatic Shard"> Outlier Sensitivity & Four-Quadrant Strategy Matrix
<p align="center">
  <img src="assets/figures/fig3_sensitivity_analysis.png" alt="Sensitivity Analysis" width="49%">
  <img src="assets/figures/fig4_quadrant_matrix.png" alt="Four-Quadrant Summary" width="49%">
</p>

> <img src="assets/sprites/bouquet.png" width="18" alt="Bouquet"> **Practical Takeaway:** Because the weekly cap rewards frequency over perfection, *average gifts given consistently* reliably outscore *rare Loved gifts* in real gameplay.

---

<a id="case-studies"></a>
## <img src="assets/sprites/bouquet.png" width="24" alt="Bouquet"> 7. Villager Case Studies (12 Representative Characters)

Three villagers per quadrant illustrate the strategy trade-off directly from the save file:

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

*Full dataset ($n = 33$) is available in [`data/processed/npc_features.csv`](data/processed/npc_features.csv) and [`data/processed/quality.csv`](data/processed/quality.csv).*

---

<a id="ml-results"></a>
## <img src="assets/sprites/wizard.png" width="26" alt="Wizard"> 8. ML, Unsupervised & Causal Results (Stages 2–4)

Exact fold metrics, confusion matrices, cluster profiles, and ATE tables render directly inside each executed notebook—click the links below to inspect full outputs, or expand the galleries for saved diagnostics:

| Stage & Notebook | Task & Models Compared | Key Methodological Takeaway |
| :--- | :--- | :--- |
| **Stage 2 — Supervised ML**<br>[`02_ml_regression_classification.ipynb`](notebooks/02_ml_regression_classification.ipynb) | **Regression** (`friendship_points`): Dummy, Linear, Degree-2 Poly (`gift_count` only)<br>**Classification** (`hearts >= 8`): Dummy, LogReg, k-NN ($k=5$), Tree (`max_depth=3`), Random Forest (`200`) | With only 33 villagers (~8 in a 25% test split), single-split metrics carry high variance; evaluate primarily via **5-fold CV RMSE**, residual plots, and error inspection |
| **Stage 3 — Unsupervised**<br>[`03_clustering_pca_causal.ipynb`](notebooks/03_clustering_pca_causal.ipynb) | **K-Means** ($K \in \{2..6\}$, Elbow & Silhouette), **DBSCAN** (`eps=1.4, min_samples=3`), **PCA** scree/loadings, **t-SNE**, stratified confounding check | Clusters formed without seeing target labels; post-hoc profiles link behavioral groups to friendship (`RQ4`). t-SNE captures *local* structure only |
| **Stage 4 — Causal & Time Series**<br>[`04_causal_and_timeseries.ipynb`](notebooks/04_causal_and_timeseries.ipynb) | **DAG**, Naive vs. clipped Hajek **IPW** ($e(x) \in [0.05, 0.95]$) vs. **Ridge** ($\alpha=1.0$); XML snapshot count audit | Observational adjustment tests confounding sensitivity (`RQ3`); **AR/ARIMA is skipped** because only 1 cross-sectional snapshot exists |

<details>
<summary><b><img src="assets/sprites/wizard.png" width="18" alt=""> Expand Stage 2 Supervised Plots (5 plots)</b></summary>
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

<details>
<summary><b><img src="assets/sprites/prismatic.png" width="18" alt=""> Expand Stage 3 Clustering, PCA & t-SNE Plots (6 plots)</b></summary>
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

<details>
<summary><b><img src="assets/sprites/scepter.png" width="18" alt=""> Expand Stage 4 Causal & Snapshot Audit Plots (3 plots)</b></summary>
<br>
<img src="images/causal_dag.png" alt="Causal DAG" width="75%">
<br><br>
<img src="images/causal_ps_overlap_ate.png" alt="Propensity Score Overlap and ATE" width="85%">
<br><br>
<img src="images/timeseries_snapshot_note.png" alt="Time Series Snapshot Audit" width="85%">
</details>

---

<a id="interactive-explorer"></a>
## <img src="assets/sprites/chicken.png" width="26" alt="Chicken"> 9. Presentation & Interactive Explorer *(Roadmap)*

Everything required to review this project renders **directly on GitHub**—no PPTX downloads or external setup needed:
- **Right now:** Inline narrative, 12-portrait case study table, collapsible diagnostic galleries, and fully executed Jupyter notebooks (`01` → `04`).
- **Planned enhancement (GitHub Pages):** A lightweight single-page explorer allowing reviewers to filter all 33 villagers by status/marriageability/quadrant, hover over portrait scatter points, and inspect limitations alongside each chart.

---

<a id="reproducibility"></a>
## <img src="assets/sprites/joja.png" width="26" alt="Joja"> 10. Limitations, Repository Tree & Reproducibility

### <img src="assets/sprites/joja.png" width="18" alt="Joja"> Honest Limitations
- **Observational Game Mechanics:** Because gifting directly grants friendship points in *Stardew Valley*, regressions and IPW/Ridge checks compare *player strategies* rather than testing hidden causal laws via an RCT.
- **Small Sample & Right-Censoring:** $n = 33$ villagers yields wide uncertainty on test splits and extreme IPW weights; non-marriageable villagers also hit a hard **2,749-point cap**.
- **Unlogged Variance (~30% unexplained in OLS):** Daily talks (+20 pts), birthday multipliers ($8\times$), item star quality (silver/gold/iridium), and quest rewards are not fully timestamped in a single save XML.
- **Single Snapshot:** True longitudinal forecasting (AR/ARIMA) requires multi-day XML backups; none are fabricated here.
- **Parameter Sensitivity:** DBSCAN `-1` noise labels shift sharply with `eps`/`min_samples`, and t-SNE reflects local neighborhoods rather than global distances.

### <img src="assets/sprites/chest.png" width="18" alt="Chest"> Repository Tree
```text
dsa210-project/
├── assets/
│   ├── figures/        # High-resolution report figures (fig1..fig4)
│   └── sprites/        # Banner, UI icons & 12 villager portraits
├── data/
│   ├── raw/            # stardew_save_data.xml (personal v1.6.15 snapshot)
│   └── processed/      # npc_features.csv, raw_gift_items.csv, quality.csv
├── images/             # 16 Stage 1–4 notebook diagnostic plots
├── notebooks/
│   ├── 01_eda_and_hypothesis_tests.ipynb
│   ├── 02_ml_regression_classification.ipynb
│   ├── 03_clustering_pca_causal.ipynb
│   ├── 04_causal_and_timeseries.ipynb
│   └── analysis.ipynb  # Legacy initial exploration
├── src/
│   ├── parse_save.py
│   └── fig1..fig4_*.py
├── requirements.txt
└── README.md
```

### <img src="assets/sprites/chicken.png" width="18" alt="Chicken"> Reproduce Locally
```bash
git clone [https://github.com/dilaraozturk41/dsa210-project.git](https://github.com/dilaraozturk41/dsa210-project.git)
cd dsa210-project
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 1. Parse raw XML save into data/processed/
python3 src/parse_save.py

# 2. Run notebooks 01 → 04 in order via Kernel → Restart & Run All

# 3. Regenerate standalone report figures (fig1..fig4)
python3 src/fig1_volume_vs_points.py --save data/raw/stardew_save_data.xml --outdir assets/figures
python3 src/fig2_regression_coefficients.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig3_sensitivity_analysis.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig4_quadrant_matrix.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
```

---

## <img src="assets/sprites/scepter.png" width="22" alt="Scepter"> Author & Credits
- **Author:** Dilara Öztürk — DSA 210 Term Project, Sabancı University (`dilaraozturk41/dsa210-project`)
- **Artwork & Icons:** Character portraits and game icons courtesy of the [Stardew Valley Wiki](https://stardewvalleywiki.com/Stardew_Valley_Wiki) (ConcernedApe).

<p align="center">
  <img src="assets/sprites/chicken.png" width="26" alt="Chicken">
  <img src="assets/sprites/bouquet.png" width="26" alt="Bouquet">
  <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard">
  <img src="assets/sprites/stardrop.png" width="26" alt="Stardrop">
  <img src="assets/sprites/chest.png" width="26" alt="Chest">
  <img src="assets/sprites/scepter.png" width="26" alt="Scepter">
</p>