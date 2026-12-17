<p align="center">
  <img src="assets/sprites/banner.jpeg" alt="Stardew Valley Friendship Mechanics Banner" width="100%">
</p>

# <img src="assets/sprites/chicken.png" width="36"> Stardew Valley Friendship Mechanics: Gift Quality vs. Volume

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Analysis](https://img.shields.io/badge/Analysis-OLS%20%26%20HC3%20Regression-green)
![Course](https://img.shields.io/badge/Course-DSA%20210%20Term%20Project-orange)

An empirical analysis of **82.4 hours (209 in-game days)** of personal gameplay data (`stardew_save_data.xml`) testing whether NPC friendship scores are driven primarily by **gift quality** (weighted preference score from -2 to +2) or **consistent gift volume** (total gifts given).

---

## <img src="assets/sprites/prismatic.png" width="26"> Domain Context (For Non-Players)
* **The Mechanic:** In *Stardew Valley*, players build relationships with **33 villagers**, each having unique preferences (Loved = +2, Liked = +1, Neutral = 0, Disliked = -1, Hate = -2) across gifted items.
* **The Research Question:** Under a weekly gift limit (max 2 gifts per villager/week), does giving frequent average gifts yield higher friendship than giving fewer high-value *Loved* gifts?
* **Key Empirical Finding:** In a multiple regression ($n = 33, R^2 = 0.70$) with HC3 robust standard errors, **gift volume strongly predicts friendship ($\beta = 0.72, p < 0.001$)**, whereas **gift quality shows no statistically significant independent effect ($\beta = 0.21, p = 0.148$)**.

---

## <img src="assets/sprites/chest.png" width="26"> Repository Structure

* [`assets/figures/`](assets/figures/) — High-resolution statistical figures (`fig1..fig4`)
* [`assets/sprites/`](assets/sprites/) — Villager portraits and icons for the case study
* [`data/raw/`](data/raw/) — Unmodified personal XML save file (`stardew_save_data.xml`)
* [`data/processed/`](data/processed/) — Parsed CSV tables (`raw_gift_items.csv`, `quality.csv`)
* [`notebooks/`](notebooks/) — Exploratory data parsing notebook (`analysis.ipynb`)
* [`src/`](src/) — Modular Python scripts for data processing & plotting
* `README.md` — Project overview and visual report

---

## <img src="assets/sprites/bouquet.png" width="26"> Villager Case Studies (12 Representative Characters)

To illustrate the four strategy quadrants (3 villagers per quadrant), the table below highlights contrasting gifting approaches directly from the save file:

| Portrait | Villager | Strategy Quadrant | Gifts Given | Quality Score | Friendship Points |
| :---: | :--- | :--- | :---: | :---: | :---: |
| <img src="assets/sprites/shane.png" width="44"> | **Shane** | Many Gifts + High Quality *(Married)* | 58 | +1.38 | **3,581** *(Uncapped)* |
| <img src="assets/sprites/pam.png" width="44"> | **Pam** | Many Gifts + High Quality | 33 | +0.73 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/willy.png" width="44"> | **Willy** | Many Gifts + High Quality | 34 | +0.71 | **2,749** *(Max Cap)* |
| <img src="assets/sprites/lewis.png" width="44"> | **Lewis** | Many Gifts + Low Quality | 17 | +0.29 | **2,417** |
| <img src="assets/sprites/clint.png" width="44"> | **Clint** | Many Gifts + Low Quality | 29 | +0.24 | **2,297** |
| <img src="assets/sprites/marnie.png" width="44"> | **Marnie** | Many Gifts + Negative Quality *(Quantity Wins)* | 22 | -0.18 | **2,079** |
| <img src="assets/sprites/wizard.png" width="44"> | **Wizard** | Few Gifts + High Quality *(Quality Trap)* | 3 | +1.00 | **1,572** |
| <img src="assets/sprites/haley.png" width="44"> | **Haley** | Few Gifts + High Quality | 12 | +0.83 | **1,510** |
| <img src="assets/sprites/harvey.png" width="44"> | **Harvey** | Few Gifts + High Quality | 14 | +0.93 | **1,187** |
| <img src="assets/sprites/pierre.png" width="44"> | **Pierre** | Few Gifts + Low Quality *(Baseline)* | 9 | +0.33 | **1,166** |
| <img src="assets/sprites/george.png" width="44"> | **George** | Few Gifts + Negative Quality *(Baseline)* | 5 | -0.40 | **901** |
| <img src="assets/sprites/maru.png" width="44"> | **Maru** | Few Gifts + Negative Quality *(Baseline)* | 10 | -0.40 | **335** |

> Showing 12 representative villagers across the four gift-strategy quadrants (3 per quadrant). Full dataset ($n = 33$) is available in [`data/processed/quality.csv`](data/processed/quality.csv).

---

## <img src="assets/sprites/stardrop.png" width="26"> Statistical Findings & Visuals

### 1. Friendship Points Rise with Gift Volume
![Gift Volume vs Friendship Points](assets/figures/fig1_volume_vs_points.png)
* **Strong Positive Correlation:** Total gift count shows a strong linear correlation with friendship scores ($r = 0.82$).
* **In-Game Ceiling & Romance Mechanics:** Non-marriageable villagers hit a hard cap at **2,749 points** (e.g., Pam and Willy), while romance mechanics allow married spouses (Shane, 58 gifts, 3,581 points) to exceed the standard limit.

### 2. Multiple Regression Coefficients (HC3 Robust SE)
![Multiple Regression Coefficients](assets/figures/fig2_regression_coefficients.png)
* **Volume Dominates Quality:** When both standardized predictors are evaluated together ($R^2 = 0.70$), gift volume ($\beta = 0.72, p < 0.001$) drives the model, while gift quality ($\beta = 0.21, p = 0.148$) has a confidence interval crossing zero.

### 3. Sensitivity Analysis (Outlier & Romance Check)
![Sensitivity Analysis](assets/figures/fig3_sensitivity_analysis.png)
* **Robustness Confirmed:** Removing exceptional romance characters (**Shane** and **Leah**, leaving $n = 31$) does not alter the conclusion—gift volume remains statistically significant while gift quality remains non-significant.

### 4. Four-Quadrant Summary (Median Split)
![Four-Quadrant Summary](assets/figures/fig4_quadrant_matrix.png)
* **Quantity Beats Quality in Practice:** Villagers receiving **many gifts with low quality** (e.g., Lewis, Clint, Marnie, Robin; median **2,017 points**) substantially outperform villagers receiving **few gifts with high quality** (e.g., Wizard, Vincent, Haley; median **1,405 points**).

---

## <img src="assets/sprites/joja.png" width="26"> Limitations & Methodological Notes
* **Observational Design & Game Mechanics:** Because gifting directly awards friendship points in-game, these findings represent an empirical strategy comparison under real gameplay constraints rather than a causal discovery of hidden rules.
* **Unobserved Interactions:** Daily conversations (+20 pts), birthday gift multipliers ($8\times$), item star quality (silver/gold/iridium), and quest rewards are not logged with timestamps in the save XML, accounting for the remaining ~30% unexplained variance.
* **Sample Scope & Ceiling Effect:** Analysis covers $n = 33$ villagers from a single 209-day playthrough, and right-censoring occurs at the 2,749-point game cap.

---

## <img src="assets/sprites/scepter.png" width="26"> Reproducibility

Run the commands below in your terminal to reproduce all statistical figures from the processed save data:

    pip install pandas numpy matplotlib seaborn scipy statsmodels
    python src/fig1_volume_vs_points.py --save data/raw/stardew_save_data.xml --outdir assets/figures
    python src/fig2_regression_coefficients.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
    python src/fig3_sensitivity_analysis.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures
    python src/fig4_quadrant_matrix.py --save data/raw/stardew_save_data.xml --quality-csv data/processed/quality.csv --outdir assets/figures

---

*Character portraits and sprites courtesy of [Stardew Valley Wiki](https://stardewvalleywiki.com/Stardew_Valley_Wiki) (ConcernedApe).*