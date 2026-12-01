
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerPulse AI",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "random_forest_attrition_model.pkl"
THRESHOLD_PATH = BASE_DIR / "models" / "attrition_threshold.pkl"
DATA_PATH = (
    BASE_DIR / "data" / "raw" / "ibm_hr"
    / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

# --------------------------------------------------
# 2. LOAD MODEL AND DATA
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


model = load_model()
threshold = float(joblib.load(THRESHOLD_PATH))
data = load_data()
df = data.copy()

# --------------------------------------------------
# 3. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("📊 CareerPulse AI")
st.sidebar.caption("HR Analytics Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Attrition Prediction",
        "HR Analytics",
        "Model Performance",
        "Business Insights"
    ]
)

# --------------------------------------------------
# 4. HOME PAGE
# --------------------------------------------------

if page == "Home":

    # Header
    st.title("📊 CareerPulse AI")
    st.subheader("Employee Attrition Analytics & Prediction")

    st.markdown(
        """
        Understand your workforce. Discover attrition patterns.
        Support better HR decisions with data and machine learning.
        """
    )

    st.divider()

    # Workforce KPIs
    st.subheader("Workforce Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        label="👥 Total Employees",
        value="1,470"
    )

    col2.metric(
        label="📉 Employees Left",
        value="237"
    )

    col3.metric(
        label="📊 Attrition Rate",
        value="16.12%"
    )

    st.divider()

    # Application modules
    st.subheader("Explore Your Analytics Platform")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🎯 Attrition Prediction")
            st.write(
                "Estimate employee attrition probability "
                "using the trained machine learning model."
            )

        with st.container(border=True):
            st.markdown("### 📊 Model Performance")
            st.write(
                "Compare four machine learning models "
                "using classification evaluation metrics."
            )

    with col2:
        with st.container(border=True):
            st.markdown("### 📈 HR Analytics")
            st.write(
                "Explore workforce patterns, departments, "
                "overtime and employee attrition."
            )

        with st.container(border=True):
            st.markdown("### 💡 Business Insights")
            st.write(
                "Discover important HR findings and "
                "data-driven retention recommendations."
            )

    st.divider()

    # Project information
    st.subheader("About the Project")

    st.write(
        """
        CareerPulse AI is an end-to-end HR analytics project
        developed using Python, SQL, Machine Learning,
        Power BI and Streamlit.

        **Dataset:** IBM HR Analytics Employee Attrition Dataset
        """
    )

    st.info(
        "This application uses a public dataset for demonstration. "
        "Predictions should not be used as the sole basis for "
        "real employee decisions."
    )
# --------------------------------------------------
# 5. ATTRITION PREDICTION PAGE
# --------------------------------------------------

elif page == "Attrition Prediction":

    st.title("Employee Attrition Prediction")

    st.write(
        "Enter employee information to estimate attrition probability."
    )

    st.info(
        "Fields are initially populated with typical values "
        "from the sample dataset. You can change them."
    )

    feature_names = list(model.feature_names_in_)
    employee_data = {}

    with st.form("employee_prediction_form"):

        st.subheader("Employee Information")

        columns = st.columns(2)

        for index, feature in enumerate(feature_names):

            with columns[index % 2]:

                if feature not in data.columns:
                    st.error(f"Missing dataset feature: {feature}")
                    continue

                series = data[feature]

                if pd.api.types.is_numeric_dtype(series):

                    default_value = float(series.median())
                    min_value = float(series.min())
                    max_value = float(series.max())

                    employee_data[feature] = st.number_input(
                        feature,
                        min_value=min_value,
                        max_value=max_value,
                        value=default_value,
                        step=1.0
                    )

                else:

                    options = sorted(
                        series.dropna().unique().tolist()
                    )

                    default_value = series.mode().iloc[0]

                    employee_data[feature] = st.selectbox(
                        feature,
                        options,
                        index=options.index(default_value)
                    )

        submitted = st.form_submit_button(
            "Predict Attrition Risk",
            use_container_width=True
        )

    if submitted:

        input_df = pd.DataFrame(
            [employee_data],
            columns=feature_names
        )

        probability = model.predict_proba(input_df)[0][1]

        prediction = int(probability >= threshold)

        st.divider()

        st.subheader("Prediction Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Estimated Attrition Probability",
                f"{probability * 100:.2f}%"
            )

        with col2:
            st.metric(
                "Decision Threshold",
                f"{threshold * 100:.0f}%"
            )

        if prediction == 1:

            st.error("Higher predicted attrition risk")

        else:

            st.success("Lower predicted attrition risk")

        st.caption(
            "This estimate reflects patterns learned from historical "
            "sample data. It is not a certainty or a reliable prediction "
            "of an individual's future behaviour."
        )

# --------------------------------------------------
# 6. OTHER PAGES - UNDER DEVELOPMENT
# --------------------------------------------------


elif page == "HR Analytics":

    st.title("📊 HR Analytics")
    st.caption("Workforce overview and employee attrition analysis")

    # Workforce metrics
    total_employees = len(df)
    employees_left = (df["Attrition"] == "Yes").sum()
    employees_stayed = total_employees - employees_left
    attrition_rate = (employees_left / total_employees) * 100

    st.subheader("Workforce Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Employees", f"{total_employees:,}")
    col2.metric("Employees Left", f"{employees_left:,}")
    col3.metric("Employees Stayed", f"{employees_stayed:,}")
    col4.metric("Attrition Rate", f"{attrition_rate:.2f}%")

    st.divider()

    # Department-wise attrition
    st.subheader("Department-wise Attrition")

    department_data = (
        df.groupby("Department")["Attrition"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Attrition Rate")
    )

    st.bar_chart(
        department_data,
        x="Department",
        y="Attrition Rate",
        y_label="Attrition Rate (%)"
    )

    st.caption(
        "Percentage of employees who left within each department."
    )

    st.divider()

    # Overtime analysis
    st.subheader("⏰ Overtime and Attrition")

    overtime_data = (
        df.groupby("OverTime")["Attrition"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Attrition Rate")
    )

    st.bar_chart(
        overtime_data,
        x="OverTime",
        y="Attrition Rate",
        y_label="Attrition Rate (%)"
    )

    st.caption(
        "Comparison of attrition rates between employees "
        "working overtime and those who do not."
    )

    st.divider()

    # Age group analysis
    st.subheader("Age Group Analysis")

    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[17, 25, 35, 45, 55, 65],
        labels=["18-25", "26-35", "36-45", "46-55", "56-65"]
    )

    age_data = (
        df.groupby("Age_Group", observed=False)["Attrition"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Attrition Rate")
    )

    st.bar_chart(
        age_data,
        x="Age_Group",
        y="Attrition Rate",
        y_label="Attrition Rate (%)"
    )

    st.caption(
        "Percentage of employees who left within each age group."
    )

elif page == "Model Performance":

    st.title("Model Performance")
    st.write("Compare the performance of four machine learning models.")

    # Model evaluation results
    results = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Decision Tree",
            "Random Forest",
            "Gradient Boosting"
        ],
        "Accuracy": [0.7517, 0.7653, 0.8095, 0.8469],
        "Precision": [0.3488, 0.3472, 0.4308, 0.6000],
        "Recall": [0.6383, 0.5319, 0.5957, 0.1277],
        "F1 Score": [0.4511, 0.4202, 0.5000, 0.2105],
        "ROC-AUC": [0.8027, 0.6436, 0.7890, 0.8008]
    })

    st.subheader("Model Comparison")
    st.dataframe(
        results.style.format({
            "Accuracy": "{:.2%}",
            "Precision": "{:.2%}",
            "Recall": "{:.2%}",
            "F1 Score": "{:.2%}",
            "ROC-AUC": "{:.2%}"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Performance Comparison")

    chart_data = results.set_index("Model")[
        ["Accuracy", "Precision", "Recall", "F1 Score", "ROC-AUC"]
    ]

    st.bar_chart(chart_data,height=400)

    st.divider()

    st.subheader("Selected Model: Random Forest")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", "80.95%")
    col2.metric("Precision", "43.08%")
    col3.metric("Recall", "59.57%")
    col4.metric("F1 Score", "50.00%")

    st.write(
        """
        Random Forest was selected as the final model because it provides
        a balanced performance between identifying employees likely to
        leave and avoiding incorrect predictions.

        The model uses a classification threshold of 0.45, selected
        using validation data before final testing.
        """
    )

    st.warning(
        "This model is a decision-support prototype, not a tool for "
        "making employment decisions. Predictions should be reviewed "
        "carefully and should not be treated as certain outcomes."
    )
elif page == "Business Insights":

    st.title("Business Insights")
    st.write(
        "Key workforce findings and recommendations "
        "based on the IBM HR Analytics dataset."
    )

    st.divider()

    st.subheader("1. Overall Employee Attrition")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Employees", "1,470")
    col2.metric("Employees Who Left", "237")
    col3.metric("Employees Stayed", "1,233")
    col4.metric("Attrition Rate", "16.12%")
    st.subheader("2. Department-wise Findings")

    col1, col2, col3 = st.columns(3)

    col1.metric("Sales Attrition", "20.63%")
    col2.metric("HR Attrition", "19.05%")
    col3.metric("R&D Attrition", "13.84%")

    st.info(
        "Recommendation: HR teams could investigate workload, "
        "management practices and employee satisfaction in the "
        "Sales and Human Resources departments."
    )

    st.divider()

    st.subheader("3. Overtime and Employee Attrition")

    col1, col2 = st.columns(2)

    col1.metric("Attrition with Overtime", "30.53%")
    col2.metric("Attrition without Overtime", "10.44%")

    st.write(
        "Employees working overtime had a substantially higher "
        "observed attrition rate than employees who did not work overtime."
    )

    st.info(
        "Recommendation: Review overtime distribution, workload "
        "and work-life balance across teams."
    )

    st.divider()

    st.subheader("4. Job Satisfaction")

    col1, col2 = st.columns(2)

    col1.metric("Low Job Satisfaction (Level 1)", "22.84%")
    col2.metric("High Job Satisfaction (Level 4)", "11.33%")

    st.info(
        "Recommendation: Conduct employee feedback surveys and "
        "identify opportunities to improve workplace satisfaction."
    )

    st.divider()

    st.subheader("5. Machine Learning Recommendation")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", "80.95%")
    col2.metric("Precision", "43.08%")
    col3.metric("Recall", "59.57%")
    col4.metric("F1 Score", "50.00%")

    st.write(
        "The Random Forest model can help HR teams identify "
        "employees who may be at risk of leaving. These predictions "
        "can support further investigation and retention planning."
    )

    st.warning(
        "These findings show associations in a historical dataset. "
        "They do not establish that any particular factor causes "
        "employee attrition."
    )




st.divider()

st.caption(
    "CareerPulse AI | Employee Attrition Analytics & Prediction | "
    "Built with Python, Machine Learning and Streamlit"
)