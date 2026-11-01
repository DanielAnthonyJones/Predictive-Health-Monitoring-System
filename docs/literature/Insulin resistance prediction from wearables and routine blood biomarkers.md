

| | |
|---|---|
| **Title:** | Insulin resistance prediction from wearables and routine blood biomarkers |
| **Authors:** | Metwally, A.A. et al. |
| **Year:** | 2026 |
| **Peer reviewed:** | yes |

**Link to paper:** https://www.nature.com/articles/s41586-026-10179-2

*Last accessed: 19/10/2026*

---

### **Summary:** Google Research study predicting IR from wearable devices

---

### Methods:

- LLM agent

### What data was used and how much?

- 1,165 individuals (with complete data)

### Which models and which was best?

- XGBoost, masked autoencoder, foundation model embedding (best performer)

### Which metrics?

- Reports specificity, sensitivity, precision, AUROC and AUPRC
- Calibration not stated

### Was performance acorss demographic groups checked?

- No, only bmi and physical activity

### How reproducible?

- Data only for approved researchers
- Code is public
- No model weights
- https://github.com/Google-Health/consumer-health-research/tree/main/insulin_resistance_prediction

### Limitations?

- “might have overrepresented those with cardiometabolic disease or health awareness”
- “skewed towards Caucasian individuals”
- all devices are basically google owned devices

---

## Potential useful highlights:

-

## Quotes worth keeping

-

## Potential use in my work

- **Poster:**

- feature comparsion table

- **Report:**

- “differences in study populations (ethnicity, age and gender)”
- Could use to explain why a single threshold may not transfer across groups
- Before telling a user their risk moved, check whether the move is bigger than what noise alone would produce
---
