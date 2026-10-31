
| | |
|---|---|
| **Title:** | A data-driven machine learning model for effective diabetes diagnosis |
| **Authors:** | Shobha T, Pradeep S, Patil S, Subramanya J, Sarthaka Mitra GB |
| **Year:** | 2026 |
| **Peer reviewed:** | yes |

**Link to paper:** https://rdcu.be/vYZ4GCo2obva

*Last accessed: 19/10/2026*

---

### **Summary:** Two stage pipeline Binary classification used for detecting diabetes and multiclass classification for subtype classification

---

### Methods:

- 60/40 split
- SMOTE on training data
- Cross validation scored on accuracy only
- GridSearch CV tuning
- LIME for explanations

### What data was used and how much?

- Pima for detection (size not mentioned)
- Batra subset for subtyping 21,539 rows and 8 features. Classes almost equal

### Which models and which was best?

- Compared DT LR KKN NB XGboost etc
- claims XGBoost perfoormed best (highest accuracy of 97% on test data) --> but accuracy is not good to use no?

### Which metrics?

- Reports accuracy, precision, recall, F1, sensitivity, specificity and ROC-AUC
- Calibration is a per-class Brier score
- Further calibration is put as future work "improving model robustness via advanced calibration"

### Was performance acorss demographic groups checked?

- No subgroup analysis seen

### How reproducible?

- Open data
- Confusion matrices make it seem that different splits were used which contradicts random seed statement
- https://github.com/padees/diabetes-detection/tree/main

### Limitations?

- 2 different datasets
- “a modular proof-of-concept rather than a fully deployable clinical system”
- “the model primarily learned glucose-driven decision patterns”
- Headline 0.97 contradicts Table 7 (95.67%)
- No results for the binary detection stage
- No external validation and no subgroup analysis
- According to Kaggle (https://www.kaggle.com/datasets/kumargh/pimaindiansdiabetescsv) describes the medical records for Pima Indians

---

## Potential useful highlights:

- **“Type 2 misclassified as 3c”:**  (p. 7: “Type 2 diabetes(2) is often misclassified as type 3c, with 411 training and 295 testing errors.”)
- Lab based accuracy is inflated by glucose
- SMOTE conflicts with calibration because they over sample and then report brier. Can be used to justify class weights over SMOTE
- “Age was the most significant feature for Type 1 Diabetes” slight support for using age to remove type 1 diabetes based on age will need to consult further literature

## Quotes worth keeping

- "a modular proof-of-concept rather than a fully deployable clinical system"
- “owing to the prevalence of data from socio-ethnic groups with higher healthcare facilities” only mentions access bias and doesnt test it

## Potential use in my work

- **Report:** Ch. 2 critique, Ch. 4 (SMOTE vs calibration), Ch. 7
- LIME rejected for instability use SHAP

---
