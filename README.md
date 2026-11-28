# DNA Splice-Site Classification

## Project Overview
A machine learning project that classifies DNA sequences into three biological categories.

- EI: Exon-to-intron boundary
- IE: Intron-to-exon boundary
- N: Neither type of splice junction

## Dataset
- Source: UCI Machine Learning Repository
- Dataset ID: 69
- DNA sequences: 3,190
- Positions per sequence: 60

## Methodology
1. DNA data loading
2. One-Hot Encoding
3. 80/20 training and testing split
4. Logistic Regression classification
5. Model evaluation

## Results
Test accuracy: 94.51%

## Technologies
- Python
- pandas
- scikit-learn
- ucimlrepo

## How to Run
Install dependencies:

pip install ucimlrepo pandas scikit-learn

Run:

py src/load_data.py
py src/prepare_data.py
py src/train_model.py

## Author
Hafiz Shahryar
