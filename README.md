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
> - **Data:** Personal *Stardew Valley* save (`stardew_save_data.xml`, v1.6.15) — **82.4 hours**, **209 in-game days**, **33 villagers**, **0 missing values**.
> - **Core Finding:** **Gift volume wins.** In OLS with HC3 robust SEs ($R^2 = 0.70, n = 33$), cumulative volume strongly predicts friendship ($\beta = 0.72, p < 0.001$), while gift quality shows no significant independent effect ($\beta = 0.21, p = 0.148$).
> - **ML & Engineering Highlights:** Unified cumulative-gift pipeline across all 4 notebooks; `hearts` leakage blocked and zero-variance columns (`gifts_today`, `talked_today`) dropped in Stage 2; **Linear Regression** cuts 5-Fold CV RMSE from `818.16` (Dummy) to **`365.25`**; **LogReg & Random Forest** reach **`F1 = 0.800`**; **K-Means `K = 4`** (`Silhouette = 0.645`); outlier sensitivity check ($n = 31$), IPW/Ridge checks, and an intentional skip of single-snapshot AR/ARIMA forecasting.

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
      Unified raw XML → CSV pipeline, leak-free ML guards, and the reasoning behind every statistical safeguard.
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
      Visual diagnostics across <code>assets/figures/</code> and <code>images/</code> examining skewness, ceilings, and status groups.
    </td>
    <td width="33%" valign="top">
      <a href="#findings">
        <img src="assets/sprites/stardrop.png" width="28" alt="Stardrop"><br>
        <b>6. Findings</b>
      </a><br><br>
      OLS/HC3 regression, Stage 1 non-parametric tests, romance-outlier check (<i>n</i> = 31), and quadrant medians.
    </td>
    <td width="33%" valign="top">
      <a href="#ml-results">
        <img src="assets/sprites/wizard.png" width="28" alt="Wizard"><br>
        <b>8. ML Results</b>
      </a><br><br>
      Full benchmark tables for supervised models, K-Means/DBSCAN, PCA/t-SNE, causal ATE checks, and snapshot audit.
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
      Game-cap censoring, data validation &amp; privacy, repository tree, and commands to rerun everything.
    </td>
  </tr>
  <tr>
    <td colspan="3" align="center">
      <a href="#data-quality"><b>Data Quality &amp; Privacy</b></a> &nbsp;·&nbsp;
      <a href="#ai-use-statement"><b>11. AI Use Statement</b></a> &nbsp;·&nbsp;
      <a href="#references"><b>12. References &amp; Credits</b></a>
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
| **Population Covered** | **33 villagers** (`0` missing values across all 11 columns) |
| **Secondary Reference** | *Stardew Valley Wiki* preference tiers (`−2` to `+2`) used to construct `quality.csv` |
| **Processed Datasets** | `npc_features.csv` (`33 × 11` unified modeling table), `raw_gift_items.csv` (gift items), `quality.csv` (quality scores) |

### <img src="assets/sprites/chest.png" width="18" alt="Chest"> Feature Dictionary (`data/processed/npc_features.csv`)

| Column | Type | Summary (`n = 33`, `0` Missing) | ML Role & Safeguards |
| :--- | :--- | :--- | :--- |
| `npc_name` | String | Villager identifier (33 NPCs) | **Excluded (ID)** — plot annotations & outlier inspection only |
| `friendship_points` | Integer | Range `335`–`3,581`; mean `1,484.5`, std `811.9`, median `1,405.0`, IQR `1,215.0`, skew `0.54` | **Regression Target ($y_{\text{reg}}$)** — `2,749` cap for non-spouses |
| `hearts` | Integer | `friendship_points // 250` (`1`–`14`; mean `5.42`, std `3.19`, median `5.0`) | **Excluded (Leakage)** — used solely to derive `close_friend` (`>= 8`) |
| `gift_count` | Integer | Cumulative gifts from `<giftedItems>` (`1`–`58`; mean `16.09`, std `11.75`, median `14.0`, IQR `11.0`) | **Core Feature (`X`)** — primary behavioral gift-volume predictor |
| `gifts_this_week` | Integer | Current-week counter from `<GiftsThisWeek>` (`0`–`2`; mean `0.48`, std `0.62`, median `0.0`) | **Control Feature (`X`)** — short-term gifting indicator |
| `gifts_today` | Integer | Constant `0.0` across all 33 rows | **Excluded (Zero Variance)** — auto-dropped in Stage 2 (`nunique() <= 1`) |
| `talked_today` | Boolean | Constant `False` across all 33 rows | **Excluded in Stage 2 (Zero Variance)** — auto-dropped in NB02 |
| `is_marriageable` | Boolean | `12` `True`, `21` `False` | **Feature (`X`) / Confounder** — romance/marriage eligibility flag |
| `status` | Categorical | Relationship status (`Friendly`, `Dating`, `Married`) | **Feature (`X`) / Confounder** — `OneHotEncoder(handle_unknown="ignore")` |
| `last_gift_date` | String | In-game date of last gift (e.g., `Y2-winter-10`) | **Excluded (Metadata)** — snapshot inspection only |
| `avg_quality` | Float | Mean Wiki gift preference (`−2` to `+2`; observed `−0.600`–`1.379`, mean `0.316`, std `0.520`, median `0.333`) | **Quality Feature (`X`)** — merged from `data/processed/quality.csv` |

---

<a id="research-questions"></a>
## <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard"> 3. Research Questions and Hypotheses

While parsing the save file and scoring gifts in `quality.csv`, a clear structural pattern emerged: favorite and romanced villagers tend to receive both more gifts *and* higher-quality gifts, while non-marriageable villagers hit a hard **2,749-point cap**. For this reason, the analysis evaluates gift volume, gift quality, and relationship status separately—asking not only whether gifting builds friendship, but whether *consistency* or *rarity* drives the gap.

- <img src="assets/sprites/chicken.png" width="16" alt=""> **RQ1.** Is cumulative gift volume (`gift_count`) independently associated with `friendship_points` across the 33 villagers?
- <img src="assets/sprites/prismatic.png" width="16" alt=""> **RQ2.** Holding gift volume constant, does average gift quality (`avg_quality`, `−2` to `+2`) independently predict `friendship_points`?
- <img src="assets/sprites/bouquet.png" width="16" alt=""> **RQ3.** Does the volume–friendship relationship hold after removing romance/marriage exceptions (Shane and Leah, $n = 31$) and adjusting for confounders (`talked_today`, `is_marriageable`, `status`)?
- <img src="assets/sprites/wizard.png" width="16" alt=""> **RQ4.** Without target leakage (`friendship_points` and `hearts` excluded), what distinct villager profiles emerge from unsupervised clustering, and how do they map onto the four gift-strategy quadrants?

| ID | Null Hypothesis ($H_0$) | Alternative Hypothesis ($H_1$) | Where Evaluated |
| :--- | :--- | :--- | :--- |
| **H1** | Cumulative gift volume has no independent association with `friendship_points` ($\beta_{\text{vol}} = 0$). | Cumulative gift volume is independently associated with `friendship_points` ($\beta_{\text{vol}} \neq 0$). | OLS + HC3 SE, Pearson $r$ ([§6](#findings), `fig1`–`fig2`) & Spearman ([NB01](notebooks/01_eda_and_hypothesis_tests.ipynb)) |
| **H2** | Holding gift volume constant, average gift quality has no independent association with `friendship_points` ($\beta_{\text{qual}} = 0$). | Holding gift volume constant, average gift quality is independently associated with `friendship_points` ($\beta_{\text{qual}} \neq 0$). | OLS + HC3 SE ([§6](#findings), `fig2`) & univariate Mann-Whitney U ([NB01](notebooks/01_eda_and_hypothesis_tests.ipynb)) |
| **H3** | After excluding romance/marriage outliers (Shane and Leah, $n = 31$), gift volume is no longer associated with `friendship_points`. | After excluding romance/marriage outliers ($n = 31$), gift volume remains associated with `friendship_points`. | Outlier Sensitivity Check ([§6](#findings), `fig3`) & IPW/Ridge ([§8](#ml-results)) |
| **H4** | Median `friendship_points` do not differ between *Many Gifts + Low Quality* and *Few Gifts + High Quality* strategies. | Median `friendship_points` differ between *Many Gifts + Low Quality* and *Few Gifts + High Quality* strategies. | Median-Split Quadrant Matrix ([§6](#findings), `fig4`) |

*High/low volume and quality groups are defined by splitting villagers at the sample medians (`gift_count = 14.0`, `avg_quality = 0.333`). Significance level: **$\alpha = 0.05$** (two-sided tests; HC3 heteroscedasticity-consistent standard errors in OLS). Stage 1 non-parametric tests and Stage 4 IPW/Ridge checks provide complementary robustness evaluations.*

---

<a id="methodology"></a>
## <img src="assets/sprites/scepter.png" width="26" alt="Scepter"> 4. Methodology & Why These Choices Matter

```text
Personal Save XML (v1.6.15) + Wiki Preference Tiers (quality.csv)
        │
        ▼  src/parse_save.py  (unified <giftedItems> + <GiftsThisWeek> + quality merge)
data/processed/npc_features.csv  (33 villagers × 11 cols, 0 missing)
        │
        ▼  Automated Feature Guards (Stage 2)
Drop npc_name, hearts (leakage), last_gift_date, gifts_today & talked_today (zero variance)
        │
        ├──► Stage 1: EDA & Non-Parametric Tests          (01_eda_and_hypothesis_tests.ipynb)
        ├──► Stage 2: Leak-Free Pipelines & 5-Fold CV     (02_ml_regression_classification.ipynb)
        ├──► Stage 3: K-Means, DBSCAN, PCA & t-SNE        (03_clustering_pca_causal.ipynb)
        └──► Stage 4: DAG, IPW/Ridge ATE & Snapshot Audit (04_causal_and_timeseries.ipynb)
```

### <img src="assets/sprites/scepter.png" width="18" alt="Scepter"> Engineering Judgment ("Why Not Just Fit Everything?")

| Decision | Problem Prevented | How It Is Handled |
| :--- | :--- | :--- |
| **Unified Cumulative Gift Pipeline** | Weekly counter (`0–2`) vs. cumulative count (`1–58`) mismatch | `src/parse_save.py` and `src/stardew_common.py` both extract cumulative gifts from `<giftedItems>`, keep `<GiftsThisWeek>` in `gifts_this_week`, and join `avg_quality` from `quality.csv` |
| **Target Leakage & Zero-Variance Pruning** | Artificially inflated ML accuracy and useless scaling | `hearts` excluded from all `X` matrices; `gifts_today` and `talked_today` auto-filtered in Stage 2 (`nunique() <= 1`); all scalers/encoders live inside `ColumnTransformer` + `Pipeline` |
| **HC3 Robust SEs & Non-Parametric Tests** | Fragile p-values from small $n$, skewness, and heteroscedasticity | Mann-Whitney U, Spearman, and Kruskal-Wallis in Stage 1; HC3 heteroscedasticity-consistent SEs in OLS |
| **Observational Causal Framing** | Overclaiming randomized-trial causality from play logs | Stratified checks, clipped Hajek **IPW** ($e(x) \in [0.05, 0.95]$), and **Ridge** adjustment reported strictly as *sensitivity analyses* |
| **Intentional Time-Series Skip** | Fabricating chronology from a single snapshot | Stage 4 programmatically counts XML snapshots under `data/` and skips AR/ARIMA when only 1 snapshot exists |

*All randomized steps fix `RANDOM_STATE = 42` and resolve paths dynamically via `find_project_root`.*

---

<a id="exploratory-data-analysis"></a>
## <img src="assets/sprites/prismatic.png" width="26" alt="Prismatic Shard"> 5. Exploratory Data Analysis

Stage 1 ([`01_eda_and_hypothesis_tests.ipynb`](notebooks/01_eda_and_hypothesis_tests.ipynb)) inspects distributions (`friendship_points` skewness **`0.54`**), cumulative gifting volume (`1–58` gifts, median `14.0`, IQR `11.0`), quality scores (`−0.600` to `1.379`), status gaps, correlations, and the 2,749-point game ceiling. Report-ready figures live in `assets/figures/` (`fig1`–`fig4`), while executed notebook diagnostics are saved in `images/` (including `friendship_distribution.png`).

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
| **Correlation & Volume (`H1` — Report OLS)** | Pearson **$r = 0.82$**; OLS + HC3 Volume **$\beta = 0.72, p < 0.001$** ($R^2 = 0.70$) | **Reject $H_0$** — Friendship points climb strongly and independently with cumulative gift count |
| **Volume Rank Check (Stage 1 Spearman)** | **Spearman $r = 0.715, p = 2.8984 \times 10^{-6}$** (`n = 33`) | **Consistent with H1** — Rank-based check confirms strong association robust to Shane's leverage |
| **Gift Quality (`H2` — Controlled OLS)** | OLS + HC3 Quality **$\beta = 0.21, p = 0.148$** ($R^2 = 0.70$) | **Fail to reject $H_0$** — Quality's confidence interval crosses zero once volume is controlled |
| **Gift Quality (Stage 1 Univariate)** | **Mann-Whitney U** (`avg_quality ≥ 0.333`, `n = 17 vs. 16`): **`U = 213.00, p = 0.0059`** (`+726.7` pts / `~2.91` hearts) | **Confounding evidence** — Significant *without* volume control, non-significant *with* it |
| **Marriageability (Stage 1 Kruskal-Wallis)** | `is_marriageable` (`12 True` vs. `21 False`): **`H = 1.02, p = 0.3122`** | **Fail to reject $H_0$** — Marriage eligibility alone does not shift friendship distributions |
| **Romance / Outlier Sensitivity (`H3`)** | Excluding **Shane** and **Leah** ($n = 31$) keeps result unchanged | **Consistent with H1** — Driven by general gifting behavior, not solely marriage exceptions |
| **Median-Split Quadrant Check (`H4`)** | *Many Gifts + Low Quality*: **2,017 pts** vs. *Few Gifts + High Quality*: **1,405 pts** | **Directional gap (+612 pts)** — Showing up consistently beats hoarding rare *Loved* gifts |

> <img src="assets/sprites/prismatic.png" width="18" alt=""> **Why univariate quality looks significant (`p = 0.0059`) while multiple regression does not (`p = 0.148`):** Favorite villagers receive *both* more gifts and better gifts. Looking at quality alone picks up that overlap; controlling for cumulative volume in OLS + HC3 isolates the true driver—**gifting consistency**.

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

All notebooks were executed end-to-end (`Kernel → Restart & Run All`) on the unified `data/processed/npc_features.csv` (`33 × 11`, `0` missing values):

| Stage & Notebook | Task & Models Compared | Headline Quantitative Result |
| :--- | :--- | :--- |
| **Stage 2 — Regression**<br>[`02_ml_regression_classification.ipynb`](notebooks/02_ml_regression_classification.ipynb) | `friendship_points` (`75/25` split + 5-Fold CV, `X`: 5 features): Dummy, Linear, Degree-2 Poly (`gift_count` only) | **Linear Regression** wins: Test RMSE **`341.96`**, Test MAE **`255.13`**, Test $R^2 =$ **`0.597`**, **5-Fold CV RMSE `365.25`** (vs. Dummy `818.16`) |
| **Stage 2 — Classification**<br>[`02_ml_regression_classification.ipynb`](notebooks/02_ml_regression_classification.ipynb) | `close_friend` (`hearts >= 8`, stratified `75/25`, `n_test = 9`: `3` pos / `6` neg): Dummy, LogReg, k-NN ($k=5$), Tree (`d=3`), RF (`200`) | **Logistic Regression & Random Forest** tied at **`F1 = 0.800`** (Precision `1.000`, Recall `0.667`, Specificity `1.000`) |
| **Stage 3 — Unsupervised**<br>[`03_clustering_pca_causal.ipynb`](notebooks/03_clustering_pca_causal.ipynb) | **K-Means** ($K \in \{2..6\}$), **DBSCAN** (`eps=1.4, min_samples=3`), **PCA**, **t-SNE** (`perplexity=8`) on `gift_count`, `talked_today`, `is_marriageable`, `status` | Best **K-Means `K = 4`** (`Silhouette = 0.645`) · **DBSCAN** flagged `2` outliers (**Shane**, **Leah**) · **PCA** PC1–PC2 explain **`96.4%`** variance |
| **Stage 3 — Stratification**<br>[`03_clustering_pca_causal.ipynb`](notebooks/03_clustering_pca_causal.ipynb) | High (`≥ 14` gifts) vs. low (`< 14` gifts) stratified by `is_marriageable` | Crude **`+1,032.6` pts** · Unweighted strata mean **`+1,112.2` pts** (`False`: `+1,173.5`, `True`: `+1,050.9`) |
| **Stage 4 — Causal & TS**<br>[`04_causal_and_timeseries.ipynb`](notebooks/04_causal_and_timeseries.ipynb) | Treatment `gift_count ≥ 14` (`T=1: 17`, `T=0: 16`): Naive vs. clipped Hajek **IPW** ($e(x) \in [0.05, 0.95]$) vs. **Ridge** ($\alpha=1.0$); XML snapshot audit | Naive **`+1,032.6` pts** (`+4.13` ♥) · **IPW `+1,091.5` pts** (`+4.37` ♥) · **Ridge `+914.9` pts** (`+3.66` ♥) · `1` XML snapshot → **AR/ARIMA skipped** |

<details>
<summary><b><img src="assets/sprites/wizard.png" width="18" alt=""> Expand Stage 2 Full Benchmark Tables (Regression & Classification)</b></summary>
<br>

**Regression (`friendship_points`, `RANDOM_STATE = 42`, `X`: `gift_count`, `gifts_this_week`, `avg_quality`, `is_marriageable`, `status`)**

| Model | Test MAE | Test RMSE | Test R² | 5-Fold CV RMSE |
| :--- | :---: | :---: | :---: | :---: |
| **Linear Regression** | `255.13` | `341.96` | `0.597` | **`365.25`** |
| Polynomial (`deg=2`, `gift_count` only) | `354.43` | `476.44` | `0.217` | `437.50` |
| Dummy (Mean) | `485.88` | `599.98` | `-0.241` | `818.16` |

**Classification (`close_friend`: `hearts >= 8`, stratified `75/25` split, `n_test = 9`: `3` positive, `6` negative)**

| Model | Precision | Recall | Specificity | F1 |
| :--- | :---: | :---: | :---: | :---: |
| **Logistic Regression** | `1.000` | `0.667` | `1.000` | **`0.800`** |
| **Random Forest (`200` trees)** | `1.000` | `0.667` | `1.000` | **`0.800`** |
| Decision Tree (`max_depth=3`) | `0.667` | `0.667` | `0.833` | `0.667` |
| k-NN (`k=5`) | `1.000` | `0.333` | `1.000` | `0.500` |
| Dummy (Most Frequent) | `0.000` | `0.000` | `1.000` | `0.000` |

*With only 33 villagers (9 in the 25% test split), single-split metrics carry high variance; prioritize 5-fold CV RMSE and residual diagnostics.*
</details>

<details>
<summary><b><img src="assets/sprites/prismatic.png" width="18" alt=""> Expand Stage 3 Cluster Profiles & Stratification (`K = 4`, Silhouette = `0.645`)</b></summary>
<br>

Features clustered (target-free): `gift_count`, `talked_today` (constant `False`, scaled to `0`), `is_marriageable`, `status` (scaled matrix: `33 × 6`). `avg_quality` and `gifts_this_week` were held outside the clustering matrix.

| Cluster | Count | Mean Points (Median) | Mean Hearts (Median) | Mean Gifts (Median) | Profile |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `0` | `16` | `1,280.1` (`1,177.5`) | `4.69` (`4.0`) | `8.88` (`9.0`) | Low-volume villagers |
| `1` | `11` | `1,169.1` (`1,154.0`) | `4.09` (`4.0`) | `16.91` (`16.0`) | Moderate-volume villagers |
| `2` | `1` | `3,581.0` (`3,581.0`) | `14.00` (`14.0`) | `58.00` (`58.0`) | Married outlier (**Shane**) |
| `3` | `5` | `2,413.2` (`2,297.0`) | `9.00` (`9.0`) | `29.00` (`29.0`) | High-volume inner circle |

**Marriageability Stratification (`gift_count ≥ 14` vs. `< 14`)**

| `is_marriageable` | Total `n` | High (`≥ 14`) | Low (`< 14`) | Mean Points Diff |
| :---: | :---: | :---: | :---: | :---: |
| `False` | `21` | `9` | `12` | `+1,173.5` pts |
| `True` | `12` | `8` | `4` | `+1,050.9` pts |

*DBSCAN (`eps=1.4, min_samples=3`) noise points (`-1`): **Shane** (`3,581` pts, `58` gifts, Married) and **Leah** (`2,404` pts, `31` gifts, Dating).*
</details>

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
- **Right now:** Inline narrative, quantitative benchmark tables, 12-portrait case study table, collapsible diagnostic galleries, and fully executed Jupyter notebooks (`01` → `04`).
- **Planned enhancement (GitHub Pages):** A lightweight single-page explorer allowing reviewers to filter all 33 villagers by status/marriageability/quadrant, hover over portrait scatter points, and inspect limitations alongside each chart.

---

<a id="reproducibility"></a>
## <img src="assets/sprites/joja.png" width="26" alt="Joja"> 10. Limitations, Data Quality & Reproducibility

### <img src="assets/sprites/joja.png" width="18" alt="Joja"> Honest Limitations
- **Observational Game Mechanics:** Because gifting directly grants friendship points in *Stardew Valley*, regressions and IPW/Ridge checks compare *player strategies* rather than testing hidden causal laws via an RCT.
- **Small Sample & Right-Censoring:** $n = 33$ villagers yields wide uncertainty on test splits and extreme IPW weights; non-marriageable villagers also hit a hard **2,749-point cap**.
- **Unlogged Variance (~30% unexplained in OLS):** Daily talks (+20 pts), birthday multipliers ($8\times$), item star quality (silver/gold/iridium), and quest rewards are not fully timestamped in a single save XML.
- **Single Snapshot:** True longitudinal forecasting (AR/ARIMA) requires multi-day XML backups; none are fabricated here.
- **Parameter Sensitivity:** DBSCAN `-1` noise labels shift sharply with `eps`/`min_samples`, and t-SNE reflects local neighborhoods rather than global distances.

<a id="data-quality"></a>
### <img src="assets/sprites/chest.png" width="18" alt="Chest"> Data Quality, Validation & Privacy
- **Unified Pipeline:** Both `src/parse_save.py` and `src/stardew_common.py` extract cumulative gift counts from `<giftedItems>` (separating `<GiftsThisWeek>` into `gifts_this_week`) and merge Wiki preference scores (`avg_quality`, `−2` to `+2`) from `data/processed/quality.csv` with `0` missing values across all `33` villagers.
- **Spot-Check Validation:** Representative top villagers (`Shane: 58 / +1.38`, `Pam: 33 / +0.73`, `Willy: 34 / +0.71`, `Lewis: 17 / +0.29`, `Leah: 31 / +1.35`) were cross-checked directly against raw XML records and Wiki preference tables.
- **Privacy & Scope:** Only a single-player personal game save (`stardew_save_data.xml`) and public Wiki game rules are used; no third-party personal data, private messages, or financial records are involved.

### <img src="assets/sprites/chest.png" width="18" alt="Chest"> Repository Tree
```text
dsa210-project/
├── assets/
│   ├── figures/        # High-resolution report figures (fig1..fig4)
│   └── sprites/        # Banner, UI icons & 12 villager portraits
├── data/
│   ├── raw/            # stardew_save_data.xml (personal v1.6.15 snapshot)
│   └── processed/      # npc_features.csv (33×11), raw_gift_items.csv, quality.csv
├── images/             # Stage 1–4 notebook diagnostic plots
├── notebooks/
│   ├── 01_eda_and_hypothesis_tests.ipynb
│   ├── 02_ml_regression_classification.ipynb
│   ├── 03_clustering_pca_causal.ipynb
│   ├── 04_causal_and_timeseries.ipynb
│   └── analysis.ipynb  # Legacy initial exploration
├── src/
│   ├── parse_save.py
│   ├── stardew_common.py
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

# 1. Parse raw XML save and merge avg_quality into data/processed/npc_features.csv
python3 src/parse_save.py

# 2. Run notebooks 01 → 04 in order via Kernel → Restart & Run All

# 3. Regenerate standalone report figures (fig1..fig4)
python3 src/fig1_volume_vs_points.py --save data/raw/stardew_save_data.xml --outdir assets/figures
python3 src/fig2_regression_coefficients.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig3_sensitivity_analysis.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
python3 src/fig4_quadrant_matrix.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
```

---

<a id="ai-use-statement"></a>
## <img src="assets/sprites/wizard.png" width="24" alt="Wizard"> 11. AI Use Statement

In line with Sabancı University's guidelines on generative AI:
- **Gemini** was used to assist with debugging Python/notebook code, unifying the XML parsing pipeline, and refining README formatting and wording.
- All code and notebooks were reviewed, executed locally, and verified by the author; research questions, modeling choices, statistical interpretations, and final conclusions are the author's own work.

---

<a id="references"></a>
## <img src="assets/sprites/scepter.png" width="22" alt="Scepter"> 12. References & Credits

- *Stardew Valley Wiki* — Friendship, Gifting, and Villager Preference Tiers (ConcernedApe): https://stardewvalleywiki.com/Friendship
- MacKinnon, J. G., & White, H. (1985). Some heteroskedasticity-consistent covariance matrix estimators with improved finite sample properties (`statsmodels` HC3 standard errors).
- DSA 210 lecture and recitation materials, Sabancı University, Fall 2026–27.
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