# CareerPulse AI – Employee Attrition Analytics
## 🚀 Live Demo

[Click here to explore CareerPulse AI](https://careerpulse-ai-k3emhkbxvh3gea7o54udvi.streamlit.app)
An end-to-end HR analytics and machine learning project designed to analyze employee attrition, identify workforce trends, and predict employee turnover using historical HR data.

## 📌 Project Overview

CareerPulse AI combines Python, SQL, machine learning, and interactive data visualization to explore employee attrition patterns and generate meaningful HR insights.

## 🎯 Project Objectives

- Analyze employee attrition trends.
- Identify factors associated with employee turnover.
- Perform exploratory data analysis.
- Develop a machine learning model for attrition prediction.
- Present insights through an interactive Streamlit application.

## 🛠️ Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Database:** SQL, PostgreSQL
- **Machine Learning:** Scikit-learn, Random Forest
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Application:** Streamlit
- **Environment:** Jupyter Notebook

## 📂 Project Structure

```text
CareerPulse-AI/
├── app/
│   └── app.py
├── dashboard/
├── data/
│   ├── raw/
│   └── processed/
├── database/
├── models/
├── notebooks/
├── reports/
├── src/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Dataset

The project uses the IBM HR Employee Attrition dataset.

- Total employee records: 1,470
- Total features: 35
- Employees who left: 237
- Employees who stayed: 1,233

## 🔍 Project Workflow

1. Data quality assessment
2. Exploratory data analysis
3. Python-based HR analytics
4. SQL-based workforce analysis
5. Machine learning model development
6. Model evaluation
7. Interactive Streamlit application

## 🤖 Machine Learning

A Random Forest classification model was developed to predict employee attrition.

The trained model and supporting threshold file are stored in the `models/` directory.

## 📈 Reports and Insights

The `reports/` directory contains:
- Initial exploratory data analysis findings.
- Final model evaluation results.

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/naida-ku/CareerPulse-AI.git
```

**2. Navigate to the project directory**

```bash
cd CareerPulse-AI
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment**

Mac/Linux:

```bash
source .venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app/app.py
```

## ⚠️ Disclaimer

This project is developed for educational and portfolio purposes. Attrition predictions should not be used as the sole basis for employment decisions.

## 👩‍💻 Author

**Naida Krishna**

GitHub: [naida-ku](https://github.com/naida-ku)


## 📸 Project Screenshots

### Dashboard Home
![CareerPulse AI Dashboard Home](screenshots/dashboard_home.png)

### Dashboard Overview
![CareerPulse AI Dashboard Overview](screenshots/dashboard_overview.png)
