"""Builds project_report.pdf from results/metrics.json and results/*.png.
Usage:  python make_report.py            (after running the notebook)
Change GITHUB_USER below to your GitHub username, then re-run to update the links.
"""
import json
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, KeepTogether)

GITHUB_USER = "Aboleila-Engineer"   # <-- change to your GitHub username
REPO = "ML-Capstone-Project"
COLAB = f"https://colab.research.google.com/github/{GITHUB_USER}/{REPO}/blob/main/notebooks/ML_Capstone_Notebook.ipynb"
GITHUB = f"https://github.com/{GITHUB_USER}/{REPO}"

m = json.load(open("results/metrics.json"))
R, C, K = m["reg"], m["cls"], m["clu"]

BLUE = colors.HexColor("#1f4e79"); LIGHT = colors.HexColor("#e8f0f8"); GREEN = colors.HexColor("#2e7d32")
ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["Normal"], fontName="Helvetica", fontSize=10, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15, textColor=BLUE, spaceBefore=12, spaceAfter=6, keepWithNext=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, textColor=GREEN, spaceBefore=8, spaceAfter=4, keepWithNext=1)
cap = ParagraphStyle("cap", parent=body, fontSize=8.5, leading=11, alignment=TA_CENTER, textColor=colors.HexColor("#444444"))
title = ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=24, textColor=colors.white, leading=28)
sub = ParagraphStyle("sub", parent=body, fontSize=12, textColor=colors.white, alignment=TA_CENTER)
center = ParagraphStyle("center", parent=body, alignment=TA_CENTER)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=12, alignment=0, spaceAfter=0)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold", textColor=colors.white)
refst = ParagraphStyle("refst", parent=body, fontSize=8.5, leading=11, spaceAfter=3)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=4, spaceAfter=3)

P = lambda t, s=body: Paragraph(t, s)
B = lambda t: Paragraph(t, bullet, bulletText="\u2022")

def fig(path, width_cm, caption):
    from PIL import Image as PI
    w, h = PI.open(path).size
    img = Image(path, width=width_cm * cm, height=width_cm * cm * h / w)
    return KeepTogether([img, Spacer(1, 3), P(caption, cap), Spacer(1, 6)])

def table(rows, widths, header=True):
    data = [[Paragraph(str(c), cellh if (header and i == 0) else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w * cm for w in widths], repeatRows=1 if header else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9bb")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    if header:
        st += [("BACKGROUND", (0, 0), (-1, 0), BLUE)] + [("BACKGROUND", (0, i), (-1, i), LIGHT) for i in range(2, len(rows), 2)]
    t.setStyle(TableStyle(st))
    return KeepTogether([t])

def on_page(c, d):
    c.saveState()
    c.setFillColor(BLUE); c.rect(0, 0, A4[0], 0.9 * cm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica", 8)
    c.drawCentredString(A4[0] / 2, 0.32 * cm, f"AIN3101 Machine Learning - CKD Capstone Project - Page {d.page}")
    c.restoreState()

doc = SimpleDocTemplate("project_report.pdf", pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                        topMargin=1.8 * cm, bottomMargin=1.8 * cm, title="ML Capstone Project Report - CKD",
                        author="Saad Fakry, Riyad Mohamed, Eyad Mohamed")
S = []

# ---------------- title block ----------------
tb = Table([[P("Predicting Chronic Kidney Disease", title)], [P("Regression, Classification and Clustering on one clinical dataset", sub)]],
           colWidths=[17 * cm])
tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BLUE), ("TOPPADDING", (0, 0), (-1, 0), 18),
                        ("BOTTOMPADDING", (0, -1), (-1, -1), 18), ("LINEBELOW", (0, -1), (-1, -1), 3, GREEN)]))
S += [tb, Spacer(1, 10),
      P("<b>Machine Learning (AIN3101), Fall 2026 - Capstone Project</b><br/>School of Artificial Intelligence &amp; Data Management, Badr University in Assiut", center),
      P("<b>Team:</b> Saad Fakry, Riyad Mohamed, Eyad Mohamed", center),
      P(f'<b>Google Colab notebook:</b> <link href="{COLAB}" color="blue">{COLAB}</link>', ParagraphStyle("lk", parent=center, fontSize=8.5, leading=11)),
      P(f'<b>GitHub repository:</b> <link href="{GITHUB}" color="blue">{GITHUB}</link>', ParagraphStyle("lk2", parent=center, fontSize=8.5, leading=11)),
      Spacer(1, 4)]

# ---------------- I. Introduction ----------------
S += [P("I. Introduction", h1), P("Project goal", h2),
      P("Doctors use laboratory tests to decide whether a patient has a disease. In this project we use one real clinical dataset, "
        "<b>Chronic Kidney Disease (CKD)</b>, to practise the three main families of machine learning with the simplest suitable model each:", body),
      B("<b>Regression</b> (Linear Regression): predict a patient's haemoglobin level (a continuous value)."),
      B("<b>Classification</b> (Logistic Regression): predict whether a patient has CKD (yes / no)."),
      B("<b>Clustering</b> (K-Means): find groups of similar patients without using the diagnosis."),
      Spacer(1, 4), P("Data description", h2),
      P("The data comes from the <b>UCI Machine Learning Repository</b> (dataset 336, Soundarapandian et al., 2015, licence CC BY 4.0) "
        "and was collected in a hospital in India. It is saved in the <font face='Courier'>data/</font> folder of the repository.", body),
      table([["Item", "Value"],
             ["Patients", f"{m['n_patients']}"],
             ["Features", f"{m['n_features']} ({m['n_numeric']} numeric, {m['n_categorical']} categorical)"],
             ["Examples of features", "blood pressure, urine specific gravity (sg), albumin (al), blood glucose (bgr), urea (bu), serum creatinine (sc), haemoglobin (hemo), packed cell volume (pcv), hypertension, diabetes, appetite"],
             ["Classification target", f"class: CKD = 250 patients ({m['ckd_share']*100:.1f}%), not CKD = 150 ({100-m['ckd_share']*100:.1f}%)"],
             ["Regression target", f"hemo (haemoglobin, g/dL); mean {R['hemo_mean']}, std {R['hemo_std']}"],
             ["Missing cells", f"{m['missing_cells']:,} (about 10% of all cells)"]],
            [4.3, 12.7])]

# ---------------- II. Preprocessing & EDA ----------------
S += [P("II. Data Preprocessing and EDA", h1), P("Cleaning and preprocessing steps", h2),
      B("<b>Text cleaning:</b> the raw file contains hidden tabs in text cells (for example 'ckd' followed by a tab), which created a false third class. We strip all whitespace; the cleaned file is saved as <font face='Courier'>data/ckd_clean.csv</font>."),
      B(f"<b>Missing values:</b> {m['missing_cells']:,} cells are missing (largest gaps: red blood cells 38%, red cell count 33%, white cell count 27%). Dropping rows would remove most patients, so we impute: <b>median</b> for numeric and <b>most frequent value</b> for categorical features."),
      B("<b>Encoding:</b> the 10 categorical features are all binary (yes/no, normal/abnormal, present/notpresent) and nominal, so we use <b>One-Hot Encoding</b> (one 0/1 column each)."),
      B("<b>Scaling:</b> numeric features are standardised with <b>StandardScaler</b> (mean 0, std 1), which K-Means needs because it uses distances."),
      B("<b>Split:</b> 80% training / 20% test (seed 42). Classification uses a stratified split (320 / 80 patients). For regression we remove the 52 patients without a haemoglobin value (278 train / 70 test)."),
      B("<b>No data leakage:</b> imputation, encoding and scaling are inside a scikit-learn Pipeline, so they are learned from the training data only."),
      B("<b>Outliers:</b> box plots show extreme values of creatinine and urea. They are real values of very sick patients, so we keep them."),
      Spacer(1, 4), P("Key findings from EDA", h2),
      B("The target is moderately imbalanced (62.5% CKD). A model that always answers 'CKD' would already be 62.5% accurate, so accuracy alone is not enough (Figure 1)."),
      B("CKD patients have clearly <b>lower haemoglobin and lower urine specific gravity</b> and <b>higher creatinine, urea, blood glucose and albumin</b> (Figure 2). The two groups are well separated, so we expect a good classifier."),
      B(f"Haemoglobin is strongly correlated with packed cell volume (r = {m['corr_hemo_pcv']}), red cell count (0.8) and specific gravity (r = {m['corr_hemo_sg']}), and negatively with albumin (-0.63) and urea (-0.61) (Figure 3)."),
      fig("results/fig1_target.png", 6.2, "Figure 1. Distribution of the target class."),
      fig("results/fig2_boxplots.png", 13.5, "Figure 2. Key features by class. CKD patients differ clearly from healthy ones."),
      fig("results/fig3_correlation.png", 11.5, "Figure 3. Correlation matrix of the numeric features.")]

# ---------------- III. Modeling and results ----------------
S += [P("III. Modeling and Results", h1), P("1. Regression: Linear Regression (target: haemoglobin)", h2),
      P("A Linear Regression model was trained on all features except the label, and evaluated on the 70 unseen test patients.", body),
      table([["Metric", "Value", "Meaning"],
             ["MSE", f"{R['mse']}", "average squared error (g/dL squared)"],
             ["RMSE", f"{R['rmse']} g/dL", "typical error in the units of haemoglobin"],
             ["R<super>2</super>", f"{R['r2']}", "share of the variance explained"],
             ["Baseline RMSE", f"{R['baseline_rmse']} g/dL", "always predicting the training mean"],
             ["RMSE / R<super>2</super> without pcv", f"{R['rmse_no_pcv']} / {R['r2_no_pcv']}", "sensitivity check"]],
            [4.6, 3.4, 9]),
      Spacer(1, 6),
      P(f"<b>Interpretation.</b> The model's typical error is about {R['rmse']} g/dL, half of the {R['baseline_rmse']} g/dL of the naive baseline. "
        f"An R<super>2</super> of {R['r2']} means the model explains about 75% of the variation in haemoglobin of new patients; the remaining 25% is not captured (noise, imputed values, non-linear effects). "
        f"The strongest coefficients are the anaemia flag (-1.58), bacteria in urine (-1.35) and pcv (+1.31). Because pcv is almost a copy of haemoglobin (r = 0.9), "
        f"we also removed it: R<super>2</super> falls to {R['r2_no_pcv']} (RMSE {R['rmse_no_pcv']}), so the model is still useful but pcv gives a large part of the accuracy.", body),
      fig("results/fig4_regression.png", 14, "Figure 4. Left: actual vs predicted haemoglobin on the test set. Right: residuals."),

      P("2. Classification: Logistic Regression (target: CKD yes / no)", h2),
      P("Logistic Regression was trained on the 320 training patients and tested on 80 unseen patients (positive class = CKD).", body),
      table([["Metric", "Value"],
             ["Accuracy", f"{(C['tp']+C['tn'])/(C['tp']+C['tn']+C['fp']+C['fn'])*100:.2f}% (baseline always 'CKD': {C['baseline_acc']*100:.1f}%)"],
             ["Precision", f"{C['precision']:.2f}"], ["Recall", f"{C['recall']:.2f}"], ["F1-score", f"{C['f1']:.2f}"],
             ["5-fold CV accuracy (all data)", f"{C['cv_mean']:.3f} +/- {C['cv_std']:.3f}"]],
            [6, 11]),
      Spacer(1, 6),
      table([["", "Predicted CKD", "Predicted not CKD"],
             ["<b>Actual CKD</b>", f"TP = {C['tp']}", f"FN = {C['fn']}"],
             ["<b>Actual not CKD</b>", f"FP = {C['fp']}", f"TN = {C['tn']}"]], [5, 5.5, 5.5]),
      Spacer(1, 6),
      P(f"<b>Confusion matrix analysis.</b> Of 80 test patients, {C['tp']+C['tn']} were classified correctly. "
        f"There were <b>no false positives (FP = 0)</b>, so precision is 1.00: every patient called sick was sick. "
        f"There was <b>one false negative (FN = 1)</b>: one sick patient was predicted healthy, so recall is {C['recall']:.2f} (49 of 50 found).", body),
      P("<b>Precision / recall trade-off.</b> In a medical setting a false negative is the more dangerous error, because a sick patient might go home without treatment, "
        "while a false positive only causes an extra confirmation test. Therefore <b>minimising false negatives (high recall) is the priority</b> here. "
        "If needed, the decision threshold can be lowered below 0.5 to catch even more sick patients, accepting a few more false alarms. "
        "The test set is small (80 patients), so one patient changes accuracy by 1.25 points; the cross-validation score (99%) confirms the result is stable.", body),
      fig("results/fig5_confusion.png", 7.2, "Figure 5. Confusion matrix of Logistic Regression on the test set."),

      P("3. Clustering: K-Means (no labels)", h2),
      P("K-Means was run on all preprocessed (standardised) features without the label. The label was used only afterwards to interpret the clusters.", body),
      fig("results/fig6_elbow.png", 12.5, "Figure 6. Elbow method (left) and silhouette score for K = 2 to 10 (right)."),
      P(f"<b>Choice of K.</b> The elbow curve decreases almost steadily and has no sharp elbow; it only flattens slightly after K = 5 to 6. "
        f"The silhouette score is the highest at <b>K = 2</b> ({K['sil_per_k'][0]}) and lower for every larger K (about 0.21 at K = 5, 0.20 at K = 6). "
        f"K = 2 also matches the medical question (sick vs healthy), so we chose K = 2; the elbow supports this choice only weakly.", body),
      P(f"<b>Silhouette score = {K['silhouette']}.</b> It is positive but low (1 = perfect, 0 = overlapping clusters): the groups are real but not sharply separated, which is expected with many mixed features.", body),
      table([["Cluster", "Patients", "Median hemo", "Median creatinine", "Median urea", "Median albumin", "True labels inside"],
             ["Sick profile", "193", "10.3", "2.8", "65.5", "2", "193 CKD, 0 not CKD"],
             ["Healthy profile", "207", "14.9", "1.0", "31.0", "0", "57 CKD, 150 not CKD"]],
            [2.8, 1.8, 2.2, 2.6, 2.1, 2.3, 3.2]),
      Spacer(1, 6),
      P(f"<b>Interpretation.</b> One cluster has the <b>sick profile</b> (low haemoglobin, high creatinine and urea, albumin in urine) and contains only CKD patients. "
        f"The other has the <b>healthy profile</b> and contains all 150 healthy patients plus 57 CKD patients, probably early or mild cases that look like healthy patients. "
        f"Without ever seeing the diagnosis, K-Means matches it for {K['purity']*100:.1f}% of the patients.", body),
      fig("results/fig7_clusters.png", 12.5, "Figure 7. Haemoglobin vs creatinine coloured by K-Means cluster (left) and by the true label (right).")]

# ---------------- IV. Conclusion ----------------
S += [P("IV. Conclusion", h1), P("Best model for each task", h2),
      table([["Task", "Model", "Main result"],
             ["Regression", "Linear Regression", f"RMSE {R['rmse']} g/dL, R<super>2</super> {R['r2']}"],
             ["Classification", "Logistic Regression", f"Accuracy {(C['tp']+C['tn'])/(C['tp']+C['tn']+C['fp']+C['fn'])*100:.2f}%, recall {C['recall']:.2f}, 1 false negative"],
             ["Clustering", "K-Means (K = 2)", f"Silhouette {K['silhouette']}, {K['purity']*100:.1f}% agreement with diagnosis"]],
            [3.5, 4.5, 9]),
      Spacer(1, 6), P("Challenges encountered", h2),
      B("Hidden tab characters in the text data created a false class and had to be cleaned."),
      B("About 10% of the cells were missing, so imputation (inside a pipeline, to avoid leakage) was necessary."),
      B("The regression target is almost duplicated by another feature (pcv), so we added a check without it."),
      B("The test sets are small (80 and 70 patients) and we used a single split, so small differences may be due to chance. The elbow plot had no clear elbow."),
      B("The data comes from one hospital in India, so results may not transfer to other populations."),
      P("Next steps", h2),
      B("Try Gradient Boosting or Random Forest for regression and classification."),
      B("Use PCA before clustering (and for a 2D cluster plot) and try other algorithms such as hierarchical clustering."),
      B("Lower the classification threshold to push false negatives to zero and evaluate with ROC-AUC."),
      B("Use repeated cross-validation instead of one split and validate on data from another hospital."),
      P("<i>These models are for study only and are not medical advice.</i>", body),
      P("References", h2),
      P("[1] Soundarapandian, P., Rubini, L., Eswaran, P. (2015). Chronic Kidney Disease. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease (CC BY 4.0).", refst),
      P("[2] Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.", refst)]

doc.build(S, onFirstPage=on_page, onLaterPages=on_page)
print("project_report.pdf created")
