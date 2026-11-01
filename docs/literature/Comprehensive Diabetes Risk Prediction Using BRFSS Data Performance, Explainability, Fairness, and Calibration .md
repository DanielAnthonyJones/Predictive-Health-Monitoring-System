
| | |
|---|---|
| **Title:** | Comprehensive Diabetes Risk Prediction Using BRFSS Data: Performance, Explainability, Fairness, and Calibration |
| **Authors:** | Nugraha, V.P. and Febrian, A.|
| **Year:** | 2026 |
| **Peer reviewed:** | yes |

**Link to paper:**  https://jurnal.polibatam.ac.id/index.php/JAIC

*Last accessed: 24/10/2026*

---

### **Summary:** model comparison on BRFSS 2015

---

### Methods:

- 80/20 stratified split with nested CV

### What data was used and how much?

- BRFSS 2015, 70,692 rows, 21 features plus target
-


### Which models and which was best?

- CatBoost
- compared LR, RF XGBoost, CatBoost

### Which metrics?

- Accuracy, Balanced Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, Brier

### Was performance acorss demographic groups checked?

- Yes for sex , age, no ethnicity

### How reproducible?

- Public source but not explicit
- No code found so far


### Limitations?

- cites Van Calster et al. 2025 but doesnt use its practices
- “no external validation was performed”
- “no bias mitigation techniques were applied”
- High FP for older groups
- Suggests lower brier score is better calibration but the score is a mix of discrimination and calibration
- GenHlth has highest SHAP but is subjective so it could change result based on how someone feels that day

---

## Potential useful highlights:



## Quotes worth keeping




## Potential use in my work

- **Poster:**

- Could use LR as baseline

- **Report:**

-  cite Van Calster et al. 2025 and its practices
-  critique calibration and subgroup choices as closest performance, explainable, and fair BRFSS paper


---
