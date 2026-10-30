
# Existing Online Tools



---

## 1. Diabetes UK: Know Your Risk

largest public tool in the UK.
Based on the Leicester Risk Assessment score.

### First Glance
- Free online tool from Diabetes UK, developed with the University of
  Leicester.
- Over 3.5 million completions.
- Inputs are age, sex, ethnicity, family history, waist circumference, BMI,
  treated high blood pressure. All self-reported or self-measured. No
  activity or sleep inputs.
- Outputs low, medium, high or very high risk. Points not probability.
- Has next steps, further information or a letter to take to a GP
- One off assessment takes around 5 minutes.
- Email breakdown of what contributed to score

### Validation
- External validation: English Longitudinal Study of Ageing (Diabetic
  Medicine, 2017)

### Where it excels
- External validation and massive real world prescense
-  NHS and GP referral pathway.

### Where my project can try improve
- No probability or calibration and categories only.
- Low specificity means most people scoring high will not
  develop diabetes.
- No published subgroup performance found.
- No lifestyle or wearable inputs.



### Sources
- https://riskscore.diabetes.org.uk/

Maybe also relevent

- https://figshare.le.ac.uk/articles/journal_contribution/External_National_Validation_of_the_Leicester_Self-Assessment_Score_for_Type_2_Diabetes_Using_Data_from_the_English_Longitudinal_Study_of_Ageing/10211021
- Gray LJ et al. Diabet Med 2010;27:887-95. doi:10.1111/j.1464-5491.2010.03037.x

---

## 2. QDiabetes-2018

clinically validated benchmark.

### Provisional findings
- Estimates 10 year risk of developing type 2 diabetes.
- Inputs age, sex, detailed ethnicity, postcode (deprivation), smoking,
  family history, cardiovascular disease, hypertension, learning
  disabilities, severe mental illness, steroids, statins, atypical
  antipsychotics, PCOS and gestational diabetes (women), optional fasting
  glucose and HbA1c, height and weight. No activity or sleep inputs.
- Outputs 10-year percentage risk.
- No explanations seen.
- Derived from millions of UK GP records.
- Free online, but many questions are clinical and hard for average user.
- Site licence forbids using the calculator to develop or test software.
  so cannot use it to benchmark my projects model.

### Where it excels
- Very large dataset using real health records.
- Predicts future diabetes over a defined time
- Already reports calibration and subgroup performance.

### Where the project addresses gaps
- Plain language explanation of individual predictions.
- Inputs average person can answer.
- Behaviour and modifiable features



### Sources
- https://qdiabetes.org/
- Hippisley-Cox J, Coupland C. BMJ 2017;359:j5019. doi:10.1136/bmj.j5019
- Hippisley-Cox J et al. BMJ 2009;338:b880 (original QDScore)

---

## 3. Unvalidated consumer calculators

 Websites online offer diabetes risk calculators without attribution or validation.

- preventdiabetes.co.uk uses inputs and score bands that match the
  Leicester score but does not credit it, and directs high scorers to a
  paid service.
- mymedicineadvisor.com content is AI-assisted and has no clinical review.



### Sources
- https://www.preventdiabetes.co.uk/diabetes-risk-calculator/
- https://mymedicineadvisor.com/tools/diabetes-risk-assessment-tool/

---


Further tools

https://diabetes.org/diabetes-risk-test
https://oviva.com/uk/en/programmes/nhs-diabetes-prevention/ - sent to know your risk
https://www.secondnature.io/nhs-and-partnerships   - asks for alot of information
https://www.mdcalc.com/calc/4000/findrisc-finnish-diabetes-risk-score - scoring system and few word recommendation
