# Decisions

A record choices made and why


## 16/10/2026

# AI assistance (mainly Claude)

Active choice not to give Claude or AI direct access and not using agentic coding tools despite having experience with Claude code in Visual Studio Code at Alan Turing Institute internship

Viva checks knowledge and defence of decisions. Cannot write code not written by me
There is a lot of value in learning and writing myself
Keeping AI use to explanation of topics but will use academic papers and internet as much as possible with AI as last resort or just to speed up process

Not using Claude projects

Individual chats can be cited individually when declaring genai
uploading files is also giving ai access to work

# Setup

Why MIT license - standard for academic and portfolio code, no license would means all rights reserved by default which technically goes against reproducility
Why Public - allows for disciplined practice around uploading data and secrets
Why UV - for dependency management, pinned to python 3.13, gives reproducible installs. Experience using during internship

uv init
uv python pin 3.13

Why python template
specific rules for my project are the top of the gitignore while other common rules I may be unaware of are still covered. Pattern borrowed from internship repo which made a similar choice

Why pre commit catches problems before they are commited. Running pytest when committing checks that main functions are working as intended instead of discovering the issue later on. Also checking for formatting issues, trailing white spaces and things that could cause more diffs between commits. ALso make aware of any issues before pushing

Github actiosn ci, runs same pre-commit checks on a clean machine so the repo is verfied on a setup different from my own

Protected main and PR gated and issues

Features can then be added in branches and merge into main in a working state and making sure nothing else is broken

Create a record of each changes as pull request, branches are created from issues mostly preference helps keep organised


# Datasets


Public availability without approval process. Enough data. Features that can be used to support ethics and fairness. Features that could be potentially provided by wearable devices. Potential to add second condition later on


**UK Biobank rejected**

- Requires application and approval - no time + must demonstrate track record of legitimate research
- Will also require training which time doesnt allow for
- Requires data people cannot reach which would go against my point of project

https://www.ukbiobank.ac.uk/about-our-data/data-releases/


**Kaggle cardiovascular dataset rejected**

- Undocumented - Unknown where the data is actually from
- Kaggle datasets usually are synthetic
- Needs lab values
- No ethnicity field which limits analysis to age and sex.

https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset/data


**Kaggle Pima Indian Diabetes Dataset rejected**

- Basically same issues as Cardiovascular dataset
- Not using any Kaggle datasets from now on
- Needs oral glucose tolerance test
- Population is narrowed to one group
- Data size too small



**NHANES rejected for now**

- Data split across areas in SAS XPT format joined on a respondent sequence number.
- Easy to make methodological errors
-  Much smaller samples compared to BRFSS.
- Days of setup before the first chart, against a poster deadline
- BRFSS is similar and more straight forward reducing risk of making errors
- **However it does measure HbA1c which catches undiagnosed cases where BRFSS doesnt so this dataset could be used in future work after project is complete**

https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Component=Questionnaire&Cycle=2021-2023

**BRFSS**

- Easily accessible data open to anyone
- Fully documented and reliable source
- Self reported values which is ideal. Model learns from the same inputs users will enter
- 350k+ reponses meanss subgroup analysis will likely be viable
- Annual releases meaning can compare between different years
- Published benchmark exists (Chowdhury et a)
- Records many conditions for the same people, so another condition means sawping the target and reusing most of pipeline
  Makes it a cheap and a fair comparison instead of combining multiple datasets,



https://www.cdc.gov/brfss/data_documentation/index.htm

https://www.cdc.gov/brfss/annual_data/annual_2025.html

https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators


# Condition - Diabetes

"Estimates show that 1 in 9 adults are living with diabetes with over 4 in 10 unaware that they have the condition"

4 in 10 being unaware is the important part

The complications caused by diabetes such as kidney failure, amputation and heart diseases can be prevented by early detection and reduce spending
(projected to reach £18 billion for the NHS)

Lifestyle intervention is very effective at preventing type 2 diabetes
https://www.nejm.org/doi/pdf/10.1056/NEJM200105033441801
https://www.nejm.org/doi/pdf/10.1056/NEJMoa012512

A condition that affects family and those around me. Type 2 diabetes preventable with lifestyle choices

SDG 3.4 “By 2030, reduce by one third premature mortality from non-communicable diseases through prevention and treatment and promote mental health and well-being.”
Prevention by targeting people who do not have a diagnosis yet
SDG 10 reducing inequalities also but mainly SDG 3


https://idf.org/about-diabetes/facts-figures/
https://www.diabetes.org.uk/about-us/about-the-charity/our-strategy/statistics/by-area


## 30/10/2026

After reviewing a lot of literature relating to diabetes, diabetes and ML, validation of different models, wearable device data studies, I am initially chosing to keep
the variables below, however the list can still change.

- WTKG3 - Computed Weight in Kilograms
- HTM4 - Computed Height in Meters
- _BMI5 - Computed body mass index
- _TOTINDA - Adults who reported doing physical activity or exercise during the past 30 days other than their regular job
- _SMOKER3 - Four-level smoker status: Everyday smoker, Someday smoker, Former smoker, Non-smoker
- _RACEGR3 - Five-level race/ethnicity category
- _SEX - Calculated sex variable
- _FRUTSU1 - Total fruits consumed per day
- _VEGESU1 - Total vegetables consumed per day
- _DRNKWK3 - Computed number of drinks of alcohol beverages per week
- _RFDRHV9 - Heavy Alcohol Consumption Calculated Variable
- _AGE80 - Imputed Age value collapsed above 80
- MENTHLTH - Number of Days Mental Health Not Good
- PHYSHLTH - Number of Days Physical Health Not Good
- SLEPTIM1 - How Much Time Do You Sleep
- ECIGNOW3 - Do you now use e-cigarettes, or vaping products every day, some days, or not at all?

Access related variables

- _HLTHPL2 - Have any health insurance
- MEDCOST1 - Could Not Afford To See Doctor
- EDUCA - Education Level
- INCOME3 - Income Level

- CHECKUP1 - Length of time since last routine checkup
- PERSDOC3 - Have Personal Health Care Provider?
- _URBSTAT - Urban/Rural Status
- QSTLANG - Language identifier

100% not inputs

- DIABETE4 - (Ever told) you had diabetes
- DIABAGE4 - Age When First Told You Had Diabetes
- DIABTYPE - What type of diabetes do you have?
- INSULIN1 - Now Taking Insulin
- PREGNANT - Pregnancy Status

Survey design (not inputs)
- _LLCPWT - Final weight
- _STSTR - Sample Design Stratification Variable
- _PSU - Primary Sampling Unit
- _STATE - State FIPS Code


## 15/12/2026

- Missing, Not asked, Don't know / Not sure etc. are converted to np.nan during cleaning and will be handled during modelling.
- Unknown diabetes types are kept as positive cases because type 2 accounts for most adult diabetes cases.
