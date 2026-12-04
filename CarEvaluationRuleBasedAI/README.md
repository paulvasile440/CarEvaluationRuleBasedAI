# Car Evaluation Rule-Based AI

This project compares two rule-based AI algorithms for car acceptability classification.

## Algorithms

1. IF-THEN Rule-Based Algorithm
2. Weighted Scoring Rule-Based Algorithm

## Dataset

Car Evaluation Dataset

Source: UCI Machine Learning Repository
Creator: Marko Bohanec
DOI: https://doi.org/10.24432/C5JP48
Licence: CC BY 4.0

The dataset contains 1728 records and six input attributes.

## Installation

Install the required Python libraries:

```bash
pip install pandas matplotlib scikit-learn
```

## Run the Project

```bash
python main.py
```

## Results

The program creates classification reports, confusion matrices, performance metrics and prediction results in the `results` folder.

## Evaluation Metrics

- Accuracy
- Macro Precision
- Macro Recall
- Macro F1-score
- Confusion Matrix

# Conclusion

The IF-THEN algorithm achieved an accuracy of 89.24%, while the weighted scoring algorithm achieved an accuracy of 84.78%. The IF-THEN algorithm performed better overall in this experiment.