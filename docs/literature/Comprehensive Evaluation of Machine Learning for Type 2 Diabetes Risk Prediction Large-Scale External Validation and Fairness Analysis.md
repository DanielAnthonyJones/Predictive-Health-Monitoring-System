
| | |
|---|---|
| **Title:** | Comprehensive Evaluation of Machine Learning for Type 2 Diabetes Risk Prediction Large-Scale External Validation and Fairness Analysis|
| **Authors:** | Pall, R.S., Yadav, S., Bhalerao, S., Sahu, S., Ahluwalia, R. and Awadhiya, B|
| **Year:** | 2026 |
| **Peer reviewed:** | yes |

**Link to paper:**  https://arxiv.org/abs/2607.16253

*Last accessed: 24/10/2026*

---

### **Summary:** Trained XGBoost model on NHANES using 8 non lab predictors validated on BRFSS

---

### Methods:

- 5 fold CV

### What data was used and how much?

- NHANES 2015-2020 15,685 complete-case adults
- BRFSS 2020–2022 1,285,783


### Which models and which was best?

- XGBOost, random forest, LR

### Which metrics?

- AUC, sensitivity, specificity, F1
- Brier score

### Was performance acorss demographic groups checked?

- Yes for sex , age (band), BMI (band), but not ethnicity due to claimed missingness
- Calibration not calcuated within subgroups

### How reproducible?

- Public data no code found


### Limitations?

- No mention of how BRFSS’s diabetes variable was coded
- Race missingness??
- No fairness aware methods


---

## Potential useful highlights:



## Quotes worth keeping

- “screening tools that aid triage and are not final verdicts”
- “leading to wrong clinical decisions, undue anxiety for the patient”
- “sustained quarterly evaluations and annual recalibration”


## Potential use in my work

- **Poster:**

- Could use LR as baseline

- **Report:**

- Supports keeping LR as interpretable baseline
- How to use LLM to communicate results


---
