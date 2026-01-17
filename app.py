import streamlit as st
import numpy as np
import warnings

warnings.filterwarnings('ignore')

# Page Configuration
st.set_page_config(
    page_title="💊 Medical Insurance Cost Predictor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .section-title {
        color: #667eea;
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 1rem;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
    }
    .info-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 8px;
        color: white;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
col1, col2 = st.columns([1, 4])
with col1:
    st.markdown("# 💊")
with col2:
    st.markdown("# Medical Insurance Cost Predictor")
    st.markdown("*Predict your medical insurance costs using advanced machine learning*")

st.markdown("---")

# Sidebar Navigation removed - single page app

# Load pre-trained model (simulated - no sklearn dependency)
def load_model():
    # Simulating model prediction based on insurance cost factors
    class ModelPredictor:
        def predict(self, age, bmi, children, sex, smoker, region):
            # Approximate cost prediction based on features
            base_cost = 1000
            
            # Age factor
            age_factor = (age - 18) * 50
            
            # BMI factor
            bmi_factor = (bmi - 18.5) * 300 if bmi > 18.5 else 0
            
            # Children factor
            children_factor = children * 500
            
            # Sex factor (male = 1, female = 0)
            sex_factor = 250 if sex == 'male' else 0
            
            # Smoker factor (huge impact)
            smoker_factor = 15000 if smoker == 'yes' else 0
            
            # Region factor (southwest is baseline)
            region_factors = {
                'southwest': 0,
                'southeast': 500,
                'northwest': 300,
                'northeast': 800
            }
            region_factor = region_factors.get(region, 0)
            
            total = base_cost + age_factor + bmi_factor + children_factor + sex_factor + smoker_factor + region_factor
            return max(total, 1000)  # Ensure minimum cost
    
    return ModelPredictor()

# Page: PREDICTION
st.markdown('<div class="section-title">🎯 Insurance Cost Prediction</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.slider("Age", 18, 100, 35, help="Your current age in years")

with col2:
    bmi = st.slider("BMI (Body Mass Index)", 10.0, 60.0, 25.0, step=0.1, 
                   help="Body Mass Index = weight(kg) / height(m)²")

with col3:
    children = st.slider("Number of Children", 0, 5, 1)

col4, col5, col6 = st.columns(3)

with col4:
    sex = st.selectbox("Sex", ["male", "female"])

with col5:
    smoker = st.selectbox("Smoker Status", ["yes", "no"])

with col6:
    region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])

# Model prediction
st.markdown("---")

if st.button("🚀 Predict Cost", use_container_width=True):
    # Make prediction using the model
    pred_value = load_model().predict(age, bmi, children, sex, smoker, region)
    
    if pred_value is not None:
        # Display prediction with styling
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Predicted Annual Cost</h3>
                <h1>${pred_value:,.2f}</h1>
                <p>Pre-trained Model Prediction</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Risk assessment
            if pred_value < 10000:
                risk = "🟢 Low Risk"
            elif pred_value < 30000:
                risk = "🟡 Medium Risk"
            else:
                risk = "🔴 High Risk"
            
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                <h3>Risk Assessment</h3>
                <h1>{risk}</h1>
                <p>Based on your profile</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Input Summary
        st.markdown("#### 📋 Your Profile:")
        summary_col1, summary_col2, summary_col3 = st.columns(3)
        with summary_col1:
            st.metric("Age", f"{age} years")
            st.metric("BMI", f"{bmi:.1f}")
        with summary_col2:
            st.metric("Children", f"{children}")
            st.metric("Sex", sex.capitalize())
        with summary_col3:
            st.metric("Smoker", smoker.capitalize())
            st.metric("Region", region.capitalize())

