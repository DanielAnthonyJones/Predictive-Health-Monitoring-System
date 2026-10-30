
| | |
|---|---|
| **Title:** | Using machine learning to identify individuals at elevated risk of diabetes from low-cost complete blood count data for opportunistic screening|
| **Authors:** | Guo, X., Zhang, N., Li, B., Yu, X., Guo, J. and Dan, G.|
| **Year:** | 2026 |
| **Peer reviewed:** | yes |

**Link to paper:**  https://www.nature.com/articles/s41598-026-59213-3

*Last accessed: 19/10/2026*

---

### **Summary:** predicting HbA1c defined dysglycaemia from CBC, age, sex and BMI
---

### Methods:

- Stratified 5 fold cv


### What data was used and how much?

- 70,725 and 26,650 people and 29 predictors
-


### Which models and which was best?

- LightGBM selected although gap over LR “did not reach conventional statistical significance”

### Which metrics?

- AUROC, AUPRC, recall, specificty, Brier, F1
- Over predicted risk


### Was performance acorss demographic groups checked?

- sex, age and BMI, not ethnicity
-

### How reproducible?

- No
- Hyperparameters and the classification threshold also not reported

### Limitations?

- Exclusions


---

## Potential useful highlights:




## Quotes worth keeping




## Potential use in my work

- **Poster:**



- **Report:**

- supports not using accuracy since deep mlp had highest accuracy but a low recall
- can mirror table 4s reporting for subgroups
- preprocessing happens within each training fold, could cite for my pipeline design


---
