import pandas as pd

# Load the files with proper handling for quoted fields and extra spaces
gold = pd.read_csv('gold/labels.csv', quotechar='"', skipinitialspace=True)
pred = pd.read_csv('out/normalized.csv', quotechar='"', skipinitialspace=True)

# Merge on source_url to align rows
merged = pd.merge(gold, pred, on='source_url', suffixes=('_gold', '_pred'))

# Fields to compare
fields = ['name', 'one_line_summary', 'pricing_model/plan', 'features_top5', 'contact_email']

true_positive = 0
false_positive = 0
false_negative = 0

# Compare each field for each matching row
for index, row in merged.iterrows():
    for field in fields:
        gold_value = str(row[f"{field}_gold"]).strip().lower()
        pred_value = str(row[f"{field}_pred"]).strip().lower()

        if gold_value and pred_value:
            if gold_value == pred_value:
                true_positive += 1
            else:
                false_positive += 1
                false_negative += 1
        elif gold_value and not pred_value:
            false_negative += 1
        elif pred_value and not gold_value:
            false_positive += 1

# Calculate precision, recall, and F1 score
precision = true_positive / (true_positive + false_positive) if (true_positive + false_positive) > 0 else 0
recall = true_positive / (true_positive + false_negative) if (true_positive + false_negative) > 0 else 0
f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

# Print results
print(f"True Positives: {true_positive}")
print(f"False Positives: {false_positive}")
print(f"False Negatives: {false_negative}")
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print(f"F1 Score: {f1:.2f}")
