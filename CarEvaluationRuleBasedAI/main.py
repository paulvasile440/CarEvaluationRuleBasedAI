from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

from algorithms import if_then_rules, weighted_rules

# Set file and folder locations.
base = Path(__file__).resolve().parent
results = base / "results"

results.mkdir(exist_ok=True)

# Define column names.
columns = ["buying", "maint", "doors", "persons", "lug_boot", "safety", "class"]

labels = ["unacc", "acc", "good", "vgood"]

# Load the dataset.
data = pd.read_csv(base / "data" / "car.data", header=None, names=columns, dtype=str)

# Examine the dataset.
print("DATASET INFORMATION")
print("Rows:", len(data))
print("Columns:", len(data.columns))
print("Missing values:", data.isna().sum().sum())
print("Duplicate rows:", data.duplicated().sum())

print(data["class"].value_counts().reindex(labels))

assert not data.isna().any().any(), "Missing data found."
assert not data.duplicated().any(), "Duplicate rows found."

# Separate input features and actual class.
X = data.drop(columns="class")
y = data["class"]

# Apply Algorithm 1.
data["IF_THEN"] = X.apply(if_then_rules, axis=1)

# Apply Algorithm 2.
data["WEIGHTED"] = X.apply(weighted_rules, axis=1)

# Create the class distribution chart.
counts = y.value_counts().reindex(labels)
ax = counts.plot(kind="bar", color="steelblue", rot=0)
ax.set(title="Class Distribution", xlabel="Class", ylabel="Number of records")
plt.tight_layout()
plt.savefig(results / "class_distribution.png", dpi=200)
plt.close()


# Evaluate both algorithms.
summary = []

for name in ["IF_THEN", "WEIGHTED"]:
    prediction = data[name]
    summary.append({
        "Algorithm": name,
        "Accuracy": accuracy_score(y, prediction),
        "Macro Precision": precision_score(y, prediction, labels=labels, average="macro", zero_division=0),
        "Macro Recall": recall_score(y, prediction, labels=labels, average="macro", zero_division=0),
        "Macro F1": f1_score(y, prediction, labels=labels, average="macro", zero_division=0)
    })

    print("\n", name)

    report = classification_report(y, prediction, labels=labels, zero_division=0)

    print(report)

    # Save the classification report.
    (results / (name + "_report.txt")).write_text(report, encoding="utf-8")

    # Create a confusion matrix.
    ConfusionMatrixDisplay.from_predictions(y, prediction, labels=labels, cmap="Blues", colorbar=False)

    plt.title(name + " Confusion Matrix")
    plt.tight_layout()
    plt.savefig( results / (name + "_matrix.png"), dpi=200)
    plt.close()


# Display the performance comparison.
summary = pd.DataFrame(summary)

print("\nPERFORMANCE COMPARISON")
print(summary.to_string(index=False))

print("\nMajority class baseline accuracy:", (y == "unacc").mean())


# Save predictions and metrics.
data.to_csv(results / "predictions.csv", index=False)
summary.to_csv(results / "metrics.csv", index=False)


# Create a performance comparison chart.
ax = summary.set_index("Algorithm").plot(kind="bar", ylim=(0, 1), rot=0)
ax.set(title="Algorithm Performance Comparison", ylabel="Score")
plt.tight_layout()
plt.savefig(results / "performance_comparison.png", dpi=200)
plt.close()

print("\nResults saved in the results folder.")
