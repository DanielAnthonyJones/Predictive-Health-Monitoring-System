
| | |
|---|---|
| **Title:** | Identifying top ten predictors of type 2 diabetes through machine learning analysis of UK Biobank data|
| **Authors:** | Lugner, M., Rawshani, A., Helleryd, E. and Eliasson, B.|
| **Year:** | 2024 |
| **Peer reviewed:** | unknown |

**Link to paper:**  https://www.nature.com/articles/s41598-024-52023-5

*Last accessed: 19/10/2026*

---

### **Summary:** To identify predictors and most important factors

---

### Methods:

- OHE and low variance filter
- Downsampling
- 80/20 split
- 5-fold CV optimising ROC-AUC
- Global SHAP and a reduced top-10 model


### What data was used and how much?

- UK Biobank - 502,625 people aged 40–69
- Intially 419 remaining variables after removing 111 with more than 70% missingness
- Target is E11 code which represents Type 2 diabetes mellitus

### Which models and which was best?

- XGBoost

### Which metrics?

- Reports others but optimized for ROC-AUC
- the full model "better" AUC, 0.903 vs 0.881


### Was performance acorss demographic groups checked?

- No subgroup analysis seen
- Sex used for predictor ranking only
- Ethnicity - “a higher proportion of individuals in the diabetes group had a non-white ethnic background”

### How reproducible?

- Data via application
- Code not found so far
- Variance threshold not reported

### Limitations?

- Variance threshold not reported
- People who died before 10 years were excluded
- No calibration
- No external validation

---

## Potential useful highlights:

- “the intent of this model isn’t to predict” p7
-

## Quotes worth keeping

- “nearly half of all adults affected by type 2 diabetes are neither diagnosed nor aware of their condition” (p. 1). Cite the primary source, Saeedi et al. (2019)
- “By utilizing these 10 readily available and cost-effective variables”

## Potential use in my work

- **Poster:**

- UK Biobank model reaches AUC 0.90, but 5 of its top 10 predictors need a blood test

- **Report:**

- Authors states “readily available and cost-effective variables”  Yes in England a one-off HbA1c is accessible GP or NHS Health Check, but getting one on demand, at home isn't

- Bootstrap CIs on every metric?

- Also fully report hyperparameters

- States that about half of cases are undiagnosed then trains on diagnosis codes

- My project will allow for per user explanations


---
