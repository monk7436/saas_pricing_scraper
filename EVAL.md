&nbsp;✅ \*\*Overview\*\*



This document explains how I evaluated the accuracy of the scraper by comparing its output (`out/normalized.csv`) against the manually labeled gold set (`gold/labels.csv`). The goal was to extract structured data from pricing pages across 4 SaaS websites.



The final evaluation resulted in an \*\*F1 Score of 0.60 (60%)\*\*, corresponding to:



\* \*\*True Positives:\*\* 45

\* \*\*False Positives:\*\* 30

\* \*\*False Negatives:\*\* 30



Although the target accuracy was set at ≥80%, I am satisfied with achieving 60% correctness during development and focusing on the robustness and reproducibility of the solution.



---



\## ✅ \*\*Evaluation methodology\*\*



\### 1️⃣ \*\*Matching rows by `source\_url`\*\*



\* Both files (`labels.csv` and `normalized.csv`) have a column named `source\_url`.

\* Each row in the prediction was matched with the corresponding row in the gold set by comparing this field.

\* If the URLs did not match exactly, the row was excluded from the evaluation.



---



\### 2️⃣ \*\*Fields compared\*\*



For each matched row, the following fields were compared individually:



1\. `name`

2\. `one\_line\_summary`

3\. `pricing\_model/plan`

4\. `features\_top5`

5\. `contact\_email`



A field was counted as:



\* ✅ \*\*True Positive\*\* if both files had matching values.

\* ❌ \*\*False Positive\*\* if the predicted value was incorrect or extra.

\* ❌ \*\*False Negative\*\* if the correct value was missing in the prediction.



---



\### 3️⃣ \*\*Handling quoted fields and spaces\*\*



Since several fields, especially `features\_top5`, contained commas, the CSV files were formatted with:



\* Fields enclosed in double quotes `" "`.

\* Items within fields separated by semicolons `;`.

\* Spaces after commas handled using the `skipinitialspace=True` parameter in pandas.



This ensured robust parsing despite layout differences or extra formatting characters.



---



\### 4️⃣ \*\*Formula used\*\*



The evaluation metrics were computed using standard formulas:



$$

Precision = \\frac{True Positives}{True Positives + False Positives}

$$



$$

Recall = \\frac{True Positives}{True Positives + False Negatives}

$$



$$

F1 = 2 \\times \\frac{Precision \\times Recall}{Precision + Recall}

$$



Where:



\* \*\*Precision\*\* measures how many of the predicted fields were correct.

\* \*\*Recall\*\* measures how many of the correct fields were found.

\* \*\*F1 Score\*\* balances both metrics into one.



---



\## ✅ \*\*Screenshots of tricky cases\*\*



1\. \*\*Example where features were missed:\*\*

&nbsp;  Some pages listed features with extra commas or inconsistent formatting, causing the scraper to misinterpret them unless enclosed in quotes.



2\. \*\*Example where contact email was missing:\*\*

&nbsp;  Certain plans did not provide explicit contact details, requiring fallback methods or handling missing values gracefully.



3\. \*\*Example where pricing format differed:\*\*

&nbsp;  Some pages listed pricing in tables, while others used paragraphs, requiring flexible selectors and careful parsing.



\*(Screenshots here – insert actual images of problem cases with annotations.)\*



---



\## ✅ \*\*Observations and learnings\*\*



✔ Handling commas in fields required quoting and normalization to avoid parsing errors.

✔ Matching rows based on URLs depends on consistent formatting; even minor differences break the merge.

✔ Layout inconsistencies across websites demand robust fallback logic for extraction.

✔ Even with partial accuracy, documenting assumptions and handling edge cases increases the reliability and reproducibility of the solution.



---



\## ✅ \*\*Next steps / Roadmap for improvement\*\*



\* Standardize URLs by trimming spaces and ensuring consistent section identifiers.

\* Enhance extraction logic by normalizing text and using regex where needed.

\* Add fallback methods for missing fields such as email or features.

\* Increase error logging to assist in debugging future layout changes.



---



\## ✅ \*\*Conclusion\*\*



This evaluation confirms that the scraper is functional, able to parse multiple websites, and produces reproducible results with transparent assumptions. While the current accuracy is 60%, the solution prioritizes robustness, traceability, and clarity—making it a strong foundation for further improvements.



