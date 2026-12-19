# ML-Capstone-Project: Chronic Kidney Disease (CKD)

Machine Learning (AIN3101), Badr University in Assiut.
**Team:** Saad Fakry, Riyad Mohamed, Eyad Mohamed

One real clinical dataset (CKD, UCI repository, 400 patients, 24 features) is used for the three tasks required by the project manual:

| Task | Model | Target | Main result (test set) |
|---|---|---|---|
| Regression | Linear Regression | haemoglobin (`hemo`) | RMSE 1.68 g/dL, R² 0.75 |
| Classification | Logistic Regression | `class` (CKD yes/no) | Accuracy 98.75%, recall 0.98, FN = 1 |
| Clustering | K-Means (K = 2) | none | Silhouette 0.238, 85.8% agreement with diagnosis |

## Links
- **Final report:** [project_report.pdf](project_report.pdf)
- **Notebook (Colab):** https://colab.research.google.com/github/Aboleila-Engineer/ML-Capstone-Project/blob/main/notebooks/ML_Capstone_Notebook.ipynb
  (replace `Aboleila-Engineer` with your GitHub username)

## Folder structure
```
ML-Capstone-Project/
├── data/
│   ├── ckd.csv            raw data (UCI, CC BY 4.0)
│   └── ckd_clean.csv      cleaned data (tabs/spaces removed)
├── notebooks/
│   └── ML_Capstone_Notebook.ipynb   full pipeline: EDA, preprocessing, 3 models
├── results/               figures (fig0-fig7), metrics.json, results_summary.csv
├── make_report.py         builds project_report.pdf from results/
├── requirements.txt
├── README.md
└── project_report.pdf
```

## How to run
**Google Colab (easiest):** open the notebook link above, then `Runtime > Run all`. The notebook downloads the data by itself.

**Locally:**
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace ML_Capstone_Notebook.ipynb   # or open it in Jupyter and Run All
cd ..
python make_report.py              # rebuilds project_report.pdf
```

## Pipeline summary
1. **Cleaning:** hidden tabs in text cells removed; 1,012 missing cells imputed (median / most frequent) inside a scikit-learn `Pipeline` (no data leakage).
2. **Encoding and scaling:** One-Hot Encoding for the 10 binary categorical features, `StandardScaler` for the 14 numeric ones.
3. **EDA:** class distribution, box plots (outliers), correlation heatmap.
4. **Models:** 80/20 split, seed 42. Regression metrics: MSE, RMSE, R². Classification: accuracy, confusion matrix (TP/FP/TN/FN), precision, recall, F1. Clustering: Elbow method, Silhouette score, cluster plot.

## Data source
Soundarapandian, P., Rubini, L., Eswaran, P. (2015). Chronic Kidney Disease. UCI Machine Learning Repository, dataset 336. CC BY 4.0.

*For study only, not medical advice.*
