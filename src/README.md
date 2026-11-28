# DNA Splice-Site Classification

## Project Overview
This project uses machine learning to classify DNA sequences into three biological categories.

- **EI:** Exon-to-intron boundary
- **IE:** Intron-to-exon boundary
- **N:** Neither type of splice junction

## Dataset
- Source: UCI Machine Learning Repository
- Dataset ID: 69
- Number of DNA sequences: 3,190
- DNA positions per sequence: 60
- Classification categories: 3

## Methodology
1. Download the biological dataset.
2. Convert nucleotide letters into numerical features using One-Hot Encoding.
3. Split the dataset into 80% training and 20% testing.
4. Train a Logistic Regression classifier.
5. Evaluate the model using accuracy, precision, recall, F1-score and a confusion matrix.

## Results
**Test Accuracy: 94.51%**

## Technologies
- Python
- pandas
- scikit-learn
- ucimlrepo

## How to Run

Install dependencies:

`pip install ucimlrepo pandas scikit-learn`

Run the project scripts:

`py src/load_data.py`

`py src/prepare_data.py`

`py src/train_model.py`

## Author
Hafiz Shahryar