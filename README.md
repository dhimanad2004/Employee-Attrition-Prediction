# Employee Attrition Prediction

An end-to-end Machine Learning-based web application developed using Django to predict employee attrition. The application integrates a classification model to determine whether an employee is likely to leave an organization or stay, along with the estimated probability of employee attrition in percentage.


Live link:- https://employee-attrition-prediction-sh3y.onrender.com/

## Features

- **Employee Attrition Prediction:** Predicts whether an employee is likely to leave or stay using Logistic Regression.
- **Probability Estimation:** Displays the estimated probability of employee attrition in percentage.
- **Interactive Web Interface:** Allows users to enter employee information and generate predictions.
- **Data Preprocessing:** Handles skewness, categorical variables, and unnecessary features.
- **Statistical Feature Selection:** Identifies significant employee attributes using Chi-Square and ANOVA F-test.
- **Imbalanced Data Handling:** Implements SMOTE to address class imbalance and improve minority-class recognition.
- **Model Comparison:** Evaluates Logistic Regression and Random Forest with and without SMOTE.
- **Comprehensive Model Evaluation:** Uses Accuracy, Precision, Recall, F1-Score, ROC-AUC, Balanced Accuracy, Specificity, MCC, and Confusion Matrix.

## Tech Stack

- **Programming Language:** Python
- **Backend Framework:** Django
- **Machine Learning:** Scikit-learn
- **Data Manipulation:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Imbalanced Data Handling:** Imbalanced-learn (SMOTE)
- **Feature Selection:** Chi-Square Test, ANOVA F-test
- **Data Transformation:** Box-Cox, Yeo-Johnson
- **Feature Encoding:** Label Encoding, Custom Ordinal Encoding
- **Feature Scaling:** StandardScaler
- **Frontend:** HTML, CSS, Bootstrap
- **Model Integration:** Pickle / Joblib (if used in the deployment implementation)

---

## Machine Learning Workflow

### 1. Data Preprocessing

Performed initial data inspection and preprocessing to prepare the employee dataset for model development.

- Removed unnecessary columns: EmployeeCount, StandardHours, EmployeeNumber, and Over18.
- Examined numerical features using skewness and kurtosis.
- Identified highly skewed numerical features for statistical transformation.

### 2. Feature Transformation

Applied statistical transformation techniques to reduce skewness and improve numerical feature distributions.

- **Yeo-Johnson Transformation:** Applied to DistanceFromHome, MonthlyIncome, NumCompaniesWorked, TotalWorkingYears, and YearsAtCompany.
- **Box-Cox Transformation:** Applied to PercentSalaryHike.

### 3. Statistical Feature Selection

Used statistical hypothesis testing to identify employee attributes significantly associated with the target variable (Attrition).

**Chi-Square Test:**
- Applied to categorical features.
- Evaluated the association between categorical employee attributes and attrition.

**ANOVA F-test:**
- Applied to numerical features.
- Evaluated differences in numerical feature distributions across attrition classes.

Features with a p-value below 0.05 were selected as statistically significant.

**Final Selected Features (18):**

- OverTime
- MaritalStatus
- JobRole
- TotalWorkingYears
- MonthlyIncome
- YearsAtCompany
- JobLevel
- Age
- YearsInCurrentRole
- YearsWithCurrManager
- StockOptionLevel
- JobInvolvement
- JobSatisfaction
- EnvironmentSatisfaction
- DistanceFromHome
- WorkLifeBalance
- TrainingTimesLastYear
- DailyRate

### 4. Feature Encoding

Converted categorical attributes into numerical representations using Label Encoding and custom ordinal mappings.

The encoding process included:
- OverTime
- MaritalStatus
- JobRole

### 5. Train-Test Splitting

Divided the dataset into training and testing subsets using an 80:20 ratio.

- Training Data: 80%
- Testing Data: 20%
- Random State: 42
- Stratification: Applied to maintain the original class distribution.

### 6. Handling Class Imbalance Using SMOTE

The dataset contains an imbalance between employees who leave the organization and those who stay.

To address this, implemented **Synthetic Minority Over-sampling Technique (SMOTE)**.

**SMOTE Configuration:**
- Sampling Strategy: Minority
- K-Neighbors: 10
- Random State: 42

SMOTE generates synthetic samples for the minority class, helping classification algorithms learn from underrepresented attrition cases.

Both original and SMOTE-balanced training datasets were used to compare model performance.

### 7. Model Training

Trained and evaluated two classification algorithms under two different training conditions.

| Model | Training Approach |
|---|---|
| Logistic Regression | Original Dataset |
| Random Forest Classifier | Original Dataset |
| Logistic Regression | SMOTE-Balanced Dataset |
| Random Forest Classifier | SMOTE-Balanced Dataset |

---

## Model Evaluation & Comparison

To identify the most suitable classification algorithm, four model configurations were evaluated using multiple performance metrics rather than relying exclusively on accuracy.

### Evaluation Metrics

The following evaluation techniques were implemented:

**1. Accuracy Score**

Measures the overall percentage of correctly classified employees.

**2. Precision**

Measures how many employees predicted as likely to leave actually belong to the attrition class. Higher precision reduces false attrition warnings.

**3. Recall (Sensitivity)**

Measures how many actual attrition cases are correctly identified. Higher recall means fewer employees who leave are incorrectly predicted to stay.

**4. F1-Score**

Calculates the harmonic mean of precision and recall. It is particularly useful when evaluating classification models on imbalanced datasets.

**5. ROC-AUC Score**

Measures the model's ability to distinguish between employees who leave and employees who stay across different classification thresholds.

**6. Balanced Accuracy**

Calculates the average recall across both classes, providing a more representative measure when class distributions are unequal.

**7. Specificity**

Measures the model's ability to correctly identify employees who stay in the organization.

**8. Matthews Correlation Coefficient (MCC)**

Evaluates the overall quality of binary classification by considering True Positives, True Negatives, False Positives, and False Negatives.

**9. Confusion Matrix**

Provides a detailed breakdown of correct and incorrect predictions for both attrition classes.

### Model Performance Comparison

The following results were obtained from the test dataset:

| Evaluation Metric | Basic Logistic Regression | Basic Random Forest | SMOTE Logistic Regression | SMOTE Random Forest |
|---|---:|---:|---:|---:|
| Accuracy | 88.47% | 85.76% | 76.27% | 84.07% |
| Precision | 76.92% | 66.67% | 37.50% | 51.61% |
| Recall | 41.67% | 25.00% | 68.75% | 33.33% |
| F1-Score | **54.05%** | 36.36% | 48.53% | 40.51% |
| ROC-AUC | **81.96%** | 79.19% | 81.67% | 80.75% |
| Balanced Accuracy | 69.62% | 61.29% | **73.24%** | 63.63% |
| Specificity | **97.57%** | **97.57%** | 77.73% | 93.93% |
| MCC | **0.5109** | 0.3480 | 0.3750 | 0.3281 |

### Confusion Matrix Results

The confusion matrices provide a detailed understanding of how each model classifies employees.

| Model | True Negatives | False Positives | False Negatives | True Positives |
|---|---:|---:|---:|---:|
| Basic Logistic Regression | 241 | 6 | 28 | 20 |
| Basic Random Forest | 241 | 6 | 36 | 12 |
| SMOTE Logistic Regression | 192 | 55 | 15 | 33 |
| SMOTE Random Forest | 232 | 15 | 32 | 16 |

*Here, the positive class represents employee attrition.*

---

## Why Basic Logistic Regression Was Selected

**Selected Model: Basic Logistic Regression (Without SMOTE)**

Based on the comparative evaluation, Basic Logistic Regression was identified as the best-performing model in the implemented experiment.

The selection was based on the following factors:

**1. Highest Accuracy (88.47%)**

Achieved the highest overall classification accuracy among all four configurations, correctly classifying 261 out of 295 test samples.

**2. Highest Precision (76.92%)**

Among the four configurations, it achieved the highest precision, indicating that its positive attrition predictions were more reliable.

**3. Highest F1-Score (54.05%)**

Achieved the highest F1-score, providing the best balance between precision and recall among the evaluated configurations.

**4. Highest ROC-AUC (81.96%)**

Demonstrated the strongest overall discrimination ability across classification thresholds.

**5. Highest Matthews Correlation Coefficient (0.5109)**

Achieved the highest MCC, indicating the strongest overall correlation between actual and predicted classifications.

**6. High Specificity (97.57%)**

Correctly identified 241 out of 247 employees who stayed in the organization, with only six false attrition predictions.

### Why Not Logistic Regression with SMOTE?

Although SMOTE Logistic Regression achieved a higher recall of 68.75%, it also produced:

- Lower accuracy (76.27%).
- Lower precision (37.50%).
- Lower F1-score (48.53%).
- Lower MCC (0.3750).

It identified more employees who actually left, but also generated considerably more false-positive predictions.

Therefore, Basic Logistic Regression was selected based on its stronger overall performance across the evaluated metrics.

**Final Model Decision:** Basic Logistic Regression provides the strongest overall classification performance in this experiment, although SMOTE Logistic Regression offers better minority-class recall. The preferred model depends on the business priority between reliable predictions and identifying as many potential attrition cases as possible.

---

## Application Output

The trained classification model is integrated into the Django web application.

The application accepts employee-related information and generates:

- **Attrition Prediction:** Whether the employee is likely to leave (Yes/No).
- **Attrition Probability:** Estimated probability of employee attrition in percentage.

The probability-based output provides additional information beyond the binary classification result.

---

## Installation & Local Setup Guidelines

Follow these instructions to get a copy of the project up and running on your local machine for development and testing.

### Prerequisites

Make sure you have Python 3.x and Git installed on your system.

### 1. Clone the Repository

```bash
git clone [https://github.com/dhimanad2004/Employee-Attrition-Prediction.git](https://github.com/dhimanad2004/Employee-Attrition-Prediction.git)
cd Employee-Attrition-Prediction
```

### 2. Create and Activate a Virtual Environment

**Windows (Command Prompt):**

```bash
python -m venv emp_env
emp_env\Scripts\activate.bat
```
**Windows (PowerShell):**

```bash
python -m venv emp_env
.\emp_env\Scripts\Activate.ps1
```

**Mac / Linux:**

```bash
python3 -m venv emp_env
source emp_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

```bash
python manage.py migrate
```

### 5. Start the Development Server

```bash
python manage.py runserver
```

Open your browser and navigate to:

```text
Visit http://127.0.0.1:8000/ in your browser.
```

---

## Live Demo

**Live Application:** https://employee-attrition-prediction-sh3y.onrender.com/

## About

Employee Attrition Prediction is an end-to-end Machine Learning and web development project designed to identify potential employee attrition risks.

The project combines statistical feature selection, data transformation, class imbalance analysis, comparative classification modelling, and comprehensive model evaluation with Django-based web application development.

It demonstrates the practical application of Machine Learning in understanding employee behaviour and generating probability-based attrition predictions.

---

## Author

**Ankush Dhiman**

MCA | Aspiring Data Analyst & Machine Learning Enthusiast

LinkedIn: https://www.linkedin.com/in/ankush-dhiman-1a162a390/
