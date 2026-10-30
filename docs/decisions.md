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
