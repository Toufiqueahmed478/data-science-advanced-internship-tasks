# Data Science & Analytics – Advanced Internship Tasks

This repository contains complete starter-to-finish notebooks for the DevelopersHub Corporation Data Science & Analytics advanced internship assignment.

## Completed Tasks

### Task 1: Term Deposit Subscription Prediction
**Objective:** Predict whether a bank customer will subscribe to a term deposit.

**Approach:**
- Load Bank Marketing dataset
- Perform EDA
- Encode categorical features using OneHotEncoder
- Train Logistic Regression and Random Forest
- Evaluate using Confusion Matrix, F1-Score, ROC-AUC, and ROC Curve
- Explain 5 predictions using SHAP

**Expected Findings:**
Random Forest usually captures customer behavior better than Logistic Regression because it handles non-linear patterns. Important features often include call duration, previous outcome, month, age, and campaign-related variables.

---

### Task 2: Customer Segmentation Using K-Means
**Objective:** Cluster mall customers based on income, age, and spending score.

**Approach:**
- Perform EDA
- Scale numerical variables
- Use Elbow Method and Silhouette Score
- Apply K-Means clustering
- Visualize clusters using PCA
- Suggest marketing strategies for each segment

**Expected Findings:**
Customers can be grouped into practical marketing segments such as high-income/high-spending customers, careful spenders, young active customers, and budget-sensitive customers.

---

### Task 3: Energy Consumption Time Series Forecasting
**Objective:** Forecast short-term household energy usage.

**Approach:**
- Parse date and time columns
- Resample data to hourly level
- Engineer time features such as hour, weekday, month, and weekend
- Compare ARIMA, Prophet, and XGBoost
- Evaluate using MAE and RMSE
- Plot actual vs forecasted energy usage

**Expected Findings:**
ARIMA is useful for short-term statistical forecasting, Prophet captures seasonality, and XGBoost performs well when time-based features are informative.

---

### Task 4: Loan Default Risk with Business Cost Optimization
**Objective:** Predict loan default and optimize decision threshold based on business cost.

**Approach:**
- Load Home Credit Default Risk data
- Clean missing values
- Train Logistic Regression and optional CatBoost
- Define false positive and false negative business costs
- Search thresholds from 0.05 to 0.95
- Select threshold with minimum total cost

**Expected Findings:**
The default threshold of 0.50 is not always best. In credit risk, false negatives are usually more expensive, so a lower threshold may reduce total business cost.

---

### Task 5: Interactive Business Dashboard in Streamlit
**Objective:** Build an interactive dashboard for Global Superstore sales and profit analysis.

**Approach:**
- Clean and prepare Global Superstore data
- Build Streamlit dashboard
- Add filters for Region, Category, and Sub-Category
- Display KPIs: Total Sales, Total Profit, Orders, Customers
- Show charts for category sales, regional profit, top customers, segments, and monthly trends

## How to Run in Google Colab

1. Upload this repository folder or individual notebooks to Google Drive.
2. Open any notebook in Google Colab.
3. Run the first installation cell.
4. Run cells from top to bottom.
5. For Kaggle datasets such as Home Credit, download the dataset from Kaggle and upload `application_train.csv` manually to Colab.
6. Save outputs, charts, and notebooks after running.

## Repository Structure

```text
notebooks/
  Task_1_Bank_Marketing_Term_Deposit.ipynb
  Task_2_Customer_Segmentation_KMeans.ipynb
  Task_3_Energy_Time_Series_Forecasting.ipynb
  Task_4_Loan_Default_Cost_Optimization.ipynb
  Task_5_Global_Superstore_Streamlit_Dashboard.ipynb
streamlit_dashboard/
  app.py
requirements.txt
README.md
```

## Submission

Upload this repository to GitHub and submit the GitHub repository link on Google Classroom.
