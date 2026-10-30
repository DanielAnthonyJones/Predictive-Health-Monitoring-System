# Wearable Devices

Consumer and over-the-counter devices and not prescription medical devices because the project targets a consumer setting.

Things I should look out for and note:
1. Purpose and audience
2. Inputs (self-reported, clinically measured, device-collected)
3. Output (binary, category, probability)
4. Explanation of contributing factors
5. Confidence / calibration
6. Transparency and validation (published model or paper)
7. Fairness
8. Accessibility (cost, platform)

---

## 1. Apple Watch Ultra 3


### First Glance
- Does not estimate diabetes risk.
- Measures physical activity (steps, exercise minutes, VO2 max), sleep
  duration, and overnight heart rate, HRV, respiratory rate, blood oxygen
  and wrist temperature.
- Does not measure BMI. Height and weight are entered manually
- Sleep duration sleep stages were less accurate (Robbins et al.) https://pmc.ncbi.nlm.nih.gov/articles/PMC11511193/
- Diabetes-related signals (heart rate, HRV, PPG) however may not be usable depending on chosen dataset


### Relevance to project
- Inputs can be entered manually, so the tool works with or without a wearable. Deliberate design choice for the purpose of accessibility.
- On the other hand Economic inequality and many biases that come with it



### Sources
- https://support.apple.com/125095
- https://pmc.ncbi.nlm.nih.gov/articles/pmc11511193

---

## 2. Google Health Insulin Resistance Trends


### First Glance
- Estimates if insulin resistance (precursor to type 2
  diabetes) is going up. **Not a diabetes prediction**.
- Not intended for under 18s, people with prediabetes or diabetes, or
  during pregnancy and up to 6 months postpartum.
- Measures heart rate and HRV, sleep, activity, skin temperature
  (device-collected), weight and age (self-reported). Weight must be
  updated. My work can take similar approach.
- Outputs High / Low / Not enough data. No probability, no score.
- Provides generic lifestyle advice in free version. AI coach
  in paid version answers but based on model itself.
- Calibration: none communicated to the user.
- Monthly reports require 7 sleep sessions and 7 valid
  days (8+ hours wear) in a rolling month.
- Free on Pixel Watch 3 and later. Fitbit not currently
  supported.

### Relevent research to review
- Metwally et al., Nature, 2026 (doi: 10.1038/s41586-026-10179-2).
- WEAR-ME study
- Ethnicity analysis: the model did not generalise well to Indian,
  African-American or Native American participants.


### Extra
- Objective lab-based label rather than self-reported diagnosis.
- Trained on device data, so training and deployment data match.

### Where my project can improve
- Calibrated probability instead of High/Low.
- plain-language explanation instead of generic
  advice or AI coach.
- Hopefully larger subgroup sample sizes for fairness.




### Sources
- https://support.google.com/googlehealth/answer/18512267?hl=en
- https://gadgetsandwearables.com/2026/08/13/google-insulin-resistance-pixel-watch/
- https://blog.google/products-and-platforms/products/google-health/health-guardian-features-live/
- https://arxiv.org/abs/2505.03784

---

## 3. Abbott Lingo (continuous glucose monitor)

diabetes-specific consumer device.

### Provisional findings
- Over-the-counter CGM, FDA cleared 2024
- For adults 18+ not on insulin. Explicitly not intended for diagnosis of
  diseases, including diabetes.
- 14-day sensor.
- Measures glucose directly but does not produce a risk estimation.


### Sources
- https://www.abbott.com/en-us/corpnewsroom/strategy-and-strength/abbott-enters-us-consumer-biowearables-market-with-lingo-and-libre-rio

---

## 4. Dexcom Stelo (continuous glucose monitor)

closest over-the-counter equivalent to a medical-grade sensor.

### Provisional findings
- FDA cleared over the counter CGM (March 2024).
- software tailored to non-insulin users.
- For adults 18+ not on insulin, including people with type 2 diabetes.


### Sources
- https://medicaleconomics.com/view/otc-continuous-glucose-monitor-gets-nod-from-fda
- https://www.medtechdive.com/news/dexcom-stelo-over-the-counter-cgm/709416/

---

## CGMs compared with project

- CGMs measure the actual biomarker, so they give better information than
  the project model for anyone who has one.
- However, they require a sensor inserted under the skin, replaced every
  14-15 days, ongoing cost.
- Neither device gives a risk estimate, a probability, a subgroup audit,
  or explanation of why risk is what it is.
- Project is a free, no-sensors and could
  help someone decide whether further testing is worth it, not to be presented as better than CGM.

---
