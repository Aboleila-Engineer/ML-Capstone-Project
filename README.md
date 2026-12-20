# ML-Capstone-Project: Chronic Kidney Disease (CKD)

Machine Learning (AIN3101), Badr University in Assiut
**Team:** Saad Fakry, Riyad Mohamed, Eyad Mohamed

## About the project
One dataset (Chronic Kidney Disease, UCI repository, 400 patients, 24 features) is used for the three tasks of the project manual:

| Task | Model | Target | Result (test set) |
|---|---|---|---|
| Regression | Linear Regression | haemoglobin (`hemo`) | RMSE 1.645 g/dL, R² 0.757 |
| Classification | Logistic Regression | `class` (CKD yes / no) | Accuracy 98.75%, Precision 1.00, Recall 0.98 |
| Clustering | K-Means (K = 2) | none | Silhouette 0.262 |

## Links
- **Final report:** [project_report.pdf](project_report.pdf)
- **Google Colab notebook:** https://colab.research.google.com/github/Aboleila-Engineer/ML-Capstone-Project/blob/main/notebooks/ML_Capstone_Notebook.ipynb

(If your GitHub username is not `Aboleila-Engineer`, replace it in the Colab link above and in the report.)

## Folder structure
```
ML-Capstone-Project/
├── data/
│   ├── ckd.csv           raw data
│   └── ckd_clean.csv     cleaned data (tabs removed, missing values filled)
├── notebooks/
│   └── ML_Capstone_Notebook.ipynb
├── results/              figures (fig1 - fig7)
├── README.md
└── project_report.pdf
```

## How to run
**Google Colab (easiest):** open the notebook link above and click `Runtime > Run all`. The data is downloaded automatically.

**On your computer:**
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
jupyter notebook notebooks/ML_Capstone_Notebook.ipynb
```

## Steps in the notebook
1. Load and inspect the data
2. Clean it (remove hidden tabs, fill missing values)
3. EDA (target distribution, box plots, correlation)
4. Encoding, scaling and 80/20 split
5. Regression, Classification and Clustering with the metrics required by the manual

## Data source
Soundarapandian, P., Rubini, L., Eswaran, P. (2015). Chronic Kidney Disease. UCI Machine Learning Repository, dataset 336. CC BY 4.0.

*For study only, not medical advice.*
