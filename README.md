# Loan Analysis — Lending Club

A statistical analysis of **Lending Club** loan data spanning 10 years (~2 million samples) sourced from [Kaggle](https://www.kaggle.com/datasets/wordsforthewise/lending-club). The goal is to understand the factors that drive loan default and to build interpretable statistical models for credit risk assessment.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Methodology](#methodology)
- [Requirements](#requirements)
- [Results](#results)
- [References](#references)

---

## Project Overview

This project applies classical statistical techniques to a large-scale consumer lending dataset to answer the question:

> **What borrower and loan characteristics are most predictive of loan risk?**

Rather than relying on black-box machine learning, the analysis uses well-established statistical methods that provide interpretable coefficients, p-values, and goodness-of-fit diagnostics.

---

## Dataset

| Property            | Details                                                                                                        |
| ------------------- | -------------------------------------------------------------------------------------------------------------- |
| **Source**          | [Kaggle — Lending Club Loan Data](https://www.kaggle.com/datasets/adarshsng/lending-club-loan-data-csv)        |
| **Period**          | 2007 – 2018 (10 years)                                                                                         |
| **Size**            | ~2 million loan records                                                                                        |
| **Target variable** | Interest rate                                                                                                  |
| **Key features**    | Loan amount, term, grade, annual income, DTI, FICO score, employment length, home ownership, purpose, and more |

> **Note:** The raw dataset is not included in this repository due to its size. Download it from Kaggle and place it in a `data/loan club` directory before running the notebooks.

---

## Methodology

The project follows a rigorous statistical pipeline:

### 1. Data Preparation

- Handling missing values and outliers
- Feature engineering (e.g., encoding categorical variables, creating derived ratios)
- **Variance Inflation Factor (VIF)** analysis to detect and remove multicollinear predictors, ensuring stable coefficient estimates in subsequent regression models

### 2. Exploratory Data Analysis (EDA)

- Univariate and bivariate distributions of key features
- Correlation heatmaps

### 3. Model Training

| Model                            | Purpose                                                      |
| -------------------------------- | ------------------------------------------------------------ |
| **OLS (Ordinary Least Squares)** | Linear regression model baseline                             |
| **GLM — Poisson Family**         | Capturing asymmetric response patterns in interest rate data |

Both models are fitted using library **statsmodels**, which provides full regression tables with standard errors, z/t-statistics, and p-values.

### 4. Hypothesis Testing & Residual Analysis

- Checking regression assumptions (linearity, homoscedasticity, normality of residuals)
- Residual plots (fitted vs. residuals, Q-Q plots, scale-location)
- Influence diagnostics (leverage, Cook's distance)
- Comparing nested models with likelihood-ratio tests and AIC/BIC

---

## Requirements

The project is implemented in **Python 3.8+**. Key dependencies:

| Package       | Role                       |
| ------------- | -------------------------- |
| `pandas`      | Data manipulation          |
| `numpy`       | Numerical computing        |
| `statsmodels` | OLS, GLM, diagnostics      |
| `scipy`       | Statistical tests          |
| `matplotlib`  | Plotting                   |
| `seaborn`     | Statistical visualizations |
| `jupyter`     | Notebook environment       |

Install all dependencies with:

```bash
pip install pandas numpy statsmodels scipy matplotlib seaborn jupyter
```

---

## Results

The analysis report is available in `Rapport - Analyse de Taux d'Interet.pdf`, which includes:

- Detailed EDA findings
- Regression tables with coefficient interpretations
- Diagnostic plots
- Discussion of results and implications for credit risk assessment

---

## References

- Lending Club Loan Data — [Kaggle](https://www.kaggle.com/datasets/adarshsng/lending-club-loan-data-csv)
- Statsmodels documentation — [statsmodels.org](https://www.statsmodels.org)
- Variance Inflation Factor (VIF) — [VIF Explanation](https://en.wikipedia.org/wiki/Variance_inflation_factor)
