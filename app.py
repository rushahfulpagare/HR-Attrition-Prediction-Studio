# # from pathlib import Path

# # app_code = r'''import streamlit as st
# # import pandas as pd
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# # import joblib

# # from sklearn.model_selection import train_test_split
# # from sklearn.pipeline import Pipeline
# # from sklearn.compose import ColumnTransformer
# # from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
# # from sklearn.impute import SimpleImputer
# # from sklearn.linear_model import LogisticRegression
# # from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
# # from sklearn.utils import resample


# # # ============================================================
# # # PAGE CONFIGURATION
# # # ============================================================
# # st.set_page_config(
# #     page_title="AttritionAI | Employee Attrition Predictor",
# #     page_icon="📊",
# #     layout="wide",
# #     initial_sidebar_state="expanded"
# # )


# # # ============================================================
# # # ATTRACTIVE LIGHT THEME + ANIMATIONS
# # # ============================================================
# # st.markdown("""
# # <style>
# # @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

# # html, body, [class*="css"] {
# #     font-family: 'Inter', sans-serif;
# # }

# # .stApp {
# #     background:
# #         radial-gradient(circle at 8% 8%, rgba(37, 99, 235, 0.12), transparent 25%),
# #         radial-gradient(circle at 92% 12%, rgba(6, 182, 212, 0.13), transparent 24%),
# #         radial-gradient(circle at 50% 100%, rgba(124, 58, 237, 0.08), transparent 30%),
# #         #f7faff;
# #     color: #172033;
# # }

# # /* Main content width */
# # .block-container {
# #     max-width: 1450px;
# #     padding-top: 1.4rem;
# #     padding-bottom: 3rem;
# # }

# # /* Hide Streamlit branding */
# # #MainMenu {visibility: hidden;}
# # footer {visibility: hidden;}
# # header {visibility: hidden;}

# # /* Hero */
# # .hero {
# #     position: relative;
# #     overflow: hidden;
# #     padding: 42px 44px;
# #     border-radius: 28px;
# #     background: linear-gradient(135deg, #ffffff 0%, #eef6ff 55%, #eafcff 100%);
# #     border: 1px solid #d9e8ff;
# #     box-shadow: 0 18px 55px rgba(35, 78, 130, 0.12);
# #     animation: heroIn 0.8s ease-out;
# # }

# # .hero:before,
# # .hero:after {
# #     content: "";
# #     position: absolute;
# #     border-radius: 50%;
# #     filter: blur(2px);
# #     animation: floatOrb 7s ease-in-out infinite;
# # }

# # .hero:before {
# #     width: 180px;
# #     height: 180px;
# #     right: -55px;
# #     top: -70px;
# #     background: rgba(37, 99, 235, 0.10);
# # }

# # .hero:after {
# #     width: 130px;
# #     height: 130px;
# #     right: 150px;
# #     bottom: -80px;
# #     background: rgba(6, 182, 212, 0.10);
# #     animation-delay: 1.5s;
# # }

# # .hero-content {
# #     position: relative;
# #     z-index: 2;
# # }

# # .eyebrow {
# #     display: inline-block;
# #     padding: 7px 13px;
# #     border-radius: 999px;
# #     background: #e8f1ff;
# #     color: #1554b8;
# #     font-size: 0.78rem;
# #     font-weight: 800;
# #     letter-spacing: 1.2px;
# #     text-transform: uppercase;
# #     margin-bottom: 15px;
# # }

# # .hero h1 {
# #     font-family: 'Space Grotesk', sans-serif;
# #     color: #102a56;
# #     font-size: clamp(2.1rem, 5vw, 4rem);
# #     line-height: 1.03;
# #     margin: 0;
# #     letter-spacing: -1.8px;
# # }

# # .hero h1 span {
# #     background: linear-gradient(90deg, #2563eb, #0891b2, #7c3aed);
# #     -webkit-background-clip: text;
# #     -webkit-text-fill-color: transparent;
# # }

# # .hero p {
# #     color: #53627a;
# #     font-size: 1.05rem;
# #     max-width: 820px;
# #     margin-top: 17px;
# #     line-height: 1.7;
# # }

# # /* Sidebar */
# # section[data-testid="stSidebar"] {
# #     background: linear-gradient(180deg, #ffffff 0%, #f3f8ff 100%);
# #     border-right: 1px solid #dbe7f5;
# # }

# # section[data-testid="stSidebar"] * {
# #     color: #172033 !important;
# # }

# # .sidebar-title {
# #     font-family: 'Space Grotesk', sans-serif;
# #     font-size: 1.25rem;
# #     font-weight: 800;
# #     color: #12366d !important;
# # }

# # .sidebar-note {
# #     padding: 14px;
# #     border-radius: 16px;
# #     background: #edf6ff;
# #     border: 1px solid #d7eaff;
# #     color: #36506f !important;
# #     font-size: 0.84rem;
# #     line-height: 1.55;
# # }

# # /* Metric cards */
# # .metric-card {
# #     background: rgba(255,255,255,0.92);
# #     border: 1px solid #dbe7f5;
# #     border-radius: 20px;
# #     padding: 21px;
# #     min-height: 125px;
# #     box-shadow: 0 12px 30px rgba(35, 78, 130, 0.08);
# #     transition: all 0.28s ease;
# #     animation: cardIn 0.65s ease both;
# # }

# # .metric-card:hover {
# #     transform: translateY(-6px);
# #     box-shadow: 0 20px 40px rgba(37, 99, 235, 0.13);
# #     border-color: #b8d3ff;
# # }

# # .metric-icon {
# #     font-size: 1.55rem;
# # }

# # .metric-label {
# #     color: #66758c;
# #     font-size: 0.83rem;
# #     font-weight: 700;
# #     margin-top: 7px;
# # }

# # .metric-value {
# #     color: #102a56;
# #     font-family: 'Space Grotesk', sans-serif;
# #     font-size: 1.75rem;
# #     font-weight: 800;
# #     margin-top: 4px;
# # }

# # /* Section headings */
# # .section-title {
# #     font-family: 'Space Grotesk', sans-serif;
# #     color: #102a56;
# #     font-size: 1.55rem;
# #     font-weight: 800;
# #     margin: 25px 0 12px;
# # }

# # .section-subtitle {
# #     color: #66758c;
# #     margin-bottom: 18px;
# # }

# # /* Prediction panel */
# # .prediction-panel {
# #     background: linear-gradient(135deg, #ffffff, #eff8ff);
# #     border: 1px solid #cfe2ff;
# #     border-radius: 26px;
# #     padding: 28px;
# #     box-shadow: 0 18px 50px rgba(35, 78, 130, 0.10);
# # }

# # .prediction-result {
# #     padding: 25px;
# #     border-radius: 22px;
# #     text-align: center;
# #     background: #ffffff;
# #     border: 2px solid #d9e8ff;
# #     animation: resultPulse 0.8s ease-out;
# # }

# # .prediction-result h2 {
# #     font-family: 'Space Grotesk', sans-serif;
# #     color: #102a56;
# #     margin: 4px 0;
# # }

# # .prediction-result p {
# #     color: #66758c;
# # }

# # /* Buttons */
# # .stButton > button {
# #     width: 100%;
# #     border: 0;
# #     border-radius: 14px;
# #     padding: 0.72rem 1rem;
# #     font-weight: 800;
# #     color: white !important;
# #     background: linear-gradient(90deg, #2563eb, #0891b2);
# #     box-shadow: 0 10px 25px rgba(37, 99, 235, 0.20);
# #     transition: all 0.25s ease;
# # }

# # .stButton > button:hover {
# #     transform: translateY(-3px);
# #     box-shadow: 0 16px 30px rgba(37, 99, 235, 0.28);
# # }

# # /* Inputs */
# # div[data-baseweb="input"] > div,
# # div[data-baseweb="select"] > div {
# #     background: #ffffff !important;
# #     border: 1px solid #cddcf0 !important;
# #     border-radius: 12px !important;
# # }

# # label {
# #     color: #334155 !important;
# #     font-weight: 700 !important;
# # }

# # /* Tabs */
# # button[data-baseweb="tab"] {
# #     color: #42536d !important;
# #     font-weight: 700 !important;
# # }

# # button[data-baseweb="tab"][aria-selected="true"] {
# #     color: #1554b8 !important;
# # }

# # /* Dataframe */
# # div[data-testid="stDataFrame"] {
# #     border-radius: 18px;
# #     overflow: hidden;
# #     border: 1px solid #dbe7f5;
# # }

# # /* Info / success / warning */
# # div[data-testid="stAlert"] {
# #     border-radius: 15px;
# # }

# # /* Footer */
# # .footer {
# #     text-align: center;
# #     color: #718096;
# #     padding: 28px 0 8px;
# #     font-size: 0.85rem;
# # }

# # .footer strong {
# #     color: #1554b8;
# # }

# # /* Animations */
# # @keyframes heroIn {
# #     from {opacity: 0; transform: translateY(20px);}
# #     to {opacity: 1; transform: translateY(0);}
# # }

# # @keyframes cardIn {
# #     from {opacity: 0; transform: translateY(16px);}
# #     to {opacity: 1; transform: translateY(0);}
# # }

# # @keyframes floatOrb {
# #     0%, 100% {transform: translate(0, 0);}
# #     50% {transform: translate(-15px, 18px);}
# # }

# # @keyframes resultPulse {
# #     0% {opacity: 0; transform: scale(0.96);}
# #     70% {transform: scale(1.02);}
# #     100% {opacity: 1; transform: scale(1);}
# # }
# # </style>
# # """, unsafe_allow_html=True)


# # # ============================================================
# # # HEADER
# # # ============================================================
# # st.markdown("""
# # <div class="hero">
# #     <div class="hero-content">
# #         <div class="eyebrow">Machine Learning • HR Analytics • Logistic Regression</div>
# #         <h1>Employee <span>AttritionAI</span></h1>
# #         <p>
# #             Explore employee data, understand attrition patterns and predict whether
# #             an employee is likely to leave the organization using your Logistic
# #             Regression pipeline.
# #         </p>
# #     </div>
# # </div>
# # """, unsafe_allow_html=True)


# # # ============================================================
# # # SIDEBAR
# # # ============================================================
# # with st.sidebar:
# #     st.markdown('<div class="sidebar-title">⚡ AttritionAI</div>', unsafe_allow_html=True)
# #     st.markdown("---")

# #     page = st.radio(
# #         "Navigate",
# #         ["🏠 Dashboard", "🔮 Prediction", "📊 Analytics", "🧪 Model Evaluation", "📋 Dataset"]
# #     )

# #     st.markdown("---")
# #     st.markdown("""
# #     <div class="sidebar-note">
# #         <b>Model:</b> Logistic Regression<br>
# #         <b>Target:</b> Employee Attrition<br>
# #         <b>Preprocessing:</b> Scaling + One-Hot Encoding<br>
# #         <b>Balancing:</b> Minority Class Upsampling
# #     </div>
# #     """, unsafe_allow_html=True)


# # # ============================================================
# # # SAME LOGIC FROM NOTEBOOK
# # # ============================================================
# # DATA_FILE = "WA_Fn-UseC_-HR-Employee-Attrition - WA_Fn-UseC_-HR-Employee-Attrition.csv"
# # MODEL_FILE = "attrition_model.joblib"


# # @st.cache_data
# # def load_data():
# #     return pd.read_csv(DATA_FILE)


# # @st.cache_resource
# # def train_model():
# #     df = pd.read_csv(DATA_FILE)

# #     # separate classes
# #     df_majority = df[df["Attrition"] == "No"]
# #     df_minority = df[df["Attrition"] == "Yes"]

# #     # Upsampling
# #     df_minority_upsampled = resample(
# #         df_minority,
# #         replace=True,
# #         n_samples=len(df_majority),
# #         random_state=42
# #     )

# #     df = pd.concat([df_majority, df_minority_upsampled])

# #     # Cleaning
# #     df["Attrition"] = df["Attrition"].astype(str).str.strip().str.capitalize()

# #     y = df["Attrition"].map({"Yes": 1, "No": 0})
# #     x = df.drop(columns=["Attrition"])

# #     drop_cols = ["EmployeeCount", "Over18", "StandardHours", "EmployeeNumber"]

# #     categorical_cols = [
# #         "BusinessTravel",
# #         "Department",
# #         "EducationField",
# #         "JobRole",
# #         "MaritalStatus"
# #     ]

# #     numerical_cols = [
# #         "Age", "DailyRate", "DistanceFromHome", "Education",
# #         "EnvironmentSatisfaction", "HourlyRate", "JobInvolvement",
# #         "JobLevel", "JobSatisfaction", "MonthlyIncome", "MonthlyRate",
# #         "NumCompaniesWorked", "PercentSalaryHike", "PerformanceRating",
# #         "RelationshipSatisfaction", "StockOptionLevel", "TotalWorkingYears",
# #         "TrainingTimesLastYear", "WorkLifeBalance", "YearsAtCompany",
# #         "YearsInCurrentRole", "YearsSinceLastPromotion",
# #         "YearsWithCurrManager"
# #     ]

# #     def binary_cleanup(data):
# #         data = data.copy()
# #         data["Gender"] = data["Gender"].map({"Male": 1, "Female": 0})
# #         data["OverTime"] = data["OverTime"].map({"Yes": 1, "No": 0})
# #         return data.drop(columns=drop_cols)

# #     binary_Transformer = FunctionTransformer(binary_cleanup)

# #     num_pipeline = Pipeline([
# #         ("imputer", SimpleImputer(strategy="median")),
# #         ("scaler", StandardScaler())
# #     ])

# #     cat_pipeline = Pipeline([
# #         ("imputer", SimpleImputer(strategy="most_frequent")),
# #         ("encoder", OneHotEncoder(drop="first", handle_unknown="ignore"))
# #     ])

# #     preprocessor = ColumnTransformer([
# #         ("num", num_pipeline, numerical_cols),
# #         ("cat", cat_pipeline, categorical_cols)
# #     ], remainder="passthrough")

# #     full_pipeline = Pipeline([
# #         ("cleanup", binary_Transformer),
# #         ("preprocessing", preprocessor),
# #         ("model", LogisticRegression())
# #     ])

# #     X_train, x_test, y_train, y_test = train_test_split(
# #         x, y, test_size=0.2, random_state=42
# #     )

# #     full_pipeline.fit(X_train, y_train)

# #     y_train_pred = full_pipeline.predict(X_train)
# #     y_pred = full_pipeline.predict(x_test)

# #     return df, full_pipeline, X_train, x_test, y_train, y_test, y_train_pred, y_pred


# # # ============================================================
# # # LOAD / TRAIN
# # # ============================================================
# # try:
# #     original_df = load_data()
# #     (
# #         df,
# #         full_pipeline,
# #         X_train,
# #         x_test,
# #         y_train,
# #         y_test,
# #         y_train_pred,
# #         y_pred
# #     ) = train_model()
# # except FileNotFoundError:
# #     st.error(
# #         f"CSV file not found. Put '{DATA_FILE}' in the same folder as app.py."
# #     )
# #     st.stop()


# # # ============================================================
# # # METRICS
# # # ============================================================
# # accuracy = accuracy_score(y_test, y_pred)
# # cm = confusion_matrix(y_test, y_pred)
# # report = classification_report(y_test, y_pred, output_dict=True)


# # # ============================================================
# # # DASHBOARD
# # # ============================================================
# # if page == "🏠 Dashboard":

# #     st.markdown('<div class="section-title">📈 Model at a Glance</div>', unsafe_allow_html=True)
# #     st.markdown(
# #         '<div class="section-subtitle">A quick overview of the employee attrition prediction system.</div>',
# #         unsafe_allow_html=True
# #     )

# #     c1, c2, c3, c4 = st.columns(4)

# #     with c1:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">👥</div>
# #             <div class="metric-label">Original Employees</div>
# #             <div class="metric-value">{len(original_df):,}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c2:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">⚖️</div>
# #             <div class="metric-label">Balanced Dataset</div>
# #             <div class="metric-value">{len(df):,}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c3:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🎯</div>
# #             <div class="metric-label">Test Accuracy</div>
# #             <div class="metric-value">{accuracy:.1%}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c4:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🧩</div>
# #             <div class="metric-label">Features</div>
# #             <div class="metric-value">{original_df.shape[1] - 1}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     st.markdown('<div class="section-title">🔎 Attrition Overview</div>', unsafe_allow_html=True)

# #     col1, col2 = st.columns([1.15, 1])

# #     with col1:
# #         fig, ax = plt.subplots(figsize=(8, 4.6))
# #         sns.countplot(x="Attrition", data=original_df, ax=ax)
# #         ax.set_title("Original Attrition Distribution", fontsize=15, fontweight="bold")
# #         ax.set_xlabel("Attrition")
# #         ax.set_ylabel("Employees")
# #         ax.grid(axis="y", alpha=0.15)
# #         st.pyplot(fig, use_container_width=True)
# #         plt.close(fig)

# #     with col2:
# #         attrition_counts = original_df["Attrition"].value_counts()
# #         st.markdown("""
# #         <div class="prediction-panel">
# #             <h3 style="color:#102a56;">💡 What the model does</h3>
# #             <p style="color:#53627a;line-height:1.7;">
# #                 The notebook's workflow first balances the Attrition classes through
# #                 upsampling, then cleans binary features, scales numerical variables,
# #                 encodes categorical variables and trains Logistic Regression.
# #             </p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.write("")
# #         st.dataframe(
# #             attrition_counts.rename("Employees").to_frame(),
# #             use_container_width=True
# #         )


# # # ============================================================
# # # PREDICTION
# # # ============================================================
# # elif page == "🔮 Prediction":

# #     st.markdown('<div class="section-title">🔮 Employee Attrition Predictor</div>', unsafe_allow_html=True)
# #     st.markdown(
# #         '<div class="section-subtitle">Enter employee information and run the same trained Logistic Regression pipeline.</div>',
# #         unsafe_allow_html=True
# #     )

# #     # Same sample values as notebook
# #     sample_values = {
# #         "Age": 35,
# #         "DailyRate": 800,
# #         "DistanceFromHome": 10,
# #         "Education": 3,
# #         "EnvironmentSatisfaction": 3,
# #         "Gender": "Male",
# #         "HourlyRate": 60,
# #         "JobInvolvement": 3,
# #         "JobLevel": 2,
# #         "JobSatisfaction": 3,
# #         "MonthlyIncome": 5000,
# #         "MonthlyRate": 15000,
# #         "NumCompaniesWorked": 2,
# #         "OverTime": "Yes",
# #         "PercentSalaryHike": 15,
# #         "PerformanceRating": 3,
# #         "RelationshipSatisfaction": 3,
# #         "StockOptionLevel": 1,
# #         "TotalWorkingYears": 8,
# #         "TrainingTimesLastYear": 3,
# #         "WorkLifeBalance": 3,
# #         "YearsAtCompany": 4,
# #         "YearsInCurrentRole": 2,
# #         "YearsSinceLastPromotion": 1,
# #         "YearsWithCurrManager": 2,
# #         "BusinessTravel": "Travel_Rarely",
# #         "Department": "Research & Development",
# #         "EducationField": "Life Sciences",
# #         "JobRole": "Research Scientist",
# #         "MaritalStatus": "Single",
# #         "EmployeeCount": 1,
# #         "Over18": "Y",
# #         "StandardHours": 80,
# #         "EmployeeNumber": 12345
# #     }

# #     with st.form("prediction_form"):

# #         st.markdown("### 👤 Personal & Work Profile")

# #         c1, c2, c3 = st.columns(3)

# #         with c1:
# #             age = st.number_input("Age", 18, 60, sample_values["Age"])
# #             gender = st.selectbox("Gender", ["Male", "Female"], index=0)
# #             marital = st.selectbox(
# #                 "Marital Status",
# #                 ["Single", "Married", "Divorced"],
# #                 index=0
# #             )
# #             business_travel = st.selectbox(
# #                 "Business Travel",
# #                 ["Travel_Rarely", "Travel_Frequently", "Non-Travel"],
# #                 index=0
# #             )

# #         with c2:
# #             department = st.selectbox(
# #                 "Department",
# #                 sorted(original_df["Department"].dropna().unique()),
# #                 index=list(sorted(original_df["Department"].dropna().unique())).index(
# #                     sample_values["Department"]
# #                 )
# #             )
# #             job_role = st.selectbox(
# #                 "Job Role",
# #                 sorted(original_df["JobRole"].dropna().unique()),
# #                 index=list(sorted(original_df["JobRole"].dropna().unique())).index(
# #                     sample_values["JobRole"]
# #                 )
# #             )
# #             education_field = st.selectbox(
# #                 "Education Field",
# #                 sorted(original_df["EducationField"].dropna().unique()),
# #                 index=list(sorted(original_df["EducationField"].dropna().unique())).index(
# #                     sample_values["EducationField"]
# #                 )
# #             )
# #             overtime = st.selectbox("OverTime", ["Yes", "No"], index=0)

# #         with c3:
# #             education = st.slider("Education", 1, 5, sample_values["Education"])
# #             environment = st.slider(
# #                 "Environment Satisfaction", 1, 4,
# #                 sample_values["EnvironmentSatisfaction"]
# #             )
# #             involvement = st.slider(
# #                 "Job Involvement", 1, 4,
# #                 sample_values["JobInvolvement"]
# #             )
# #             satisfaction = st.slider(
# #                 "Job Satisfaction", 1, 4,
# #                 sample_values["JobSatisfaction"]
# #             )

# #         st.markdown("### 💼 Compensation & Experience")

# #         c1, c2, c3, c4 = st.columns(4)

# #         with c1:
# #             daily_rate = st.number_input("Daily Rate", 102, 1499, sample_values["DailyRate"])
# #             hourly_rate = st.number_input("Hourly Rate", 30, 100, sample_values["HourlyRate"])

# #         with c2:
# #             monthly_income = st.number_input(
# #                 "Monthly Income", 1000, 20000, sample_values["MonthlyIncome"]
# #             )
# #             monthly_rate = st.number_input(
# #                 "Monthly Rate", 2000, 30000, sample_values["MonthlyRate"]
# #             )

# #         with c3:
# #             job_level = st.slider("Job Level", 1, 5, sample_values["JobLevel"])
# #             companies = st.slider(
# #                 "Number of Companies Worked", 0, 10,
# #                 sample_values["NumCompaniesWorked"]
# #             )
# #             total_years = st.slider(
# #                 "Total Working Years", 0, 40,
# #                 sample_values["TotalWorkingYears"]
# #             )

# #         with c4:
# #             years_company = st.slider(
# #                 "Years At Company", 0, 40,
# #                 sample_values["YearsAtCompany"]
# #             )
# #             years_role = st.slider(
# #                 "Years In Current Role", 0, 18,
# #                 sample_values["YearsInCurrentRole"]
# #             )
# #             years_promotion = st.slider(
# #                 "Years Since Last Promotion", 0, 15,
# #                 sample_values["YearsSinceLastPromotion"]
# #             )
# #             years_manager = st.slider(
# #                 "Years With Current Manager", 0, 17,
# #                 sample_values["YearsWithCurrManager"]
# #             )

# #         st.markdown("### 📊 Additional Employee Factors")

# #         c1, c2, c3, c4 = st.columns(4)

# #         with c1:
# #             distance = st.slider(
# #                 "Distance From Home", 1, 29,
# #                 sample_values["DistanceFromHome"]
# #             )
# #             salary_hike = st.slider(
# #                 "Percent Salary Hike", 11, 25,
# #                 sample_values["PercentSalaryHike"]
# #             )

# #         with c2:
# #             performance = st.slider(
# #                 "Performance Rating", 1, 4,
# #                 sample_values["PerformanceRating"]
# #             )
# #             relationship = st.slider(
# #                 "Relationship Satisfaction", 1, 4,
# #                 sample_values["RelationshipSatisfaction"]
# #             )

# #         with c3:
# #             stock = st.slider(
# #                 "Stock Option Level", 0, 3,
# #                 sample_values["StockOptionLevel"]
# #             )
# #             training = st.slider(
# #                 "Training Times Last Year", 0, 6,
# #                 sample_values["TrainingTimesLastYear"]
# #             )

# #         with c4:
# #             worklife = st.slider(
# #                 "Work Life Balance", 1, 4,
# #                 sample_values["WorkLifeBalance"]
# #             )

# #         submitted = st.form_submit_button("🚀 Predict Employee Attrition")

# #     if submitted:

# #         sample = pd.DataFrame([{
# #             "Age": age,
# #             "DailyRate": daily_rate,
# #             "DistanceFromHome": distance,
# #             "Education": education,
# #             "EnvironmentSatisfaction": environment,
# #             "Gender": gender,
# #             "HourlyRate": hourly_rate,
# #             "JobInvolvement": involvement,
# #             "JobLevel": job_level,
# #             "JobSatisfaction": satisfaction,
# #             "MonthlyIncome": monthly_income,
# #             "MonthlyRate": monthly_rate,
# #             "NumCompaniesWorked": companies,
# #             "OverTime": overtime,
# #             "PercentSalaryHike": salary_hike,
# #             "PerformanceRating": performance,
# #             "RelationshipSatisfaction": relationship,
# #             "StockOptionLevel": stock,
# #             "TotalWorkingYears": total_years,
# #             "TrainingTimesLastYear": training,
# #             "WorkLifeBalance": worklife,
# #             "YearsAtCompany": years_company,
# #             "YearsInCurrentRole": years_role,
# #             "YearsSinceLastPromotion": years_promotion,
# #             "YearsWithCurrManager": years_manager,
# #             "BusinessTravel": business_travel,
# #             "Department": department,
# #             "EducationField": education_field,
# #             "JobRole": job_role,
# #             "MaritalStatus": marital,
# #             "EmployeeCount": 1,
# #             "Over18": "Y",
# #             "StandardHours": 80,
# #             "EmployeeNumber": 12345
# #         }])

# #         prediction = full_pipeline.predict(sample)[0]
# #         label = "Yes (Will Leave)" if prediction == 1 else "No (Will Stay)"

# #         probability = None
# #         if hasattr(full_pipeline, "predict_proba"):
# #             probability = full_pipeline.predict_proba(sample)[0][1]

# #         st.markdown("---")
# #         st.markdown('<div class="prediction-panel">', unsafe_allow_html=True)

# #         if prediction == 1:
# #             st.markdown("""
# #             <div class="prediction-result">
# #                 <div style="font-size:3rem;">⚠️</div>
# #                 <h2>High Attrition Risk</h2>
# #                 <p>The model predicts: <b>Yes (Will Leave)</b></p>
# #             </div>
# #             """, unsafe_allow_html=True)
# #         else:
# #             st.markdown("""
# #             <div class="prediction-result">
# #                 <div style="font-size:3rem;">🛡️</div>
# #                 <h2>Low Attrition Risk</h2>
# #                 <p>The model predicts: <b>No (Will Stay)</b></p>
# #             </div>
# #             """, unsafe_allow_html=True)

# #         if probability is not None:
# #             st.write("")
# #             st.progress(float(probability), text=f"Predicted probability of attrition: {probability:.1%}")

# #         st.markdown("</div>", unsafe_allow_html=True)


# # # ============================================================
# # # ANALYTICS
# # # ============================================================
# # elif page == "📊 Analytics":

# #     st.markdown('<div class="section-title">📊 Employee Analytics</div>', unsafe_allow_html=True)
# #     st.markdown(
# #         '<div class="section-subtitle">Explore distributions and employee characteristics from the original dataset.</div>',
# #         unsafe_allow_html=True
# #     )

# #     tab1, tab2, tab3 = st.tabs(["🎯 Attrition", "🏢 Department", "✈️ Business Travel"])

# #     with tab1:
# #         fig, ax = plt.subplots(figsize=(9, 5))
# #         sns.countplot(x="Attrition", data=original_df, ax=ax)
# #         ax.set_title("Attrition Distribution", fontsize=16, fontweight="bold")
# #         ax.set_xlabel("Attrition")
# #         ax.set_ylabel("Employee Count")
# #         ax.grid(axis="y", alpha=0.15)
# #         st.pyplot(fig, use_container_width=True)
# #         plt.close(fig)

# #     with tab2:
# #         department_counts = original_df["Department"].value_counts()
# #         fig, ax = plt.subplots(figsize=(9, 5))
# #         department_counts.plot(kind="bar", ax=ax)
# #         ax.set_title("Employees by Department", fontsize=16, fontweight="bold")
# #         ax.set_xlabel("Department")
# #         ax.set_ylabel("Employee Count")
# #         ax.tick_params(axis="x", rotation=0)
# #         ax.grid(axis="y", alpha=0.15)
# #         st.pyplot(fig, use_container_width=True)
# #         plt.close(fig)

# #     with tab3:
# #         travel_counts = original_df["BusinessTravel"].value_counts()
# #         fig, ax = plt.subplots(figsize=(9, 5))
# #         travel_counts.plot(kind="bar", ax=ax)
# #         ax.set_title("Business Travel Distribution", fontsize=16, fontweight="bold")
# #         ax.set_xlabel("Business Travel")
# #         ax.set_ylabel("Employee Count")
# #         ax.tick_params(axis="x", rotation=0)
# #         ax.grid(axis="y", alpha=0.15)
# #         st.pyplot(fig, use_container_width=True)
# #         plt.close(fig)


# # # ============================================================
# # # MODEL EVALUATION
# # # ============================================================
# # elif page == "🧪 Model Evaluation":

# #     st.markdown('<div class="section-title">🧪 Model Evaluation</div>', unsafe_allow_html=True)
# #     st.markdown(
# #         '<div class="section-subtitle">Performance metrics generated from the same train/test workflow.</div>',
# #         unsafe_allow_html=True
# #     )

# #     c1, c2, c3, c4 = st.columns(4)

# #     with c1:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🎯</div>
# #             <div class="metric-label">Accuracy</div>
# #             <div class="metric-value">{accuracy:.2%}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c2:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🔍</div>
# #             <div class="metric-label">Precision</div>
# #             <div class="metric-value">{report["1"]["precision"]:.2%}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c3:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">📡</div>
# #             <div class="metric-label">Recall</div>
# #             <div class="metric-value">{report["1"]["recall"]:.2%}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c4:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">⭐</div>
# #             <div class="metric-label">F1 Score</div>
# #             <div class="metric-value">{report["1"]["f1-score"]:.2%}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     st.markdown('<div class="section-title">Confusion Matrix</div>', unsafe_allow_html=True)

# #     cm_col1, cm_col2 = st.columns([1, 1.2])

# #     with cm_col1:
# #         fig, ax = plt.subplots(figsize=(6, 5))
# #         sns.heatmap(
# #             cm,
# #             annot=True,
# #             fmt="d",
# #             cmap="Blues",
# #             cbar=False,
# #             xticklabels=["No", "Yes"],
# #             yticklabels=["No", "Yes"],
# #             ax=ax
# #         )
# #         ax.set_xlabel("Predicted")
# #         ax.set_ylabel("Actual")
# #         ax.set_title("Confusion Matrix", fontsize=15, fontweight="bold")
# #         st.pyplot(fig, use_container_width=True)
# #         plt.close(fig)

# #     with cm_col2:
# #         st.dataframe(
# #             pd.DataFrame(
# #                 classification_report(
# #                     y_test,
# #                     y_pred,
# #                     target_names=["No", "Yes"],
# #                     output_dict=True
# #                 )
# #             ).T.round(3),
# #             use_container_width=True
# #         )


# # # ============================================================
# # # DATASET
# # # ============================================================
# # elif page == "📋 Dataset":

# #     st.markdown('<div class="section-title">📋 Dataset Explorer</div>', unsafe_allow_html=True)
# #     st.markdown(
# #         '<div class="section-subtitle">Inspect the original HR employee attrition dataset used by the workflow.</div>',
# #         unsafe_allow_html=True
# #     )

# #     c1, c2, c3 = st.columns(3)

# #     with c1:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🧾</div>
# #             <div class="metric-label">Rows</div>
# #             <div class="metric-value">{original_df.shape[0]:,}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c2:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🧱</div>
# #             <div class="metric-label">Columns</div>
# #             <div class="metric-value">{original_df.shape[1]}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     with c3:
# #         st.markdown(f"""
# #         <div class="metric-card">
# #             <div class="metric-icon">🧹</div>
# #             <div class="metric-label">Duplicate Rows</div>
# #             <div class="metric-value">{original_df.duplicated().sum()}</div>
# #         </div>
# #         """, unsafe_allow_html=True)

# #     st.markdown("")
# #     st.dataframe(original_df, use_container_width=True, height=520)

# #     with st.expander("🔎 Dataset Summary"):
# #         st.dataframe(original_df.describe(), use_container_width=True)

# #     with st.expander("🧩 Missing Values"):
# #         missing = original_df.isnull().sum().rename("Missing Values").to_frame()
# #         st.dataframe(missing, use_container_width=True)


# # # ============================================================
# # # FOOTER
# # # ============================================================
# # st.markdown("""
# # <div class="footer">
# #     Built with <strong>Streamlit</strong> • Logistic Regression • Scikit-learn • Pandas
# #     <br>
# #     Employee Attrition Analytics Dashboard
# # </div>
# # """, unsafe_allow_html=True)
# # '''

# # out = Path("/mnt/data/app.py")
# # out.write_text(app_code, encoding="utf-8")
# # print(f"Created: {out}")
# # print(f"Size: {out.stat().st_size:,} bytes")

# # app.py

# import os
# import glob
# import warnings

# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# import streamlit as st

# from sklearn.model_selection import train_test_split
# from sklearn.pipeline import Pipeline
# from sklearn.compose import ColumnTransformer
# from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
# from sklearn.impute import SimpleImputer
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import (
#     classification_report,
#     confusion_matrix,
#     accuracy_score,
# )

# warnings.filterwarnings("ignore")


# # ============================================================
# # PAGE CONFIGURATION
# # ============================================================

# st.set_page_config(
#     page_title="Logistic Regression Prediction Studio",
#     page_icon="📊",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )


# # ============================================================
# # PREMIUM LIGHT-THEME CSS
# # ============================================================

# st.markdown(
#     """
#     <style>

#     /* -------------------------------------------------------
#        GLOBAL
#     ------------------------------------------------------- */

#     .stApp {
#         background:
#             radial-gradient(circle at 5% 5%, rgba(79, 70, 229, 0.07), transparent 25%),
#             radial-gradient(circle at 95% 10%, rgba(6, 182, 212, 0.08), transparent 25%),
#             linear-gradient(135deg, #F8FAFF 0%, #F6F9FF 45%, #FFFFFF 100%);
#         color: #172033;
#     }

#     .main .block-container {
#         max-width: 1450px;
#         padding-top: 2rem;
#         padding-bottom: 3rem;
#     }

#     * {
#         font-family:
#             Inter,
#             -apple-system,
#             BlinkMacSystemFont,
#             "Segoe UI",
#             sans-serif;
#     }

#     /* -------------------------------------------------------
#        SIDEBAR
#     ------------------------------------------------------- */

#     section[data-testid="stSidebar"] {
#         background:
#             linear-gradient(180deg, #FFFFFF 0%, #F7FAFF 100%);
#         border-right: 1px solid #DCE5F3;
#     }

#     section[data-testid="stSidebar"] > div {
#         padding-top: 1.5rem;
#     }

#     .sidebar-brand {
#         padding: 1.2rem;
#         border-radius: 20px;
#         background: linear-gradient(
#             135deg,
#             rgba(79, 70, 229, 0.10),
#             rgba(6, 182, 212, 0.10)
#         );
#         border: 1px solid #DCE5F3;
#         margin-bottom: 1.5rem;
#     }

#     .sidebar-brand-title {
#         font-size: 1.25rem;
#         font-weight: 800;
#         color: #172033;
#         margin-bottom: 0.3rem;
#     }

#     .sidebar-brand-subtitle {
#         font-size: 0.82rem;
#         color: #52627A;
#         line-height: 1.5;
#     }

#     .sidebar-section {
#         margin-top: 1.5rem;
#         margin-bottom: 0.6rem;
#         font-size: 0.72rem;
#         font-weight: 800;
#         color: #687892;
#         letter-spacing: 0.12em;
#         text-transform: uppercase;
#     }

#     .sidebar-info {
#         background: #FFFFFF;
#         border: 1px solid #DCE5F3;
#         border-radius: 14px;
#         padding: 0.8rem 0.95rem;
#         margin-bottom: 0.65rem;
#         box-shadow: 0 5px 18px rgba(42, 66, 110, 0.05);
#     }

#     .sidebar-label {
#         color: #72809A;
#         font-size: 0.72rem;
#         margin-bottom: 0.15rem;
#     }

#     .sidebar-value {
#         color: #172033;
#         font-weight: 700;
#         font-size: 0.9rem;
#     }

#     /* -------------------------------------------------------
#        HERO
#     ------------------------------------------------------- */

#     .hero {
#         position: relative;
#         overflow: hidden;
#         padding: 2.5rem 2.7rem;
#         margin-bottom: 1.7rem;
#         border-radius: 28px;
#         background:
#             linear-gradient(
#                 135deg,
#                 #FFFFFF 0%,
#                 #F4F7FF 50%,
#                 #F0FCFF 100%
#             );
#         border: 1px solid #D8E3F3;
#         box-shadow:
#             0 20px 60px rgba(55, 76, 125, 0.10),
#             0 5px 20px rgba(55, 76, 125, 0.05);
#         animation: fadeUp 0.7s ease-out;
#     }

#     .hero::before {
#         content: "";
#         position: absolute;
#         width: 230px;
#         height: 230px;
#         right: -70px;
#         top: -100px;
#         border-radius: 50%;
#         background: rgba(79, 70, 229, 0.10);
#         filter: blur(5px);
#     }

#     .hero::after {
#         content: "";
#         position: absolute;
#         width: 180px;
#         height: 180px;
#         right: 150px;
#         bottom: -130px;
#         border-radius: 50%;
#         background: rgba(6, 182, 212, 0.10);
#     }

#     .hero-badge {
#         display: inline-flex;
#         align-items: center;
#         gap: 7px;
#         padding: 0.45rem 0.85rem;
#         margin-bottom: 1rem;
#         border-radius: 999px;
#         background: #EEF2FF;
#         border: 1px solid #D8DEFF;
#         color: #4338CA;
#         font-size: 0.76rem;
#         font-weight: 800;
#         letter-spacing: 0.04em;
#     }

#     .hero-title {
#         position: relative;
#         z-index: 2;
#         margin: 0;
#         font-size: clamp(2rem, 4vw, 3.6rem);
#         line-height: 1.05;
#         font-weight: 900;
#         letter-spacing: -0.045em;
#         background: linear-gradient(
#             90deg,
#             #312E81,
#             #4F46E5,
#             #0891B2,
#             #7C3AED
#         );
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         background-clip: text;
#     }

#     .hero-subtitle {
#         position: relative;
#         z-index: 2;
#         max-width: 780px;
#         margin-top: 1rem;
#         margin-bottom: 0;
#         color: #53627A;
#         font-size: 1.02rem;
#         line-height: 1.7;
#     }

#     /* -------------------------------------------------------
#        SECTION HEADERS
#     ------------------------------------------------------- */

#     .section-header {
#         margin: 2rem 0 1rem 0;
#         animation: fadeUp 0.5s ease-out;
#     }

#     .section-title {
#         color: #172033;
#         font-size: 1.45rem;
#         font-weight: 850;
#         letter-spacing: -0.025em;
#         margin-bottom: 0.25rem;
#     }

#     .section-subtitle {
#         color: #65748C;
#         font-size: 0.88rem;
#         line-height: 1.5;
#     }

#     /* -------------------------------------------------------
#        CARDS
#     ------------------------------------------------------- */

#     .glass-card {
#         background: rgba(255, 255, 255, 0.92);
#         border: 1px solid #DCE5F3;
#         border-radius: 20px;
#         padding: 1.35rem;
#         box-shadow:
#             0 10px 30px rgba(41, 61, 102, 0.06),
#             0 2px 8px rgba(41, 61, 102, 0.03);
#         transition:
#             transform 0.25s ease,
#             box-shadow 0.25s ease,
#             border-color 0.25s ease;
#         animation: fadeUp 0.55s ease-out;
#     }

#     .glass-card:hover {
#         transform: translateY(-3px);
#         border-color: #BFCBEB;
#         box-shadow:
#             0 18px 38px rgba(41, 61, 102, 0.10),
#             0 4px 12px rgba(41, 61, 102, 0.05);
#     }

#     .info-card {
#         background: #FFFFFF;
#         border: 1px solid #DCE5F3;
#         border-radius: 18px;
#         padding: 1.2rem;
#         height: 100%;
#         box-shadow: 0 8px 25px rgba(41, 61, 102, 0.055);
#     }

#     .info-icon {
#         font-size: 1.55rem;
#         margin-bottom: 0.6rem;
#     }

#     .info-title {
#         color: #172033;
#         font-weight: 800;
#         font-size: 0.98rem;
#         margin-bottom: 0.35rem;
#     }

#     .info-text {
#         color: #66758D;
#         font-size: 0.82rem;
#         line-height: 1.55;
#     }

#     /* -------------------------------------------------------
#        METRICS
#     ------------------------------------------------------- */

#     div[data-testid="stMetric"] {
#         background: #FFFFFF;
#         border: 1px solid #DCE5F3;
#         border-radius: 18px;
#         padding: 1.1rem 1.2rem;
#         box-shadow: 0 8px 25px rgba(41, 61, 102, 0.055);
#         transition: transform 0.25s ease, box-shadow 0.25s ease;
#     }

#     div[data-testid="stMetric"]:hover {
#         transform: translateY(-3px);
#         box-shadow: 0 14px 32px rgba(41, 61, 102, 0.10);
#     }

#     div[data-testid="stMetricLabel"] {
#         color: #65748C !important;
#         font-weight: 700 !important;
#     }

#     div[data-testid="stMetricValue"] {
#         color: #172033 !important;
#         font-weight: 850 !important;
#     }

#     /* -------------------------------------------------------
#        INPUTS
#     ------------------------------------------------------- */

#     label {
#         color: #34415A !important;
#         font-weight: 700 !important;
#     }

#     div[data-baseweb="input"],
#     div[data-baseweb="select"] > div,
#     div[data-baseweb="textarea"] {
#         background-color: #FFFFFF !important;
#         border-color: #CAD6E8 !important;
#         border-radius: 12px !important;
#     }

#     div[data-baseweb="input"]:focus-within,
#     div[data-baseweb="select"] > div:focus-within {
#         border-color: #6366F1 !important;
#         box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.10) !important;
#     }

#     input,
#     textarea {
#         color: #172033 !important;
#         background-color: #FFFFFF !important;
#     }

#     /* -------------------------------------------------------
#        BUTTONS
#     ------------------------------------------------------- */

#     .stButton > button {
#         width: 100%;
#         min-height: 48px;
#         border: 0;
#         border-radius: 13px;
#         color: #FFFFFF;
#         background: linear-gradient(135deg, #4F46E5, #6366F1, #0891B2);
#         font-size: 0.95rem;
#         font-weight: 800;
#         box-shadow: 0 10px 24px rgba(79, 70, 229, 0.22);
#         transition:
#             transform 0.2s ease,
#             box-shadow 0.2s ease,
#             filter 0.2s ease;
#     }

#     .stButton > button:hover {
#         transform: translateY(-2px);
#         box-shadow: 0 15px 30px rgba(79, 70, 229, 0.28);
#         filter: brightness(1.04);
#     }

#     .stButton > button:active {
#         transform: translateY(0);
#     }

#     /* -------------------------------------------------------
#        TABS
#     ------------------------------------------------------- */

#     button[data-baseweb="tab"] {
#         color: #687892 !important;
#         font-weight: 750 !important;
#         border-radius: 10px !important;
#     }

#     button[data-baseweb="tab"][aria-selected="true"] {
#         color: #4338CA !important;
#     }

#     div[data-baseweb="tab-highlight"] {
#         background-color: #4F46E5 !important;
#     }

#     /* -------------------------------------------------------
#        DATAFRAME
#     ------------------------------------------------------- */

#     div[data-testid="stDataFrame"] {
#         border: 1px solid #DCE5F3;
#         border-radius: 15px;
#         overflow: hidden;
#     }

#     /* -------------------------------------------------------
#        ALERTS
#     ------------------------------------------------------- */

#     div[data-testid="stAlert"] {
#         border-radius: 14px;
#     }

#     /* -------------------------------------------------------
#        RESULT CARD
#     ------------------------------------------------------- */

#     .prediction-result {
#         position: relative;
#         overflow: hidden;
#         padding: 2rem;
#         margin-top: 1rem;
#         border-radius: 24px;
#         background:
#             linear-gradient(
#                 135deg,
#                 #FFFFFF,
#                 #F5F7FF,
#                 #F0FCFF
#             );
#         border: 1px solid #C9D7EF;
#         box-shadow:
#             0 20px 45px rgba(41, 61, 102, 0.10),
#             0 4px 14px rgba(41, 61, 102, 0.04);
#         animation: resultReveal 0.6s ease-out;
#     }

#     .prediction-result::after {
#         content: "";
#         position: absolute;
#         width: 220px;
#         height: 220px;
#         right: -90px;
#         top: -100px;
#         border-radius: 50%;
#         background: rgba(99, 102, 241, 0.08);
#     }

#     .prediction-label {
#         color: #687892;
#         font-size: 0.78rem;
#         text-transform: uppercase;
#         letter-spacing: 0.12em;
#         font-weight: 850;
#     }

#     .prediction-value {
#         color: #172033;
#         font-size: clamp(2rem, 4vw, 3.2rem);
#         font-weight: 900;
#         margin: 0.35rem 0;
#         letter-spacing: -0.04em;
#     }

#     .prediction-description {
#         color: #53627A;
#         font-size: 0.92rem;
#     }

#     /* -------------------------------------------------------
#        FOOTER
#     ------------------------------------------------------- */

#     .footer {
#         margin-top: 3rem;
#         padding-top: 1.2rem;
#         border-top: 1px solid #DCE5F3;
#         text-align: center;
#         color: #7A879B;
#         font-size: 0.78rem;
#     }

#     /* -------------------------------------------------------
#        ANIMATIONS
#     ------------------------------------------------------- */

#     @keyframes fadeUp {
#         from {
#             opacity: 0;
#             transform: translateY(12px);
#         }

#         to {
#             opacity: 1;
#             transform: translateY(0);
#         }
#     }

#     @keyframes resultReveal {
#         from {
#             opacity: 0;
#             transform: translateY(20px) scale(0.98);
#         }

#         to {
#             opacity: 1;
#             transform: translateY(0) scale(1);
#         }
#     }

#     /* -------------------------------------------------------
#        RESPONSIVE
#     ------------------------------------------------------- */

#     @media (max-width: 768px) {

#         .main .block-container {
#             padding: 1rem;
#         }

#         .hero {
#             padding: 1.7rem;
#             border-radius: 22px;
#         }

#         .hero-title {
#             font-size: 2rem;
#         }

#         .hero-subtitle {
#             font-size: 0.9rem;
#         }

#         .glass-card {
#             padding: 1rem;
#         }

#     }

#     </style>
#     """,
#     unsafe_allow_html=True,
# )


# # ============================================================
# # ORIGINAL NOTEBOOK DATA / MODEL LOGIC
# # ============================================================

# DATASET_PATTERN = "WA_Fn-UseC_-HR-Employee-Attrition*.csv"


# def find_dataset():
#     """
#     Locate the same dataset used by the notebook.
#     No synthetic or replacement dataset is created.
#     """
#     candidates = glob.glob(DATASET_PATTERN)

#     if not candidates:
#         candidates = glob.glob(
#             os.path.join(".", DATASET_PATTERN)
#         )

#     if candidates:
#         return candidates[0]

#     return None


# @st.cache_data(show_spinner=False)
# def load_original_dataset(dataset_path):
#     # Original notebook:
#     # df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition - WA_Fn-UseC_-HR-Employee-Attrition.csv")
#     return pd.read_csv(dataset_path)


# def binary_cleanup(data):
#     """
#     EXACT binary cleanup logic from the notebook.
#     """
#     data = data.copy()
#     data["Gender"] = data["Gender"].map({"Male": 1, "Female": 0})
#     data["OverTime"] = data["OverTime"].map({"Yes": 1, "No": 0})
#     return data.drop(columns=drop_cols)


# # ============================================================
# # EXACT NOTEBOOK FEATURE DEFINITIONS
# # ============================================================

# drop_cols = [
#     "EmployeeCount",
#     "Over18",
#     "StandardHours",
#     "EmployeeNumber",
# ]

# categorical_cols = [
#     "BusinessTravel",
#     "Department",
#     "EducationField",
#     "JobRole",
#     "MaritalStatus",
# ]

# numerical_cols = [
#     "Age",
#     "DailyRate",
#     "DistanceFromHome",
#     "Education",
#     "EnvironmentSatisfaction",
#     "HourlyRate",
#     "JobInvolvement",
#     "JobLevel",
#     "JobSatisfaction",
#     "MonthlyIncome",
#     "MonthlyRate",
#     "NumCompaniesWorked",
#     "PercentSalaryHike",
#     "PerformanceRating",
#     "RelationshipSatisfaction",
#     "StockOptionLevel",
#     "TotalWorkingYears",
#     "TrainingTimesLastYear",
#     "WorkLifeBalance",
#     "YearsAtCompany",
#     "YearsInCurrentRole",
#     "YearsSinceLastPromotion",
#     "YearsWithCurrManager",
# ]


# # ============================================================
# # EXACT NOTEBOOK PIPELINES
# # ============================================================

# binary_Transformer = FunctionTransformer(binary_cleanup)


# num_pipeline = Pipeline(
#     [
#         ("imputer", SimpleImputer(strategy="median")),
#         ("scaler", StandardScaler()),
#     ]
# )


# cat_pipeline = Pipeline(
#     [
#         ("imputer", SimpleImputer(strategy="most_frequent")),
#         ("encoder", OneHotEncoder(drop="first")),
#     ]
# )


# preprocessor = ColumnTransformer(
#     [
#         ("num", num_pipeline, numerical_cols),
#         ("cat", cat_pipeline, categorical_cols),
#     ],
#     remainder="passthrough",
# )


# full_pipeline = Pipeline(
#     [
#         ("cleanup", binary_Transformer),
#         ("preprocessing", preprocessor),
#         ("model", LogisticRegression()),
#     ]
# )


# # ============================================================
# # TRAINING FUNCTION
# # EXACT NOTEBOOK WORKFLOW PRESERVED
# # ============================================================

# @st.cache_resource(show_spinner=False)
# def train_original_model(dataset_path):

#     # Original dataset loading
#     df = pd.read_csv(dataset_path)

#     # Original upsampling logic
#     from sklearn.utils import resample

#     df_majority = df[df["Attrition"] == "No"]
#     df_minority = df[df["Attrition"] == "Yes"]

#     df_minority_upsampled = resample(
#         df_minority,
#         replace=True,
#         n_samples=len(df_majority),
#         random_state=42,
#     )

#     df = pd.concat(
#         [df_majority, df_minority_upsampled]
#     )

#     # Original Attrition cleaning
#     df["Attrition"] = (
#         df["Attrition"]
#         .astype(str)
#         .str.strip()
#         .str.capitalize()
#     )

#     # Original target/input construction
#     y = df["Attrition"].map(
#         {"Yes": 1, "No": 0}
#     )

#     x = df.drop(
#         columns=["Attrition"]
#     )

#     # Original train/test split
#     X_train, x_test, y_train, y_test = train_test_split(
#         x,
#         y,
#         test_size=0.2,
#         random_state=42,
#     )

#     # Original model training
#     full_pipeline.fit(
#         X_train,
#         y_train,
#     )

#     # Original training predictions
#     y_train_pred = full_pipeline.predict(
#         X_train
#     )

#     # Original test predictions
#     y_pred = full_pipeline.predict(
#         x_test
#     )

#     # Original metrics
#     train_accuracy = accuracy_score(
#         y_train,
#         y_train_pred,
#     )

#     test_accuracy = accuracy_score(
#         y_test,
#         y_pred,
#     )

#     train_confusion = confusion_matrix(
#         y_train,
#         y_train_pred,
#     )

#     test_confusion = confusion_matrix(
#         y_test,
#         y_pred,
#     )

#     train_report = classification_report(
#         y_train,
#         y_train_pred,
#         output_dict=True,
#         zero_division=0,
#     )

#     test_report = classification_report(
#         y_test,
#         y_pred,
#         output_dict=True,
#         zero_division=0,
#     )

#     return {
#         "df": df,
#         "x": x,
#         "y": y,
#         "X_train": X_train,
#         "x_test": x_test,
#         "y_train": y_train,
#         "y_test": y_test,
#         "model": full_pipeline,
#         "y_train_pred": y_train_pred,
#         "y_pred": y_pred,
#         "train_accuracy": train_accuracy,
#         "test_accuracy": test_accuracy,
#         "train_confusion": train_confusion,
#         "test_confusion": test_confusion,
#         "train_report": train_report,
#         "test_report": test_report,
#     }


# # ============================================================
# # DATASET
# # ============================================================

# dataset_path = find_dataset()


# # ============================================================
# # SIDEBAR
# # ============================================================

# with st.sidebar:

#     st.markdown(
#         """
#         <div class="sidebar-brand">
#             <div class="sidebar-brand-title">
#                 📊 Prediction Studio
#             </div>
#             <div class="sidebar-brand-subtitle">
#                 Interactive employee attrition prediction
#                 powered by the original Logistic Regression
#                 workflow.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         '<div class="sidebar-section">Model</div>',
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         """
#         <div class="sidebar-info">
#             <div class="sidebar-label">Algorithm</div>
#             <div class="sidebar-value">Logistic Regression</div>
#         </div>

#         <div class="sidebar-info">
#             <div class="sidebar-label">Application</div>
#             <div class="sidebar-value">Employee Attrition Prediction</div>
#         </div>

#         <div class="sidebar-info">
#             <div class="sidebar-label">Preprocessing</div>
#             <div class="sidebar-value">Pipeline + Scaling + Encoding</div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         '<div class="sidebar-section">Technology</div>',
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         """
#         <div class="sidebar-info">
#             <div class="sidebar-value">
#                 Python • Pandas • Scikit-learn • Streamlit
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     if dataset_path:
#         st.markdown(
#             '<div class="sidebar-section">Status</div>',
#             unsafe_allow_html=True,
#         )

#         st.success(
#             "Model dataset detected and ready."
#         )
#     else:
#         st.markdown(
#             '<div class="sidebar-section">Status</div>',
#             unsafe_allow_html=True,
#         )

#         st.warning(
#             "Dataset CSV not found."
#         )


# # ============================================================
# # HERO HEADER
# # ============================================================

# st.markdown(
#     """
#     <div class="hero">

#         <div class="hero-badge">
#             ✦ MACHINE LEARNING • INTERACTIVE STUDIO
#         </div>

#         <h1 class="hero-title">
#             Logistic Regression<br>
#             Prediction Studio
#         </h1>

#         <p class="hero-subtitle">
#             Interactive employee attrition prediction and model
#             performance insights, built around the original
#             Logistic Regression workflow from the notebook.
#         </p>

#     </div>
#     """,
#     unsafe_allow_html=True,
# )


# # ============================================================
# # DATASET ERROR STATE
# # ============================================================

# if dataset_path is None:

#     st.error(
#         "The original HR Attrition CSV dataset could not be found."
#     )

#     st.info(
#         "Place the original CSV dataset used by the notebook in "
#         "the same directory as app.py. The application does not "
#         "generate or substitute synthetic data."
#     )

#     st.markdown(
#         """
#         <div class="glass-card">
#             <div class="info-title">Expected dataset</div>
#             <div class="info-text">
#                 WA_Fn-UseC_-HR-Employee-Attrition - WA_Fn-UseC_-HR-Employee-Attrition.csv
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     st.stop()


# # ============================================================
# # TRAIN ORIGINAL MODEL
# # ============================================================

# with st.spinner(
#     "Preparing the original Logistic Regression pipeline..."
# ):

#     try:
#         results = train_original_model(
#             dataset_path
#         )

#     except Exception as e:

#         st.error(
#             "The original notebook workflow could not be executed."
#         )

#         st.exception(e)

#         st.stop()


# df = results["df"]
# x = results["x"]
# y = results["y"]

# model = results["model"]

# X_train = results["X_train"]
# x_test = results["x_test"]

# y_train = results["y_train"]
# y_test = results["y_test"]

# y_train_pred = results["y_train_pred"]
# y_pred = results["y_pred"]

# train_accuracy = results["train_accuracy"]
# test_accuracy = results["test_accuracy"]

# train_confusion = results["train_confusion"]
# test_confusion = results["test_confusion"]

# train_report = results["train_report"]
# test_report = results["test_report"]


# # ============================================================
# # NAVIGATION
# # ============================================================

# tabs = st.tabs(
#     [
#         "🏠 Overview",
#         "🚀 Prediction",
#         "📈 Model Performance",
#         "🔎 Data Insights",
#         "🧠 About the Model",
#     ]
# )


# # ============================================================
# # OVERVIEW
# # ============================================================

# with tabs[0]:

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 Model Overview
#             </div>
#             <div class="section-subtitle">
#                 A high-level view of the trained model and the
#                 processed employee attrition dataset.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     c1, c2, c3, c4 = st.columns(4)

#     with c1:
#         st.metric(
#             "Dataset Rows",
#             f"{len(df):,}",
#         )

#     with c2:
#         st.metric(
#             "Input Features",
#             f"{x.shape[1]}",
#         )

#     with c3:
#         st.metric(
#             "Training Rows",
#             f"{len(X_train):,}",
#         )

#     with c4:
#         st.metric(
#             "Test Rows",
#             f"{len(x_test):,}",
#         )

#     st.markdown(
#         "<br>",
#         unsafe_allow_html=True,
#     )

#     info_cols = st.columns(3)

#     with info_cols[0]:
#         st.markdown(
#             """
#             <div class="info-card">
#                 <div class="info-icon">⚙️</div>
#                 <div class="info-title">
#                     Original Pipeline
#                 </div>
#                 <div class="info-text">
#                     Binary cleanup, numerical imputation and scaling,
#                     categorical imputation and one-hot encoding are
#                     preserved from the notebook.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#     with info_cols[1]:
#         st.markdown(
#             """
#             <div class="info-card">
#                 <div class="info-icon">⚖️</div>
#                 <div class="info-title">
#                     Class Balancing
#                 </div>
#                 <div class="info-text">
#                     The notebook's original minority-class
#                     upsampling process is executed before the
#                     train/test split.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#     with info_cols[2]:
#         st.markdown(
#             """
#             <div class="info-card">
#                 <div class="info-icon">🎯</div>
#                 <div class="info-title">
#                     Prediction Target
#                 </div>
#                 <div class="info-text">
#                     Employee Attrition is mapped exactly as in the
#                     notebook: Yes → 1 and No → 0.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 Attrition Distribution
#             </div>
#             <div class="section-subtitle">
#                 Target distribution after the notebook's original
#                 upsampling operation.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     attrition_counts = (
#         df["Attrition"]
#         .value_counts()
#         .rename_axis("Attrition")
#         .reset_index(name="Count")
#     )

#     fig, ax = plt.subplots(
#         figsize=(9, 4.8)
#     )

#     sns.barplot(
#         data=attrition_counts,
#         x="Attrition",
#         y="Count",
#         ax=ax,
#         palette=[
#             "#4F46E5",
#             "#06B6D4",
#         ],
#     )

#     ax.set_title(
#         "Attrition Distribution",
#         fontsize=15,
#         fontweight="bold",
#         color="#172033",
#         pad=15,
#     )

#     ax.set_xlabel(
#         "Attrition",
#         color="#52627A",
#     )

#     ax.set_ylabel(
#         "Employees",
#         color="#52627A",
#     )

#     ax.set_facecolor("#FFFFFF")
#     fig.patch.set_facecolor("#FFFFFF")

#     sns.despine(ax=ax)

#     st.pyplot(
#         fig,
#         use_container_width=True,
#     )

#     plt.close(fig)


# # ============================================================
# # PREDICTION
# # ============================================================

# with tabs[1]:

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 Employee Attrition Prediction
#             </div>
#             <div class="section-subtitle">
#                 Enter the same feature types used by the original
#                 notebook and run the original trained pipeline.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     st.markdown(
#         """
#         <div class="glass-card">
#             <strong style="color:#172033;">
#                 💡 Prediction workflow
#             </strong>
#             <div style="margin-top:6px;color:#66758D;font-size:0.86rem;">
#                 The input is converted into the same dataframe
#                 structure expected by the original model pipeline.
#                 No alternative prediction methodology is used.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     st.markdown("<br>", unsafe_allow_html=True)

#     # --------------------------------------------------------
#     # ORIGINAL SAMPLE VALUES FROM NOTEBOOK
#     # --------------------------------------------------------

#     default_values = {
#         "Age": 35,
#         "DailyRate": 800,
#         "DistanceFromHome": 10,
#         "Education": 3,
#         "EnvironmentSatisfaction": 3,
#         "Gender": "Male",
#         "HourlyRate": 60,
#         "JobInvolvement": 3,
#         "JobLevel": 2,
#         "JobSatisfaction": 3,
#         "MonthlyIncome": 5000,
#         "MonthlyRate": 15000,
#         "NumCompaniesWorked": 2,
#         "OverTime": "Yes",
#         "PercentSalaryHike": 15,
#         "PerformanceRating": 3,
#         "RelationshipSatisfaction": 3,
#         "StockOptionLevel": 1,
#         "TotalWorkingYears": 8,
#         "TrainingTimesLastYear": 3,
#         "WorkLifeBalance": 3,
#         "YearsAtCompany": 4,
#         "YearsInCurrentRole": 2,
#         "YearsSinceLastPromotion": 1,
#         "YearsWithCurrManager": 2,
#         "BusinessTravel": "Travel_Rarely",
#         "Department": "Research & Development",
#         "EducationField": "Life Sciences",
#         "JobRole": "Research Scientist",
#         "MaritalStatus": "Single",
#         "EmployeeCount": 1,
#         "Over18": "Y",
#         "StandardHours": 80,
#         "EmployeeNumber": 12345,
#     }

#     # Use actual dataset categories whenever available.
#     def get_options(column, fallback):
#         if column in df.columns:
#             values = (
#                 df[column]
#                 .dropna()
#                 .astype(str)
#                 .unique()
#                 .tolist()
#             )

#             if values:
#                 return sorted(values)

#         return fallback

#     gender_options = get_options(
#         "Gender",
#         ["Male", "Female"],
#     )

#     overtime_options = get_options(
#         "OverTime",
#         ["Yes", "No"],
#     )

#     business_travel_options = get_options(
#         "BusinessTravel",
#         ["Non-Travel", "Travel_Rarely", "Travel_Frequently"],
#     )

#     department_options = get_options(
#         "Department",
#         [
#             "Research & Development",
#             "Sales",
#             "Human Resources",
#         ],
#     )

#     education_field_options = get_options(
#         "EducationField",
#         [
#             "Life Sciences",
#             "Medical",
#             "Marketing",
#             "Technical Degree",
#             "Human Resources",
#             "Other",
#         ],
#     )

#     job_role_options = get_options(
#         "JobRole",
#         [
#             "Research Scientist",
#             "Laboratory Technician",
#             "Sales Executive",
#             "Sales Representative",
#             "Manager",
#             "Human Resources",
#             "Manufacturing Director",
#             "Healthcare Representative",
#             "Research Director",
#         ],
#     )

#     marital_options = get_options(
#         "MaritalStatus",
#         [
#             "Single",
#             "Married",
#             "Divorced",
#         ],
#     )

#     with st.form(
#         "prediction_form",
#         clear_on_submit=False,
#     ):

#         st.markdown(
#             """
#             <div class="section-header">
#                 <div class="section-title">
#                     👤 Employee Profile
#                 </div>
#                 <div class="section-subtitle">
#                     Basic employee and employment attributes.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#         row1 = st.columns(4)

#         with row1[0]:
#             age = st.number_input(
#                 "Age",
#                 min_value=0,
#                 value=default_values["Age"],
#                 step=1,
#                 help="Employee age.",
#             )

#         with row1[1]:
#             gender = st.selectbox(
#                 "Gender",
#                 gender_options,
#                 index=(
#                     gender_options.index(
#                         default_values["Gender"]
#                     )
#                     if default_values["Gender"] in gender_options
#                     else 0
#                 ),
#             )

#         with row1[2]:
#             marital_status = st.selectbox(
#                 "Marital Status",
#                 marital_options,
#                 index=(
#                     marital_options.index(
#                         default_values["MaritalStatus"]
#                     )
#                     if default_values["MaritalStatus"] in marital_options
#                     else 0
#                 ),
#             )

#         with row1[3]:
#             education = st.number_input(
#                 "Education",
#                 min_value=0,
#                 value=default_values["Education"],
#                 step=1,
#             )

#         row2 = st.columns(4)

#         with row2[0]:
#             department = st.selectbox(
#                 "Department",
#                 department_options,
#                 index=(
#                     department_options.index(
#                         default_values["Department"]
#                     )
#                     if default_values["Department"] in department_options
#                     else 0
#                 ),
#             )

#         with row2[1]:
#             business_travel = st.selectbox(
#                 "Business Travel",
#                 business_travel_options,
#                 index=(
#                     business_travel_options.index(
#                         default_values["BusinessTravel"]
#                     )
#                     if default_values["BusinessTravel"]
#                     in business_travel_options
#                     else 0
#                 ),
#             )

#         with row2[2]:
#             education_field = st.selectbox(
#                 "Education Field",
#                 education_field_options,
#                 index=(
#                     education_field_options.index(
#                         default_values["EducationField"]
#                     )
#                     if default_values["EducationField"]
#                     in education_field_options
#                     else 0
#                 ),
#             )

#         with row2[3]:
#             job_role = st.selectbox(
#                 "Job Role",
#                 job_role_options,
#                 index=(
#                     job_role_options.index(
#                         default_values["JobRole"]
#                     )
#                     if default_values["JobRole"] in job_role_options
#                     else 0
#                 ),
#             )

#         st.markdown(
#             """
#             <div class="section-header">
#                 <div class="section-title">
#                     💼 Work & Compensation
#                 </div>
#                 <div class="section-subtitle">
#                     Employment, compensation and work-related features.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#         row3 = st.columns(4)

#         with row3[0]:
#             daily_rate = st.number_input(
#                 "Daily Rate",
#                 min_value=0,
#                 value=default_values["DailyRate"],
#                 step=1,
#             )

#         with row3[1]:
#             hourly_rate = st.number_input(
#                 "Hourly Rate",
#                 min_value=0,
#                 value=default_values["HourlyRate"],
#                 step=1,
#             )

#         with row3[2]:
#             monthly_income = st.number_input(
#                 "Monthly Income",
#                 min_value=0,
#                 value=default_values["MonthlyIncome"],
#                 step=100,
#             )

#         with row3[3]:
#             monthly_rate = st.number_input(
#                 "Monthly Rate",
#                 min_value=0,
#                 value=default_values["MonthlyRate"],
#                 step=100,
#             )

#         row4 = st.columns(4)

#         with row4[0]:
#             job_level = st.number_input(
#                 "Job Level",
#                 min_value=0,
#                 value=default_values["JobLevel"],
#                 step=1,
#             )

#         with row4[1]:
#             percent_salary_hike = st.number_input(
#                 "Percent Salary Hike",
#                 min_value=0,
#                 value=default_values["PercentSalaryHike"],
#                 step=1,
#             )

#         with row4[2]:
#             performance_rating = st.number_input(
#                 "Performance Rating",
#                 min_value=0,
#                 value=default_values["PerformanceRating"],
#                 step=1,
#             )

#         with row4[3]:
#             overtime = st.selectbox(
#                 "OverTime",
#                 overtime_options,
#                 index=(
#                     overtime_options.index(
#                         default_values["OverTime"]
#                     )
#                     if default_values["OverTime"] in overtime_options
#                     else 0
#                 ),
#             )

#         st.markdown(
#             """
#             <div class="section-header">
#                 <div class="section-title">
#                     🏢 Work Environment
#                 </div>
#                 <div class="section-subtitle">
#                     Satisfaction, involvement and workplace-related attributes.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#         row5 = st.columns(4)

#         with row5[0]:
#             environment_satisfaction = st.number_input(
#                 "Environment Satisfaction",
#                 min_value=0,
#                 value=default_values["EnvironmentSatisfaction"],
#                 step=1,
#             )

#         with row5[1]:
#             job_involvement = st.number_input(
#                 "Job Involvement",
#                 min_value=0,
#                 value=default_values["JobInvolvement"],
#                 step=1,
#             )

#         with row5[2]:
#             job_satisfaction = st.number_input(
#                 "Job Satisfaction",
#                 min_value=0,
#                 value=default_values["JobSatisfaction"],
#                 step=1,
#             )

#         with row5[3]:
#             relationship_satisfaction = st.number_input(
#                 "Relationship Satisfaction",
#                 min_value=0,
#                 value=default_values["RelationshipSatisfaction"],
#                 step=1,
#             )

#         row6 = st.columns(4)

#         with row6[0]:
#             stock_option_level = st.number_input(
#                 "Stock Option Level",
#                 min_value=0,
#                 value=default_values["StockOptionLevel"],
#                 step=1,
#             )

#         with row6[1]:
#             work_life_balance = st.number_input(
#                 "Work Life Balance",
#                 min_value=0,
#                 value=default_values["WorkLifeBalance"],
#                 step=1,
#             )

#         with row6[2]:
#             distance_from_home = st.number_input(
#                 "Distance From Home",
#                 min_value=0,
#                 value=default_values["DistanceFromHome"],
#                 step=1,
#             )

#         with row6[3]:
#             num_companies_worked = st.number_input(
#                 "Number of Companies Worked",
#                 min_value=0,
#                 value=default_values["NumCompaniesWorked"],
#                 step=1,
#             )

#         st.markdown(
#             """
#             <div class="section-header">
#                 <div class="section-title">
#                     📅 Career History
#                 </div>
#                 <div class="section-subtitle">
#                     Years of experience, training and company tenure.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#         row7 = st.columns(4)

#         with row7[0]:
#             total_working_years = st.number_input(
#                 "Total Working Years",
#                 min_value=0,
#                 value=default_values["TotalWorkingYears"],
#                 step=1,
#             )

#         with row7[1]:
#             training_times = st.number_input(
#                 "Training Times Last Year",
#                 min_value=0,
#                 value=default_values["TrainingTimesLastYear"],
#                 step=1,
#             )

#         with row7[2]:
#             years_at_company = st.number_input(
#                 "Years At Company",
#                 min_value=0,
#                 value=default_values["YearsAtCompany"],
#                 step=1,
#             )

#         with row7[3]:
#             years_current_role = st.number_input(
#                 "Years In Current Role",
#                 min_value=0,
#                 value=default_values["YearsInCurrentRole"],
#                 step=1,
#             )

#         row8 = st.columns(3)

#         with row8[0]:
#             years_since_promotion = st.number_input(
#                 "Years Since Last Promotion",
#                 min_value=0,
#                 value=default_values["YearsSinceLastPromotion"],
#                 step=1,
#             )

#         with row8[1]:
#             years_manager = st.number_input(
#                 "Years With Current Manager",
#                 min_value=0,
#                 value=default_values["YearsWithCurrManager"],
#                 step=1,
#             )

#         with row8[2]:
#             st.markdown(
#                 """
#                 <div style="
#                     padding-top:1.75rem;
#                     color:#65748C;
#                     font-size:0.8rem;
#                 ">
#                     The remaining fields below are retained because
#                     they are part of the original model input dataframe.
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )

#         st.markdown(
#             """
#             <div class="section-header">
#                 <div class="section-title">
#                     🧾 Original Dataset Fields
#                 </div>
#                 <div class="section-subtitle">
#                     These fields are included exactly as they appear in
#                     the notebook's sample input.
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#         row9 = st.columns(4)

#         with row9[0]:
#             employee_count = st.number_input(
#                 "Employee Count",
#                 min_value=0,
#                 value=default_values["EmployeeCount"],
#                 step=1,
#             )

#         with row9[1]:
#             over18 = st.text_input(
#                 "Over18",
#                 value=default_values["Over18"],
#             )

#         with row9[2]:
#             standard_hours = st.number_input(
#                 "Standard Hours",
#                 min_value=0,
#                 value=default_values["StandardHours"],
#                 step=1,
#             )

#         with row9[3]:
#             employee_number = st.number_input(
#                 "Employee Number",
#                 min_value=0,
#                 value=default_values["EmployeeNumber"],
#                 step=1,
#             )

#         st.markdown("<br>", unsafe_allow_html=True)

#         predict_clicked = st.form_submit_button(
#             "🚀 Predict Result"
#         )

#     # --------------------------------------------------------
#     # PREDICTION
#     # --------------------------------------------------------

#     if predict_clicked:

#         sample = pd.DataFrame(
#             [
#                 {
#                     "Age": age,
#                     "DailyRate": daily_rate,
#                     "DistanceFromHome": distance_from_home,
#                     "Education": education,
#                     "EnvironmentSatisfaction": environment_satisfaction,
#                     "Gender": gender,
#                     "HourlyRate": hourly_rate,
#                     "JobInvolvement": job_involvement,
#                     "JobLevel": job_level,
#                     "JobSatisfaction": job_satisfaction,
#                     "MonthlyIncome": monthly_income,
#                     "MonthlyRate": monthly_rate,
#                     "NumCompaniesWorked": num_companies_worked,
#                     "OverTime": overtime,
#                     "PercentSalaryHike": percent_salary_hike,
#                     "PerformanceRating": performance_rating,
#                     "RelationshipSatisfaction": relationship_satisfaction,
#                     "StockOptionLevel": stock_option_level,
#                     "TotalWorkingYears": total_working_years,
#                     "TrainingTimesLastYear": training_times,
#                     "WorkLifeBalance": work_life_balance,
#                     "YearsAtCompany": years_at_company,
#                     "YearsInCurrentRole": years_current_role,
#                     "YearsSinceLastPromotion": years_since_promotion,
#                     "YearsWithCurrManager": years_manager,
#                     "BusinessTravel": business_travel,
#                     "Department": department,
#                     "EducationField": education_field,
#                     "JobRole": job_role,
#                     "MaritalStatus": marital_status,
#                     "EmployeeCount": employee_count,
#                     "Over18": over18,
#                     "StandardHours": standard_hours,
#                     "EmployeeNumber": employee_number,
#                 }
#             ]
#         )

#         try:

#             with st.spinner(
#                 "Running the original Logistic Regression prediction..."
#             ):

#                 # Original prediction methodology
#                 prediction = model.predict(
#                     sample
#                 )[0]

#             # Original notebook labeling logic
#             label = (
#                 "Yes (Will Leave)"
#                 if prediction == 1
#                 else "No (Will Stay)"
#             )

#             st.markdown(
#                 f"""
#                 <div class="prediction-result">

#                     <div class="prediction-label">
#                         Predicted Result
#                     </div>

#                     <div class="prediction-value">
#                         {label}
#                     </div>

#                     <div class="prediction-description">
#                         Original Logistic Regression pipeline prediction.
#                     </div>

#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )

#             if prediction == 1:
#                 st.warning(
#                     "The model predicts Attrition = Yes."
#                 )
#             else:
#                 st.success(
#                     "The model predicts Attrition = No."
#                 )

#         except Exception as e:

#             st.error(
#                 "Prediction could not be completed."
#             )

#             st.exception(e)


# # ============================================================
# # MODEL PERFORMANCE
# # ============================================================

# with tabs[2]:

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 Model Performance
#             </div>
#             <div class="section-subtitle">
#                 Evaluation results generated using the original
#                 notebook's predictions and metrics.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     metric_cols = st.columns(2)

#     with metric_cols[0]:
#         st.metric(
#             "Training Accuracy",
#             f"{train_accuracy * 100:.2f}%",
#         )

#     with metric_cols[1]:
#         st.metric(
#             "Test Accuracy",
#             f"{test_accuracy * 100:.2f}%",
#         )

#     st.markdown(
#         "<br>",
#         unsafe_allow_html=True,
#     )

#     perf_tabs = st.tabs(
#         [
#             "🎯 Test Performance",
#             "🏋️ Training Performance",
#         ]
#     )

#     # --------------------------------------------------------
#     # TEST PERFORMANCE
#     # --------------------------------------------------------

#     with perf_tabs[0]:

#         left, right = st.columns(
#             [1.05, 0.95]
#         )

#         with left:

#             st.markdown(
#                 """
#                 <div class="section-header">
#                     <div class="section-title">
#                         Confusion Matrix
#                     </div>
#                     <div class="section-subtitle">
#                         Generated directly from the notebook's test predictions.
#                     </div>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )

#             fig, ax = plt.subplots(
#                 figsize=(6.5, 5.2)
#             )

#             sns.heatmap(
#                 test_confusion,
#                 annot=True,
#                 fmt="d",
#                 cmap="Blues",
#                 cbar=False,
#                 linewidths=1,
#                 linecolor="#FFFFFF",
#                 xticklabels=[
#                     "No",
#                     "Yes",
#                 ],
#                 yticklabels=[
#                     "No",
#                     "Yes",
#                 ],
#                 ax=ax,
#             )

#             ax.set_xlabel(
#                 "Predicted",
#                 color="#34415A",
#                 fontweight="bold",
#             )

#             ax.set_ylabel(
#                 "Actual",
#                 color="#34415A",
#                 fontweight="bold",
#             )

#             ax.set_title(
#                 "Test Confusion Matrix",
#                 color="#172033",
#                 fontweight="bold",
#                 pad=15,
#             )

#             fig.patch.set_facecolor("#FFFFFF")
#             ax.set_facecolor("#FFFFFF")

#             st.pyplot(
#                 fig,
#                 use_container_width=True,
#             )

#             plt.close(fig)

#         with right:

#             st.markdown(
#                 """
#                 <div class="section-header">
#                     <div class="section-title">
#                         Classification Report
#                     </div>
#                     <div class="section-subtitle">
#                         Precision, recall and F1 values from the
#                         original test evaluation.
#                     </div>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )

#             report_rows = []

#             for class_name in ["0", "1"]:

#                 if class_name in test_report:

#                     report_rows.append(
#                         {
#                             "Class": (
#                                 "No"
#                                 if class_name == "0"
#                                 else "Yes"
#                             ),
#                             "Precision": round(
#                                 test_report[class_name][
#                                     "precision"
#                                 ],
#                                 4,
#                             ),
#                             "Recall": round(
#                                 test_report[class_name][
#                                     "recall"
#                                 ],
#                                 4,
#                             ),
#                             "F1 Score": round(
#                                 test_report[class_name][
#                                     "f1-score"
#                                 ],
#                                 4,
#                             ),
#                             "Support": int(
#                                 test_report[class_name][
#                                     "support"
#                                 ]
#                             ),
#                         }
#                     )

#             report_df = pd.DataFrame(
#                 report_rows
#             )

#             st.dataframe(
#                 report_df,
#                 use_container_width=True,
#                 hide_index=True,
#             )

#             st.markdown(
#                 "<br>",
#                 unsafe_allow_html=True,
#             )

#             st.metric(
#                 "Test Accuracy",
#                 f"{test_accuracy * 100:.2f}%",
#             )

#     # --------------------------------------------------------
#     # TRAINING PERFORMANCE
#     # --------------------------------------------------------

#     with perf_tabs[1]:

#         left, right = st.columns(
#             [1.05, 0.95]
#         )

#         with left:

#             fig, ax = plt.subplots(
#                 figsize=(6.5, 5.2)
#             )

#             sns.heatmap(
#                 train_confusion,
#                 annot=True,
#                 fmt="d",
#                 cmap="Blues",
#                 cbar=False,
#                 linewidths=1,
#                 linecolor="#FFFFFF",
#                 xticklabels=[
#                     "No",
#                     "Yes",
#                 ],
#                 yticklabels=[
#                     "No",
#                     "Yes",
#                 ],
#                 ax=ax,
#             )

#             ax.set_xlabel(
#                 "Predicted",
#                 color="#34415A",
#                 fontweight="bold",
#             )

#             ax.set_ylabel(
#                 "Actual",
#                 color="#34415A",
#                 fontweight="bold",
#             )

#             ax.set_title(
#                 "Training Confusion Matrix",
#                 color="#172033",
#                 fontweight="bold",
#                 pad=15,
#             )

#             fig.patch.set_facecolor("#FFFFFF")
#             ax.set_facecolor("#FFFFFF")

#             st.pyplot(
#                 fig,
#                 use_container_width=True,
#             )

#             plt.close(fig)

#         with right:

#             train_report_rows = []

#             for class_name in ["0", "1"]:

#                 if class_name in train_report:

#                     train_report_rows.append(
#                         {
#                             "Class": (
#                                 "No"
#                                 if class_name == "0"
#                                 else "Yes"
#                             ),
#                             "Precision": round(
#                                 train_report[class_name][
#                                     "precision"
#                                 ],
#                                 4,
#                             ),
#                             "Recall": round(
#                                 train_report[class_name][
#                                     "recall"
#                                 ],
#                                 4,
#                             ),
#                             "F1 Score": round(
#                                 train_report[class_name][
#                                     "f1-score"
#                                 ],
#                                 4,
#                             ),
#                             "Support": int(
#                                 train_report[class_name][
#                                     "support"
#                                 ]
#                             ),
#                         }
#                     )

#             train_report_df = pd.DataFrame(
#                 train_report_rows
#             )

#             st.dataframe(
#                 train_report_df,
#                 use_container_width=True,
#                 hide_index=True,
#             )

#             st.markdown(
#                 "<br>",
#                 unsafe_allow_html=True,
#             )

#             st.metric(
#                 "Training Accuracy",
#                 f"{train_accuracy * 100:.2f}%",
#             )


# # ============================================================
# # DATA INSIGHTS
# # ============================================================

# with tabs[3]:

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 Dataset Insights
#             </div>
#             <div class="section-subtitle">
#                 Explore the actual dataset used by the original
#                 training workflow.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     c1, c2, c3, c4 = st.columns(4)

#     with c1:
#         st.metric(
#             "Rows",
#             f"{df.shape[0]:,}",
#         )

#     with c2:
#         st.metric(
#             "Columns",
#             f"{df.shape[1]:,}",
#         )

#     with c3:
#         st.metric(
#             "Missing Values",
#             f"{int(df.isnull().sum().sum()):,}",
#         )

#     with c4:
#         st.metric(
#             "Duplicate Rows",
#             f"{int(df.duplicated().sum()):,}",
#         )

#     st.markdown(
#         "<br>",
#         unsafe_allow_html=True,
#     )

#     insight_tabs = st.tabs(
#         [
#             "📊 Target Distribution",
#             "📋 Dataset Preview",
#             "🔢 Statistics",
#             "🧩 Feature Groups",
#         ]
#     )

#     with insight_tabs[0]:

#         target_counts = (
#             df["Attrition"]
#             .value_counts()
#             .reset_index()
#         )

#         target_counts.columns = [
#             "Attrition",
#             "Count",
#         ]

#         col1, col2 = st.columns(
#             [1.2, 0.8]
#         )

#         with col1:

#             fig, ax = plt.subplots(
#                 figsize=(8, 4.8)
#             )

#             sns.barplot(
#                 data=target_counts,
#                 x="Attrition",
#                 y="Count",
#                 ax=ax,
#                 palette=[
#                     "#4F46E5",
#                     "#06B6D4",
#                 ],
#             )

#             ax.set_title(
#                 "Employee Attrition Distribution",
#                 fontsize=15,
#                 fontweight="bold",
#                 color="#172033",
#                 pad=15,
#             )

#             ax.set_xlabel(
#                 "Attrition",
#                 color="#52627A",
#             )

#             ax.set_ylabel(
#                 "Count",
#                 color="#52627A",
#             )

#             sns.despine(ax=ax)

#             fig.patch.set_facecolor("#FFFFFF")
#             ax.set_facecolor("#FFFFFF")

#             st.pyplot(
#                 fig,
#                 use_container_width=True,
#             )

#             plt.close(fig)

#         with col2:

#             st.markdown(
#                 """
#                 <div class="info-card">
#                     <div class="info-icon">🎯</div>
#                     <div class="info-title">
#                         Target Variable
#                     </div>
#                     <div class="info-text">
#                         The notebook uses the Attrition column as
#                         the target. It is cleaned using the original
#                         strip/capitalize operation and mapped as
#                         Yes → 1 and No → 0.
#                     </div>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )

#             st.markdown("<br>", unsafe_allow_html=True)

#             st.dataframe(
#                 target_counts,
#                 use_container_width=True,
#                 hide_index=True,
#             )

#     with insight_tabs[1]:

#         st.dataframe(
#             df.head(10),
#             use_container_width=True,
#             hide_index=True,
#         )

#     with insight_tabs[2]:

#         st.dataframe(
#             df.describe(),
#             use_container_width=True,
#         )

#     with insight_tabs[3]:

#         feature_groups = pd.DataFrame(
#             {
#                 "Feature Group": [
#                     "Numerical",
#                     "Categorical",
#                     "Binary / Cleanup",
#                     "Dropped by Cleanup",
#                 ],
#                 "Features": [
#                     ", ".join(numerical_cols),
#                     ", ".join(categorical_cols),
#                     "Gender, OverTime",
#                     ", ".join(drop_cols),
#                 ],
#             }
#         )

#         st.dataframe(
#             feature_groups,
#             use_container_width=True,
#             hide_index=True,
#         )


# # ============================================================
# # ABOUT THE MODEL
# # ============================================================

# with tabs[4]:

#     st.markdown(
#         """
#         <div class="section-header">
#             <div class="section-title">
#                 About the Model
#             </div>
#             <div class="section-subtitle">
#                 The application's machine-learning workflow mirrors
#                 the provided notebook.
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

#     about_cols = st.columns(2)

#     with about_cols[0]:

#         st.markdown(
#             """
#             <div class="glass-card">

#                 <div class="info-title">
#                     🔬 Machine Learning Workflow
#                 </div>

#                 <div class="info-text">

#                     <strong>1. Dataset</strong><br>
#                     The original HR Employee Attrition CSV is loaded.

#                     <br><br>

#                     <strong>2. Class Balancing</strong><br>
#                     The minority Attrition = Yes class is upsampled
#                     using the notebook's original resampling logic.

#                     <br><br>

#                     <strong>3. Target</strong><br>
#                     Attrition is mapped from Yes/No into 1/0.

#                     <br><br>

#                     <strong>4. Feature Processing</strong><br>
#                     Binary fields are cleaned, numerical fields are
#                     median-imputed and standardized, and categorical
#                     fields are most-frequent imputed and one-hot encoded.

#                     <br><br>

#                     <strong>5. Model</strong><br>
#                     LogisticRegression() is used exactly as defined
#                     in the notebook.

#                     <br><br>

#                     <strong>6. Evaluation</strong><br>
#                     Training and testing predictions are evaluated
#                     using accuracy, confusion matrix and
#                     classification report.

#                 </div>

#             </div>
#             """,
#             unsafe_allow_html=True,
#         )

#     with about_cols[1]:

#         st.markdown(
#             """
#             <div class="glass-card">

#                 <div class="info-title">
#                     🧩 Original Feature Architecture
#                 </div>

#                 <div class="info-text">

#                     <strong>Categorical features</strong><br>
#                     BusinessTravel<br>
#                     Department<br>
#                     EducationField<br>
#                     JobRole<br>
#                     MaritalStatus

#                     <br><br>

#                     <strong>Numerical features</strong><br>
#                     Age, DailyRate, DistanceFromHome,
#                     Education, EnvironmentSatisfaction,
#                     HourlyRate, JobInvolvement, JobLevel,
#                     JobSatisfaction, MonthlyIncome,
#                     MonthlyRate, NumCompaniesWorked,
#                     PercentSalaryHike, PerformanceRating,
#                     RelationshipSatisfaction, StockOptionLevel,
#                     TotalWorkingYears, TrainingTimesLastYear,
#                     WorkLifeBalance, YearsAtCompany,
#                     YearsInCurrentRole, YearsSinceLastPromotion,
#                     YearsWithCurrManager

#                     <br><br>

#                     <strong>Binary cleanup</strong><br>
#                     Gender<br>
#                     OverTime

#                     <br><br>

#                     <strong>Dropped fields</strong><br>
#                     EmployeeCount, Over18, StandardHours,
#                     EmployeeNumber

#                 </div>

#             </div>
#             """,
#             unsafe_allow_html=True,
#         )


# # ============================================================
# # FOOTER
# # ============================================================

# st.markdown(
#     """
#     <div class="footer">
#         Built with Python • Streamlit • Scikit-learn • Machine Learning
#         <br>
#         <span style="font-size:0.72rem;">
#             Interactive frontend around the original Logistic Regression workflow
#         </span>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

import os
import joblib
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.utils import resample

# ==========================================
# 1. PAGE CONFIGURATION & CUSTOM CSS
# ==========================================
st.set_page_config(
    page_title="HR Attrition Prediction Studio",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Light Theme CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Light Theme Background */
    .stApp {
        background-color: #F6F9FF;
        color: #172033;
    }
    
    /* Hero Header */
    .hero-header {
        background: linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.3);
    }
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        font-weight: 400;
        opacity: 0.9;
    }

    /* Professional Cards */
    .premium-card {
        background-color: #FFFFFF;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        border: 1px solid #D9E2F2;
        margin-bottom: 1.5rem;
        transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
    }
    .premium-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -2px rgba(0, 0, 0, 0.04);
    }
    
    /* Headings inside cards */
    .card-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 1rem;
        border-bottom: 2px solid #EEF2FF;
        padding-bottom: 0.5rem;
    }

    /* Prediction Result Styles */
    .result-card-leave {
        background: linear-gradient(135deg, #FEF2F2 0%, #FFE4E6 100%);
        border-left: 6px solid #EF4444;
        padding: 2rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(239, 68, 68, 0.1);
    }
    .result-card-stay {
        background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%);
        border-left: 6px solid #10B981;
        padding: 2rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(16, 185, 129, 0.1);
    }
    .result-text {
        font-size: 2.2rem;
        font-weight: 800;
        color: #172033;
    }
    .prob-text {
        font-size: 1.2rem;
        font-weight: 600;
        color: #475569;
        margin-top: 0.5rem;
    }
    
    /* Metrics */
    div[data-testid="stMetricValue"] {
        color: #4F46E5 !important;
        font-weight: 800 !important;
    }
    
    /* Streamlit Components Adjustments */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        font-weight: 600;
        font-size: 1.1rem;
        color: #64748B;
    }
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #4F46E5 0%, #8B5CF6 100%);
        color: white;
        font-weight: 600;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 2rem;
        transition: all 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.4);
        transform: translateY(-2px);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. EXACT ML LOGIC DEFINITIONS (SOURCE OF TRUTH)
# ==========================================
# These definitions MUST be in the top-level scope for joblib to load the model correctly.

drop_cols = ['EmployeeCount', 'Over18', 'StandardHours', 'EmployeeNumber']
categorical_cols = ['BusinessTravel', 'Department', 'EducationField', 'JobRole', 'MaritalStatus']
numerical_cols = [
    'Age', 'DailyRate', 'DistanceFromHome', 'Education', 'EnvironmentSatisfaction',
    'HourlyRate', 'JobInvolvement', 'JobLevel', 'JobSatisfaction', 'MonthlyIncome',
    'MonthlyRate', 'NumCompaniesWorked', 'PercentSalaryHike', 'PerformanceRating',
    'RelationshipSatisfaction', 'StockOptionLevel', 'TotalWorkingYears',
    'TrainingTimesLastYear', 'WorkLifeBalance', 'YearsAtCompany', 'YearsInCurrentRole',
    'YearsSinceLastPromotion', 'YearsWithCurrManager'
]

def binary_cleanup(data):
    """Exact preprocessing logic from original notebook."""
    data = data.copy()
    data['Gender'] = data['Gender'].map({'Male': 1, 'Female': 0})
    data['OverTime'] = data['OverTime'].map({'Yes': 1, 'No': 0})
    # Safely drop columns if they exist
    cols_to_drop = [col for col in drop_cols if col in data.columns]
    return data.drop(columns=cols_to_drop)

binary_Transformer = FunctionTransformer(binary_cleanup)

# ==========================================
# 3. DATA & MODEL LOADING FUNCTIONS
# ==========================================
@st.cache_data
def load_and_prepare_data():
    """Loads and preprocesses data exactly as in the notebook to extract insights and test sets."""
    file_path = "WA_Fn-UseC_-HR-Employee-Attrition - WA_Fn-UseC_-HR-Employee-Attrition.csv"
    
    if not os.path.exists(file_path):
        return None, None, None, None
        
    df = pd.read_csv(file_path)
    
    # Notebook data cleaning logic
    df["Attrition"] = df['Attrition'].astype(str).str.strip().str.capitalize()
    
    # Upsampling exactly as notebook
    df_majority = df[df["Attrition"] == "No"]
    df_minority = df[df["Attrition"] == "Yes"]
    df_minority_upsampled = resample(
        df_minority, 
        replace=True, 
        n_samples=len(df_majority), 
        random_state=42
    )
    df_upsampled = pd.concat([df_majority, df_minority_upsampled])
    
    # Split features and target
    y = df_upsampled['Attrition'].map({'Yes': 1, 'No': 0})
    X = df_upsampled.drop(columns=['Attrition'])
    
    # Train test split identical to notebook
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    return df, X_train, X_test, y_train, y_test

@st.cache_resource
def load_or_train_model():
    """Loads the model or retrains it strictly following the notebook's pipeline."""
    model_path = "attrition_model.joblib"
    
    # Try to load existing model
    if os.path.exists(model_path):
        try:
            model = joblib.load(model_path)
            return model
        except Exception:
            pass # Fallback to training
            
    # Retrain exact pipeline if model not found
    _, X_train, _, y_train, _ = load_and_prepare_data()
    
    num_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    cat_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(drop='first'))
    ])

    preprocessor = ColumnTransformer([
        ('num', num_pipeline, numerical_cols),
        ('cat', cat_pipeline, categorical_cols)
    ], remainder='passthrough')

    full_pipeline = Pipeline([
        ('cleanup', binary_Transformer),
        ('preprocessing', preprocessor),
        ('model', LogisticRegression())
    ])
    
    full_pipeline.fit(X_train, y_train)
    return full_pipeline

# Initialize Data & Model
raw_df, X_train, X_test, y_train, y_test = load_and_prepare_data()
model = load_or_train_model() if raw_df is not None else None

# ==========================================
# 4. SIDEBAR
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135679.png", width=60)
    st.markdown(" HR Prediction Studio")
    st.markdown("---")
    st.markdown("**Algorithm:**<br>Logistic Regression", unsafe_allow_html=True)
    st.markdown("**Objective:**<br>Employee Attrition Prediction", unsafe_allow_html=True)
    st.markdown("**Status:**<br>🟢 Model Ready", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown(" Technologies")
    st.markdown("🔹 Python<br>🔹 Streamlit<br>🔹 Scikit-learn<br>🔹 Plotly<br>🔹 Pandas", unsafe_allow_html=True)

# ==========================================
# 5. HEADER
# ==========================================
st.markdown("""
<div class="hero-header">
    <div class="hero-title">Logistic Regression Studio</div>
    <div class="hero-subtitle">Interactive Machine Learning Prediction & Model Insights</div>
</div>
""", unsafe_allow_html=True)

if model is None:
    st.error("Dataset `WA_Fn-UseC_-HR-Employee-Attrition.csv` not found. Please upload the dataset to run the application.")
    st.stop()

# ==========================================
# 6. APPLICATION TABS
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs(["🚀 Prediction Studio", "📊 Model Performance", "📈 Data Insights", "ℹ️ About the Model"])

# ------------------------------------------
# TAB 1: PREDICTION STUDIO
# ------------------------------------------
with tab1:
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>Input Employee Details</div>", unsafe_allow_html=True)
    
    with st.form("prediction_form"):
        st.markdown(" 🧑 Demographic Information")
        col1, col2, col3, col4 = st.columns(4)
        age = col1.number_input("Age", min_value=18, max_value=65, value=35)
        gender = col2.selectbox("Gender", ["Male", "Female"])
        marital = col3.selectbox("Marital Status", ["Single", "Married", "Divorced"])
        dist = col4.number_input("Distance From Home (km)", min_value=1, max_value=50, value=10)
        
        edu = col1.selectbox("Education Level", [1, 2, 3, 4, 5], index=2, help="1 'Below College' 2 'College' 3 'Bachelor' 4 'Master' 5 'Doctor'")
        edu_field = col2.selectbox("Education Field", ['Life Sciences', 'Medical', 'Marketing', 'Technical Degree', 'Other', 'Human Resources'])
        
        st.markdown("<br> 💼 Job Details", unsafe_allow_html=True)
        col5, col6, col7, col8 = st.columns(4)
        dept = col5.selectbox("Department", ['Research & Development', 'Sales', 'Human Resources'])
        role = col6.selectbox("Job Role", ['Research Scientist', 'Laboratory Technician', 'Manufacturing Director', 'Healthcare Representative', 'Manager', 'Sales Executive', 'Sales Representative', 'Research Director', 'Human Resources'])
        job_level = col7.selectbox("Job Level", [1, 2, 3, 4, 5], index=1)
        travel = col8.selectbox("Business Travel", ['Travel_Rarely', 'Travel_Frequently', 'Non-Travel'])
        
        st.markdown("<br> 💳 Compensation", unsafe_allow_html=True)
        col9, col10, col11, col12 = st.columns(4)
        monthly_inc = col9.number_input("Monthly Income", min_value=1000, max_value=25000, value=5000)
        percent_hike = col10.number_input("Percent Salary Hike", min_value=10, max_value=30, value=15)
        stock_option = col11.selectbox("Stock Option Level", [0, 1, 2, 3], index=1)
        hourly_rate = col12.number_input("Hourly Rate", min_value=30, max_value=100, value=60)
        
        daily_rate = col9.number_input("Daily Rate", min_value=100, max_value=1500, value=800)
        monthly_rate = col10.number_input("Monthly Rate", min_value=2000, max_value=30000, value=15000)
        
        st.markdown("<br> ⚖️ Satisfaction & Evaluation", unsafe_allow_html=True)
        col13, col14, col15, col16 = st.columns(4)
        env_sat = col13.selectbox("Environment Satisfaction", [1, 2, 3, 4], index=2)
        job_inv = col14.selectbox("Job Involvement", [1, 2, 3, 4], index=2)
        job_sat = col15.selectbox("Job Satisfaction", [1, 2, 3, 4], index=2)
        rel_sat = col16.selectbox("Relationship Satisfaction", [1, 2, 3, 4], index=2)
        wl_bal = col13.selectbox("Work-Life Balance", [1, 2, 3, 4], index=2)
        perf_rating = col14.selectbox("Performance Rating", [3, 4], index=0)
        
        st.markdown("<br> ⏳ History & Tenure", unsafe_allow_html=True)
        col17, col18, col19, col20 = st.columns(4)
        total_years = col17.number_input("Total Working Years", min_value=0, max_value=40, value=8)
        years_comp = col18.number_input("Years At Company", min_value=0, max_value=40, value=4)
        years_role = col19.number_input("Years In Current Role", min_value=0, max_value=20, value=2)
        years_prom = col20.number_input("Years Since Last Promotion", min_value=0, max_value=15, value=1)
        years_mgr = col17.number_input("Years With Curr Manager", min_value=0, max_value=20, value=2)
        num_comp = col18.number_input("Num Companies Worked", min_value=0, max_value=10, value=2)
        train_times = col19.number_input("Training Times Last Year", min_value=0, max_value=6, value=3)
        overtime = col20.selectbox("OverTime", ["Yes", "No"])
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_btn = st.form_submit_button("🚀 Predict Attrition Status")
        
    st.markdown("</div>", unsafe_allow_html=True)

    # Trigger Prediction
    if submit_btn:
        # Build input dataframe identical to notebook format
        input_data = pd.DataFrame([{
            'Age': age, 'DailyRate': daily_rate, 'DistanceFromHome': dist, 'Education': edu,
            'EnvironmentSatisfaction': env_sat, 'Gender': gender, 'HourlyRate': hourly_rate,
            'JobInvolvement': job_inv, 'JobLevel': job_level, 'JobSatisfaction': job_sat,
            'MonthlyIncome': monthly_inc, 'MonthlyRate': monthly_rate, 'NumCompaniesWorked': num_comp,
            'OverTime': overtime, 'PercentSalaryHike': percent_hike, 'PerformanceRating': perf_rating,
            'RelationshipSatisfaction': rel_sat, 'StockOptionLevel': stock_option,
            'TotalWorkingYears': total_years, 'TrainingTimesLastYear': train_times,
            'WorkLifeBalance': wl_bal, 'YearsAtCompany': years_comp, 'YearsInCurrentRole': years_role,
            'YearsSinceLastPromotion': years_prom, 'YearsWithCurrManager': years_mgr,
            'BusinessTravel': travel, 'Department': dept, 'EducationField': edu_field,
            'JobRole': role, 'MaritalStatus': marital, 
            'EmployeeCount': 1, 'Over18': 'Y', 'StandardHours': 80, 'EmployeeNumber': 9999
        }])
        
        with st.spinner("Analyzing employee profile..."):
            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0]
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display Result
            if prediction == 1:
                st.markdown(f"""
                <div class="result-card-leave">
                    <div class="result-text">⚠️ High Risk of Attrition (Will Leave)</div>
                    <div class="prob-text">Model Confidence: {probability[1]*100:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-card-stay">
                    <div class="result-text">✅ Low Risk of Attrition (Will Stay)</div>
                    <div class="prob-text">Model Confidence: {probability[0]*100:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)

# ------------------------------------------
# TAB 2: MODEL PERFORMANCE
# ------------------------------------------
with tab2:
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>Evaluation Metrics</div>", unsafe_allow_html=True)
    
    # Calculate identical metrics to the notebook
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)
    
    mc1, mc2, mc3, mc4 = st.columns(4)
    mc1.metric("Overall Accuracy", f"{acc*100:.1f}%", "Testing Set")
    mc2.metric("F1-Score (Leave)", f"{report['1']['f1-score']*100:.1f}%")
    mc3.metric("Precision (Leave)", f"{report['1']['precision']*100:.1f}%")
    mc4.metric("Recall (Leave)", f"{report['1']['recall']*100:.1f}%")
    st.markdown("</div>", unsafe_allow_html=True)
    
    colA, colB = st.columns(2)
    with colA:
        st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>Confusion Matrix</div>", unsafe_allow_html=True)
        
        # Professional Plotly Confusion Matrix
        z_text = [[str(y) for y in x] for x in cm]
        fig_cm = ff.create_annotated_heatmap(
            cm, x=['Predicted: Stay', 'Predicted: Leave'], 
            y=['Actual: Stay', 'Actual: Leave'], 
            annotation_text=z_text, colorscale='Blues'
        )
        fig_cm.update_layout(margin=dict(t=30, l=10), template="plotly_white")
        st.plotly_chart(fig_cm, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with colB:
        st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>Classification Report</div>", unsafe_allow_html=True)
        report_df = pd.DataFrame(report).transpose().iloc[:-3, :-1] # Keep precision, recall, f1 for main classes
        report_df.index = ['Class 0 (Stay)', 'Class 1 (Leave)']
        st.dataframe(report_df.style.format("{:.3f}"), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------
# TAB 3: DATA INSIGHTS
# ------------------------------------------
with tab3:
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>Exploratory Data Analysis</div>", unsafe_allow_html=True)
    
    colC, colD = st.columns(2)
    
    with colC:
        # Distribution recreated from notebook: sns.countplot(x="Attrition", data=df)
        fig1 = px.histogram(
            raw_df, x="Attrition", color="Attrition", 
            color_discrete_map={"Yes": "#EF4444", "No": "#10B981"},
            title="Original Target Distribution (Before Upsampling)"
        )
        fig1.update_layout(template="plotly_white", bargap=0.2)
        st.plotly_chart(fig1, use_container_width=True)
        
    with colD:
        # Extra useful insight based on dataset variables
        fig2 = px.box(
            raw_df, x="Attrition", y="MonthlyIncome", color="Attrition",
            color_discrete_map={"Yes": "#EF4444", "No": "#10B981"},
            title="Monthly Income vs Attrition"
        )
        fig2.update_layout(template="plotly_white")
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>Department Wise Attrition</div>", unsafe_allow_html=True)
    fig3 = px.histogram(
        raw_df, x="Department", color="Attrition", barmode="group",
        color_discrete_map={"Yes": "#EF4444", "No": "#10B981"},
        title="Employee Count by Department"
    )
    fig3.update_layout(template="plotly_white")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------
# TAB 4: ABOUT THE MODEL
# ------------------------------------------
with tab4:
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.markdown("<div class='card-title'>Machine Learning Architecture</div>", unsafe_allow_html=True)
    
    st.markdown("""
    **Algorithm:** Scikit-Learn Logistic Regression
    
    **Preprocessing Steps:**
    1. **Custom Binary Cleanup:** Maps text indicators (Gender: Male/Female, Overtime: Yes/No) to boolean (1/0) values.
    2. **Dropped Columns:** Removed irrelevant or single-value features (`EmployeeCount`, `Over18`, `StandardHours`, `EmployeeNumber`).
    3. **Numerical Pipeline:** Handled missing data via Median Imputation followed by Z-Score `StandardScaler`.
    4. **Categorical Pipeline:** Handled missing variables using Most Frequent imputation, converting strings via `OneHotEncoder(drop='first')`.
    5. **Class Imbalance Handling:** Explicit class Upsampling utilizing `sklearn.utils.resample` to perfectly balance the True/False targets (1233 records each) prior to training.
    
    **Testing Methodology:**
    Randomly partitioned 20% hold-out evaluation set (`random_state=42`) measuring out-of-sample Generalization Accuracy, Precision, Recall, and F1-score.
    """)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 7. FOOTER
# ==========================================
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; color: #64748B; font-size: 0.9rem;'>"
    "Built with Python • Streamlit • Machine Learning<br>Logistic Regression Studio</p>", 
    unsafe_allow_html=True
)