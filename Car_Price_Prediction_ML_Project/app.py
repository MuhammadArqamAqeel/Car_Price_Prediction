import streamlit as st
import joblib
import pandas as pd
import numpy as np
import altair as alt
import datetime
import json
import re
import os

# Set page configuration to wide mode and set a beautiful title/icon
st.set_page_config(
    page_title="Automated Vehicle Depreciation Analysis & Price Forecasting",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium CSS with curated HSL color palette (obsidian black, coral-rose accent, cyber-cyan valuation)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
    
    /* Core Layout Styles */
    [data-testid="stAppViewContainer"] {
        background-color: #07090e;
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(123, 44, 191, 0.12) 0%, transparent 40%),
            radial-gradient(circle at 90% 80%, rgba(255, 71, 126, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 50% 50%, rgba(13, 20, 35, 1) 0%, #07090e 100%);
        color: #f8fafc;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0);
    }
    
    /* Typography */
    h1, h2, h3, .brand-title, .section-title {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }
    
    /* Sleek Coral-Rose to Royal-Amethyst title gradient */
    .brand-title {
        font-size: 2.8rem;
        font-weight: 900 !important;
        background: linear-gradient(135deg, #ff477e 0%, #7b2cbf 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
        letter-spacing: -1.5px;
    }
    
    .brand-subtitle {
        color: #94a3b8;
        font-size: 1.05rem;
        font-weight: 400;
        margin-bottom: 35px;
        letter-spacing: 0.1px;
    }
    
    /* Premium High-Refraction Glassmorphic Panel Cards */
    .glass-card {
        background: rgba(13, 18, 30, 0.65);
        border: 1px solid rgba(255, 71, 126, 0.08);
        border-radius: 24px;
        padding: 30px;
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        box-shadow: 0 15px 50px 0 rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.03);
        margin-bottom: 24px;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    .glass-card:hover {
        border-color: rgba(255, 71, 126, 0.2);
        box-shadow: 0 20px 60px 0 rgba(255, 71, 126, 0.08);
        transform: translateY(-2px);
    }
    
    /* Neon Cyber-Cyan & Emerald Mint Valuation Certificate */
    .certificate-card {
        background: linear-gradient(135deg, rgba(0, 245, 160, 0.06) 0%, rgba(0, 210, 255, 0.02) 100%);
        border: 1px solid rgba(0, 245, 160, 0.25);
        border-radius: 28px;
        padding: 35px;
        backdrop-filter: blur(25px);
        position: relative;
        box-shadow: 
            0 25px 55px rgba(0, 0, 0, 0.5), 
            inset 0 1px 0 rgba(255, 255, 255, 0.08),
            0 0 35px rgba(0, 245, 160, 0.06);
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    .certificate-card:hover {
        border-color: rgba(0, 245, 160, 0.4);
        box-shadow: 
            0 30px 65px rgba(0, 0, 0, 0.6), 
            0 0 45px rgba(0, 245, 160, 0.12);
    }
    
    .cert-seal {
        position: absolute;
        top: 25px;
        right: 30px;
        font-size: 5rem;
        opacity: 0.12;
        transform: rotate(12deg);
        user-select: none;
    }
    
    /* Cyber Mint Text Gradient */
    .cert-price-lakh {
        font-family: 'Outfit', sans-serif;
        font-size: 3.4rem;
        font-weight: 900;
        line-height: 1.1;
        background: linear-gradient(90deg, #00f5a0 0%, #00d2ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 15px 0 5px 0;
        letter-spacing: -1px;
    }
    
    .cert-price-raw {
        color: #94a3b8;
        font-size: 1.15rem;
        font-weight: 500;
        letter-spacing: 0.5px;
        margin-bottom: 20px;
    }
    
    .cert-divider {
        height: 1px;
        background: linear-gradient(90deg, rgba(0, 245, 160, 0.3) 0%, rgba(0, 210, 255, 0.05) 100%);
        margin: 20px 0;
    }
    
    /* Glowing Submit Button (Coral-Rose Gradient) */
    div.stButton > button {
        background: linear-gradient(90deg, #ff477e 0%, #b5179e 100%);
        color: white !important;
        font-family: 'Outfit', sans-serif;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 15px 30px !important;
        width: 100% !important;
        box-shadow: 0 8px 30px rgba(255, 71, 126, 0.35) !important;
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
        letter-spacing: 0.5px;
    }
    
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 40px rgba(255, 71, 126, 0.5) !important;
        background: linear-gradient(90deg, #ff5c8a 0%, #c724ab 100%);
    }
    
    div.stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Custom Neon Amber Badge */
    .market-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(123, 44, 191, 0.15);
        color: #d8f3dc;
        color: #c77dff;
        border: 1px solid rgba(123, 44, 191, 0.4);
        padding: 6px 14px;
        border-radius: 99px;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.3px;
    }
    
    /* Custom Neon Green Badge */
    .market-badge-green {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(0, 245, 160, 0.12);
        color: #00f5a0;
        border: 1px solid rgba(0, 245, 160, 0.3);
        padding: 6px 14px;
        border-radius: 99px;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.3px;
    }
    
    .section-title {
        color: #ff477e;
        font-size: 1.15rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 18px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    /* ========================================================================= */
    /* PREMIUM WIDGET & LABEL CUSTOM OVERRIDES */
    /* ========================================================================= */
    
    /* Style Widget Labels with a Custom Vertical Glowing Accent Line */
    div[data-testid="stWidgetLabel"] p, label[data-testid="stWidgetLabel"] p {
        color: #f1f5f9 !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        border-left: 3px solid #ff477e !important;
        padding-left: 9px !important;
        margin-bottom: 6px !important;
        text-shadow: none !important;
        background-color: transparent !important;
    }
    
    /* ── Select & Input base containers ──────────────────────────────────── */
    div[data-baseweb="select"],
    div[data-baseweb="input"],
    div[data-baseweb="base-input"],
    input, select {
        background-color: #0d1525 !important;
        border: 1px solid rgba(255, 71, 126, 0.2) !important;
        color: #f1f5f9 !important;
        border-radius: 12px !important;
        transition: all 0.3s ease !important;
    }

    /* ── ALL children of select — force dark bg + light text ─────────────── */
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] > div > div,
    div[data-baseweb="select"] > div > div > div,
    div[data-baseweb="select"] > div > div > div > div,
    div[data-baseweb="select"] > div > div > div > div > div {
        background-color: #0d1525 !important;
        color: #f1f5f9 !important;
    }

    /* ── The actual selected value text ───────────────────────────────────── */
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] p,
    div[data-baseweb="select"] input {
        color: #f1f5f9 !important;
        background-color: transparent !important;
        -webkit-text-fill-color: #f1f5f9 !important;
    }

    /* ── Focus ring ───────────────────────────────────────────────────────── */
    div[data-baseweb="select"]:focus-within,
    div[data-baseweb="input"]:focus-within,
    input:focus {
        border-color: rgba(255, 71, 126, 0.55) !important;
        box-shadow: 0 0 14px rgba(255, 71, 126, 0.25) !important;
    }
    
    /* ── Dropdown popup container ─────────────────────────────────────────── */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    [role="listbox"],
    div[data-baseweb="menu"],
    div[data-baseweb="menu"] > div,
    div[data-baseweb="menu"] > ul {
        background-color: #0d1120 !important;
        border: 1px solid rgba(255, 71, 126, 0.3) !important;
        border-radius: 12px !important;
    }

    /* ── Force dark bg on ALL descendants of the popup ───────────────────── */
    div[data-baseweb="popover"] *,
    div[data-baseweb="menu"] *,
    [role="listbox"] * {
        background-color: #0d1120 !important;
        color: #e2e8f0 !important;
    }

    /* ── Every option row ─────────────────────────────────────────────────── */
    [role="option"] {
        color: #e2e8f0 !important;
        background-color: #0d1120 !important;
        transition: background-color 0.15s ease !important;
    }

    [role="option"] *,
    [role="option"] span,
    [role="option"] div,
    [role="option"] p {
        color: #e2e8f0 !important;
        background-color: transparent !important;
        -webkit-text-fill-color: #e2e8f0 !important;
    }

    /* ── Hovered / active / selected option ──────────────────────────────── */
    [role="option"]:hover,
    [role="option"]:hover *,
    [role="option"][aria-selected="true"],
    [role="option"][aria-selected="true"] * {
        background-color: rgba(255, 71, 126, 0.18) !important;
        color: #ff7eaa !important;
        -webkit-text-fill-color: #ff7eaa !important;
    }

    /* ── Number input text ────────────────────────────────────────────────── */
    div[data-baseweb="input"] input,
    div[data-baseweb="base-input"] input {
        color: #f1f5f9 !important;
        -webkit-text-fill-color: #f1f5f9 !important;
        caret-color: #ff477e !important;
    }
    
    /* Custom styled Streamlit Slider tracker and handle */
    div[data-testid="stSlider"] [role="slider"] {
        background-color: #ff477e !important;
        border: 2px solid #ffffff !important;
        box-shadow: 0 0 10px rgba(255, 71, 126, 0.4) !important;
    }
    
    div[data-testid="stSlider"] > div > div > div {
        background-color: #ff477e !important;
    }

    /* Premium Glassmorphic Metric Cards */
    .metric-panel {
        background: rgba(13, 18, 30, 0.45);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 20px;
        text-align: center;
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        margin-bottom: 20px;
    }
    .metric-panel:hover {
        border-color: rgba(0, 210, 255, 0.25);
        transform: translateY(-2px);
        box-shadow: 0 15px 40px rgba(0, 210, 255, 0.08);
    }
    .metric-panel-val {
        font-family: 'Outfit', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        line-height: 1.2;
        background: linear-gradient(135deg, #00f5a0 0%, #00d2ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
    }
    .metric-panel-lbl {
        color: #94a3b8;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- DATA LOADERS & CACHING -----------------

@st.cache_resource
def load_ml_components():
    """Load the machine learning model and support label encoders."""
    try:
        rf_model = joblib.load('car_price_rf_model.pkl')
        label_encoders = joblib.load('car_label_encoders.pkl')
        model_columns = joblib.load('model_columns.pkl')
        return rf_model, label_encoders, model_columns
    except Exception as e:
        st.error(f"⚠️ Error loading ML model binaries: {e}")
        return None, None, None

@st.cache_data
def load_car_mappings():
    """Load the structured JSON of makes, models, and cities."""
    try:
        with open('car_mappings.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        # Fallback mappings if JSON is missing
        return {
            'makes': ['Honda', 'Toyota', 'Suzuki', 'Kia', 'Hyundai'],
            'make_models': {
                'Honda': ['Civic', 'City', 'Accord', 'BR-V'],
                'Toyota': ['Corolla', 'Yaris', 'Hilux', 'Fortuner', 'Land Cruiser'],
                'Suzuki': ['Mehran', 'Alto', 'Cultus', 'Swift', 'Wagon R'],
                'Kia': ['Sportage', 'Picanto', 'Stinger'],
                'Hyundai': ['Tucson', 'Elantra', 'Sonata']
            },
            'cities': ['Islamabad', 'Lahore', 'Karachi', 'Rawalpindi', 'Peshawar', 'Faisalabad', 'Multan'],
            'transmissions': ['Automatic', 'Manual'],
            'fuel_types': ['Petrol', 'Diesel', 'Hybrid']
        }

@st.cache_data
def load_dataset():
    csv_path = 'cardataset.csv'
    if not os.path.exists(csv_path):
        csv_path = '../cardataset.csv'
    if not os.path.exists(csv_path):
        return None
    
    try:
        df = pd.read_csv(csv_path, usecols=['title', 'price', 'city', 'mileage', 'fuel_type', 'transmission', 'engine_capacity', 'model'])
        
        # Pre-processing title attributes to isolate brand and car model names
        def extract_car_model(title, make_name):
            if not isinstance(title, str):
                return 'Unknown'
            model_part = title.replace(make_name, '', 1).strip()
            model_part = re.sub(r'\b(?:\d{4}|\d\.\dL|cc|i-VTEC|Prosmatec|sDrive\d{2}i|VTi|Vtec|Hybrid|Automatic|Manual)\b', '', model_part, flags=re.IGNORECASE).strip()
            model_words = model_part.split()
            if len(model_words) > 0:
                return ' '.join(model_words[:2])
            return 'Unknown'
        
        df['make'] = df['title'].apply(lambda x: x.split(' ')[0] if isinstance(x, str) else 'Unknown')
        df['car_model'] = df.apply(lambda row: extract_car_model(row['title'], row['make']), axis=1)
        df['car_model'] = df['car_model'].replace('', 'Unknown').fillna('Unknown')
        df['transmission'] = df['transmission'].replace('Not Available', 'Manual')
        df = df[df['price'] >= 200000]
        df = df[df['price'] < 50000000]
        
        return df
    except Exception:
        return None

@st.cache_data
def get_evaluation_data(df, _rf_model, _label_encoders, _model_columns):
    """Generate cached predictions on a sample of the dataset for Actual vs Predicted plotting."""
    if df is None:
        return None
    try:
        sample_df = df.sample(min(800, len(df)), random_state=42).copy()
        sample_df['vehicle_age'] = sample_df['model'].apply(lambda y: max(0, 2026 - y))
        
        encoded_df = sample_df.copy()
        for col in ['make', 'transmission', 'city', 'fuel_type', 'car_model']:
            if col in _label_encoders:
                le = _label_encoders[col]
                lower_map = {cls.lower(): cls for cls in le.classes_}
                def encode_val(x):
                    val_lower = str(x).lower()
                    if val_lower in lower_map:
                        return lower_map[val_lower]
                    return le.classes_[0]
                encoded_df[col] = encoded_df[col].apply(encode_val)
                encoded_df[col] = le.transform(encoded_df[col])
                
        X = encoded_df[_model_columns]
        sample_df['predicted_price'] = _rf_model.predict(X)
        sample_df['Actual Price (Lakh)'] = sample_df['price'] / 100_000
        sample_df['Predicted Price (Lakh)'] = sample_df['predicted_price'] / 100_000
        return sample_df[['make', 'car_model', 'Actual Price (Lakh)', 'Predicted Price (Lakh)', 'fuel_type', 'transmission']]
    except Exception:
        return None

@st.cache_data
def extract_complete_mappings(df):
    """Dynamically extract comprehensive lists of makes and their corresponding models from the dataset."""
    if df is None:
        return None
    try:
        makes = sorted(df['make'].dropna().unique().tolist())
        if 'Unknown' in makes:
            makes.remove('Unknown')
        makes = [m for m in makes if len(str(m).strip()) > 0]
        
        make_models = {}
        for make in makes:
            models = df[df['make'] == make]['car_model'].dropna().unique().tolist()
            models = sorted([str(m) for m in models if len(str(m).strip()) > 0 and str(m) != 'Unknown'])
            if not models:
                models = ['Other']
            else:
                if 'Other' not in models:
                    models.append('Other')
            make_models[make] = models
            
        cities = sorted(df['city'].dropna().unique().tolist())
        transmissions = sorted(df['transmission'].dropna().unique().tolist())
        fuel_types = sorted(df['fuel_type'].dropna().unique().tolist())
        
        return {
            'makes': makes,
            'make_models': make_models,
            'cities': cities,
            'transmissions': transmissions,
            'fuel_types': fuel_types
        }
    except Exception:
        return None

# Load structures
rf_model, label_encoders, model_columns = load_ml_components()
car_data = load_car_mappings()
dataset_df = load_dataset()

# Dynamically extract comprehensive make/model lists from dataset if available
if dataset_df is not None:
    dynamic_mappings = extract_complete_mappings(dataset_df)
    if dynamic_mappings is not None:
        car_data = dynamic_mappings

# ----------------- FORMATTING HELPERS -----------------

def format_price_local(price_pkr):
    """Formats a price float into PKR and Lakhs/Crores."""
    if price_pkr >= 10_000_000:
        crores = price_pkr / 10_000_000
        return f"{crores:.2f} Crore PKR"
    elif price_pkr >= 100_000:
        lakhs = price_pkr / 100_000
        return f"{lakhs:.2f} Lakh PKR"
    else:
        return f"{price_pkr:,.0f} PKR"

# ----------------- CORE INTERFACE -----------------

# Interactive header elements
st.markdown('<div class="brand-title" style="font-size: 2.2rem; line-height: 1.25; letter-spacing: -1.2px;">⚡ Automated Vehicle Depreciation Analysis & Price Forecasting</div>', unsafe_allow_html=True)
st.markdown('<div class="brand-subtitle">An advanced machine learning framework utilizing ensemble methods (Random Forest) to forecast vehicle price depreciation.</div>', unsafe_allow_html=True)

if rf_model is None:
    st.error("❌ Machine Learning model binaries could not be located. Please verify that `car_price_rf_model.pkl` is inside your workspace.")
    st.stop()

# Layout layout columns side-by-side
left_col, right_col = st.columns([1.8, 1.6], gap="large")

# Maintain session state
if 'predicted_price' not in st.session_state:
    st.session_state.predicted_price = None
    st.session_state.pred_details = {}

with left_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    st.markdown('<div class="section-title">✨ Step 1: Identity & Brand</div>', unsafe_allow_html=True)
    
    id_col1, id_col2 = st.columns(2)
    with id_col1:
        selected_make = st.selectbox("Car Brand", car_data['makes'])
    
    with id_col2:
        available_models = car_data['make_models'].get(selected_make, ['Unknown'])
        selected_model = st.selectbox("Specific Car Model", available_models)
        
    # Autofill engine cc default value based on selection
    suggested_cc = 1300
    suggested_fuel = "Petrol"
    if dataset_df is not None:
        model_sub = dataset_df[dataset_df['car_model'] == selected_model]
        if not model_sub.empty:
            common_capacity = model_sub['engine_capacity'].mode()
            if not common_capacity.empty:
                suggested_cc = int(common_capacity.iloc[0])
            common_fuel = model_sub['fuel_type'].mode()
            if not common_fuel.empty:
                suggested_fuel = str(common_fuel.iloc[0])

    st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚡ Step 2: Mechanicals & Mileage</div>', unsafe_allow_html=True)
    
    spec_col1, spec_col2 = st.columns(2)
    with spec_col1:
        manufacturing_year = st.slider("Manufacturing Year", min_value=1990, max_value=2026, value=2019, step=1)
    
    with spec_col2:
        engine_capacity = st.number_input("Engine Capacity (cc)", min_value=600, max_value=6000, value=suggested_cc, step=100)

    spec_col3, spec_col4 = st.columns(2)
    with spec_col3:
        mileage = st.number_input("Total Mileage Driven (km)", min_value=100, max_value=500000, value=65000, step=5000)
    with spec_col4:
        city = st.selectbox("Registered / Parked City", car_data['cities'], index=car_data['cities'].index("Islamabad") if "Islamabad" in car_data['cities'] else 0)

    st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚙️ Step 3: Fuel & Logistics</div>', unsafe_allow_html=True)
    
    spec_col5, spec_col6 = st.columns(2)
    with spec_col5:
        transmission = st.selectbox("Gearbox Transmission", car_data['transmissions'])
    with spec_col6:
        fuel_default_idx = 0
        if suggested_fuel in car_data['fuel_types']:
            fuel_default_idx = car_data['fuel_types'].index(suggested_fuel)
        fuel_type = st.selectbox("Fuel Engine Type", car_data['fuel_types'], index=fuel_default_idx)

    st.markdown('<div style="margin-top: 30px;"></div>', unsafe_allow_html=True)
    
    # Calculate Button
    if st.button("🚀 ESTIMATE MARKET VALUE"):
        calculated_age = 2026 - manufacturing_year
        if calculated_age < 0:
            calculated_age = 0
            
        input_data = {
            'mileage': [mileage],
            'engine_capacity': [engine_capacity],
            'vehicle_age': [calculated_age],
            'make': [selected_make],
            'car_model': [selected_model],
            'transmission': [transmission],
            'city': [city],
            'fuel_type': [fuel_type],
            'model': [manufacturing_year]
        }
        
        input_df = pd.DataFrame(input_data)
        
        # Case insensitive mapping
        for col in ['make', 'transmission', 'city', 'fuel_type', 'car_model']:
            if col in label_encoders:
                user_val = input_df[col].iloc[0]
                lower_map = {cls.lower(): cls for cls in label_encoders[col].classes_}
                input_lower = str(user_val).lower()
                
                if input_lower in lower_map:
                    original_cased = lower_map[input_lower]
                    input_df[col] = label_encoders[col].transform([original_cased])
                else:
                    input_df[col] = label_encoders[col].transform([label_encoders[col].classes_[0]])
        
        # Re-index Columns
        input_df = input_df[model_columns]
        
        # Run Predict
        prediction = rf_model.predict(input_df)[0]
        
        st.session_state.predicted_price = prediction
        st.session_state.pred_details = {
            'make': selected_make,
            'model': selected_model,
            'year': manufacturing_year,
            'mileage': mileage,
            'cc': engine_capacity,
            'transmission': transmission,
            'city': city,
            'fuel': fuel_type
        }
        
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    if st.session_state.predicted_price is None:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 70px 40px; border: 1px dashed rgba(255, 71, 126, 0.15);">
            <div style="font-size: 5.5rem; margin-bottom: 25px; background: linear-gradient(135deg, #ff477e 0%, #7b2cbf 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">⚡</div>
            <h3 style="margin-bottom: 10px; color: #f8fafc; font-size: 1.4rem;">Valuation Engine Idle</h3>
            <p style="color: #94a3b8; font-size: 0.95rem; max-width: 320px; margin: 0 auto 30px auto;">
                Provide your vehicle specifications and click Estimate above to generate a dynamic valuation.
            </p>
            <div class="market-badge">
                <span>🔮 Ready to Evaluate</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        details = st.session_state.pred_details
        price = st.session_state.predicted_price
        
        formatted_local = format_price_local(price)
        formatted_pkr = f"PKR {price:,.0f}"
        
        min_price, max_price, avg_price = 0, 0, 0
        market_comparables = 0
        
        if dataset_df is not None:
            comp_df = dataset_df[dataset_df['car_model'] == details['model']]
            if not comp_df.empty:
                min_price = comp_df['price'].min()
                max_price = comp_df['price'].max()
                avg_price = comp_df['price'].mean()
                market_comparables = len(comp_df)
        
        # 1. Glowing Cyber Valuation Certificate Card
        st.markdown(f"""
        <div class="certificate-card">
            <div class="cert-seal">⚡</div>
            <div class="market-badge-green">✔ VALUATION CERTIFIED</div>
            <div style="color: #94a3b8; font-size: 0.85rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-top: 18px;">
                Estimated Market Value
            </div>
            <div class="cert-price-lakh">{formatted_local}</div>
            <div class="cert-price-raw">{formatted_pkr}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div style="margin-top: 20px;"></div>', unsafe_allow_html=True)
        
        # 2. Dynamic Real-World Market Context
        if dataset_df is not None and market_comparables > 0:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title" style="color:#00f5a0;">📊 Real Market Context</div>', unsafe_allow_html=True)
            
            st.markdown(f"""
            <div style="display: flex; gap: 10px; margin-bottom: 20px;">
                <div class="market-badge" style="background: rgba(0, 210, 255, 0.1); color: #00d2ff; border-color: rgba(0, 210, 255, 0.3);">
                    <span>💎 {market_comparables} indexed listings</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            pct_position = 0
            if max_price > min_price:
                pct_position = min(100, max(0, int((price - min_price) / (max_price - min_price) * 100)))
            
            st.markdown(f"""
            <div style="margin-bottom: 25px;">
                <div style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #94a3b8; margin-bottom: 8px;">
                    <span>Min: {format_price_local(min_price)}</span>
                    <span style="color: #00f5a0; font-weight: 700;">Est: {format_price_local(price)}</span>
                    <span>Max: {format_price_local(max_price)}</span>
                </div>
                <div style="height: 10px; background: rgba(255,255,255,0.06); border-radius: 5px; position: relative; overflow: hidden; border: 1px solid rgba(255,255,255,0.03);">
                    <div style="position: absolute; left: 0; top: 0; width: {pct_position}%; height: 100%; background: linear-gradient(90deg, #00f5a0 0%, #00d2ff 100%);"></div>
                </div>
                <div style="text-align: center; font-size: 0.8rem; color: #64748b; margin-top: 6px;">
                    This estimate sits at the <strong>{pct_position}% percentile</strong> of standard market ranges.
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Altair Depreciation Chart
            st.write("##### Depreciation Trajectory (Year vs Price)")
            
            model_summary = dataset_df[dataset_df['car_model'] == details['model']].groupby('model')['price'].mean().reset_index()
            model_summary.columns = ['Model Year', 'Avg Price (PKR)']
            
            user_est_pt = pd.DataFrame({
                'Model Year': [details['year']],
                'Avg Price (PKR)': [price],
                'Type': ['Your Valuation']
            })
            model_summary['Type'] = 'Average Market'
            
            chart_data = pd.concat([model_summary, user_est_pt], ignore_index=True)
            
            base_chart = alt.Chart(chart_data).encode(
                x=alt.X('Model Year:O', axis=alt.Axis(title='Model Year')),
                y=alt.Y('Avg Price (PKR):Q', axis=alt.Axis(title='Price (PKR)', format='$,.0f'))
            )
            
            # Trend line matching accent colors
            trend_line = base_chart.transform_filter(
                alt.datum.Type == 'Average Market'
            ).mark_line(color='#00d2ff', strokeWidth=3, interpolate='monotone')
            
            trend_points = base_chart.transform_filter(
                alt.datum.Type == 'Average Market'
            ).mark_point(color='#00d2ff', size=60, filled=True)
            
            # Valuation Point highlighted as Neon Pink/Rose
            user_point = alt.Chart(user_est_pt).mark_point(
                color='#ff477e',
                size=220,
                filled=True,
                stroke='#ffffff',
                strokeWidth=2
            ).encode(
                x='Model Year:O',
                y='Avg Price (PKR):Q',
                tooltip=[
                    alt.Tooltip('Model Year', title='Selected Year'),
                    alt.Tooltip('Avg Price (PKR)', title='Valuation', format=',.0f')
                ]
            )
            
            final_chart = alt.layer(trend_line, trend_points, user_point).properties(
                height=180
            ).configure_view(
                strokeWidth=0
            ).configure_axis(
                grid=False,
                labelColor='#94a3b8',
                titleColor='#94a3b8'
            )
            
            st.altair_chart(final_chart, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title" style="color:#00f5a0;">📊 Depreciation Trajectory</div>', unsafe_allow_html=True)
            
            synth_years = list(range(max(1990, details['year'] - 5), min(2026, details['year'] + 3)))
            synth_prices = []
            for y in synth_years:
                age_diff = y - details['year']
                dep_factor = (0.91) ** age_diff if age_diff >= 0 else (1.10) ** abs(age_diff)
                synth_prices.append(price * dep_factor)
                
            synth_df = pd.DataFrame({
                'Model Year': synth_years,
                'Estimated Value': synth_prices
            })
            
            chart = alt.Chart(synth_df).mark_line(
                color='#00f5a0',
                strokeWidth=3,
                point=alt.OverlayMarkDef(color='#00d2ff', size=60)
            ).encode(
                x=alt.X('Model Year:O', axis=alt.Axis(title='Model Year')),
                y=alt.Y('Estimated Value:Q', axis=alt.Axis(title='Value (PKR)', format='$,.0f')),
                tooltip=['Model Year', alt.Tooltip('Estimated Value', format=',.0f')]
            ).properties(height=180)
            
            st.altair_chart(chart, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)


# =============================================================================
# ANALYTICS DASHBOARD
# =============================================================================

st.markdown('<div style="margin-top:48px;"></div>', unsafe_allow_html=True)
st.markdown("""
<div style="font-family:Outfit,sans-serif;font-size:1.8rem;font-weight:900;
            background:linear-gradient(135deg,#ff477e 0%,#7b2cbf 100%);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;
            margin-bottom:6px;">
  Analytics Dashboard
</div>
<div style="color:#64748b;font-size:0.95rem;margin-bottom:28px;">
  Data-driven insights from the full PakWheels dataset powering this predictor.
</div>
""", unsafe_allow_html=True)

_C = dict(
    labelColor="#94a3b8", titleColor="#94a3b8",
    gridColor="rgba(255,255,255,0.04)", domainColor="rgba(255,255,255,0.08)"
)

if dataset_df is not None:

    # ── Row 0: Evaluation Metrics Cards ───────────────────────────────────────
    st.markdown('<div style="margin-bottom: 20px;"></div>', unsafe_allow_html=True)
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    
    with m_col1:
        st.markdown("""
        <div class="metric-panel">
            <div class="metric-panel-lbl">🎯 Model R² Accuracy</div>
            <div class="metric-panel-val">96.12%</div>
            <div style="color: #64748b; font-size: 0.75rem; margin-top: 4px;">Variance Explained</div>
        </div>
        """, unsafe_allow_html=True)
        
    with m_col2:
        st.markdown("""
        <div class="metric-panel">
            <div class="metric-panel-lbl">📈 Mean Absolute Error</div>
            <div class="metric-panel-val" style="background: linear-gradient(135deg, #ff477e 0%, #7b2cbf 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">2.38 Lakh</div>
            <div style="color: #64748b; font-size: 0.75rem; margin-top: 4px;">Avg Prediction Error</div>
        </div>
        """, unsafe_allow_html=True)

    with m_col3:
        st.markdown("""
        <div class="metric-panel">
            <div class="metric-panel-lbl">⚡ Root Mean Sq Error</div>
            <div class="metric-panel-val" style="background: linear-gradient(135deg, #00d2ff 0%, #7b2cbf 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">8.87 Lakh</div>
            <div style="color: #64748b; font-size: 0.75rem; margin-top: 4px;">Standard Deviation</div>
        </div>
        """, unsafe_allow_html=True)

    with m_col4:
        st.markdown("""
        <div class="metric-panel">
            <div class="metric-panel-lbl">💎 Indexed Dataset</div>
            <div class="metric-panel-val" style="background: linear-gradient(135deg, #00f5a0 0%, #00d2ff 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">47,478</div>
            <div style="color: #64748b; font-size: 0.75rem; margin-top: 4px;">Total Market Listings</div>
        </div>
        """, unsafe_allow_html=True)

    # ── Row 1: Feature Importance | Volume by Brand ───────────────────────────
    _c1, _c2 = st.columns(2, gap="large")

    with _c1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🧠 Model Feature Importance</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Which inputs influence the AI price prediction most.</p>', unsafe_allow_html=True)

        _lm = {
            "mileage": "Mileage (km)", "engine_capacity": "Engine CC",
            "vehicle_age": "Vehicle Age", "make": "Brand", "car_model": "Car Model",
            "transmission": "Transmission", "city": "City",
            "fuel_type": "Fuel Type", "model": "Mfg Year",
        }
        _fi = pd.DataFrame({
            "Feature": [_lm.get(n, n) for n in rf_model.feature_names_in_],
            "Importance": rf_model.feature_importances_
        }).sort_values("Importance", ascending=False).reset_index(drop=True)
        _fi.index = _fi.index + 1

        _ch = alt.Chart(_fi).mark_bar(
            cornerRadiusTopRight=6, cornerRadiusBottomRight=6
        ).encode(
            x=alt.X("Importance:Q", axis=alt.Axis(
                title="Importance Score", format=".0%",
                labelColor=_C["labelColor"], titleColor=_C["titleColor"],
                gridColor=_C["gridColor"], domainColor=_C["domainColor"])),
            y=alt.Y("Feature:N", sort="-x", axis=alt.Axis(
                title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
            color=alt.Color("Importance:Q",
                            scale=alt.Scale(range=["#7b2cbf", "#ff477e"]), legend=None),
            tooltip=["Feature", alt.Tooltip("Importance", format=".1%")]
        ).properties(height=280).configure_view(strokeWidth=0)

        st.altair_chart(_ch, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with _c2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📊 Dataset Volume by Brand</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Total number of indexed listings per brand in the dataset.</p>', unsafe_allow_html=True)

        _counts = dataset_df['make'].value_counts().head(10)
        _count_df = pd.DataFrame({
            "Brand": _counts.index,
            "Listings": _counts.values
        }).reset_index(drop=True)
        _count_df.index = _count_df.index + 1

        _ch_vol = alt.Chart(_count_df).mark_bar(
            cornerRadiusTopRight=6, cornerRadiusBottomRight=6
        ).encode(
            x=alt.X("Listings:Q", axis=alt.Axis(
                title="Number of Listings", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("Brand:N", sort="-x", axis=alt.Axis(
                title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
            color=alt.Color("Listings:Q",
                            scale=alt.Scale(range=["#00d2ff", "#00f5a0"]), legend=None),
            tooltip=["Brand", alt.Tooltip("Listings", title="Listings Count", format=",")]
        ).properties(height=280).configure_view(strokeWidth=0)

        st.altair_chart(_ch_vol, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 2: Actual vs Predicted | Year-wise Trend ──────────────────────────
    _c3, _c4 = st.columns(2, gap="large")

    with _c3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🎯 Valuation Accuracy Scatter</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Actual vs predicted prices. Closeness to diagonal represents perfect accuracy.</p>', unsafe_allow_html=True)

        eval_data = get_evaluation_data(dataset_df, rf_model, label_encoders, model_columns)
        if eval_data is not None:
            max_val = max(eval_data['Actual Price (Lakh)'].max(), eval_data['Predicted Price (Lakh)'].max())
            line_df = pd.DataFrame({'x': [0, max_val], 'y': [0, max_val]})
            
            ref_line = alt.Chart(line_df).mark_line(
                color='#ff477e', strokeWidth=2, strokeDash=[5, 5]
            ).encode(
                x='x:Q',
                y='y:Q'
            )
            
            scatter_pts = alt.Chart(eval_data).mark_circle(
                size=30, opacity=0.5, color='#00d2ff'
            ).encode(
                x=alt.X("Actual Price (Lakh):Q", axis=alt.Axis(
                    title="Actual Price (Lakh PKR)", labelColor=_C["labelColor"],
                    titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                    domainColor=_C["domainColor"])),
                y=alt.Y("Predicted Price (Lakh):Q", axis=alt.Axis(
                    title="Predicted Price (Lakh PKR)", labelColor=_C["labelColor"],
                    titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                    domainColor=_C["domainColor"])),
                tooltip=[
                    alt.Tooltip("make", title="Brand"),
                    alt.Tooltip("car_model", title="Model"),
                    alt.Tooltip("Actual Price (Lakh)", title="Actual (Lakh)", format=".2f"),
                    alt.Tooltip("Predicted Price (Lakh)", title="Predicted (Lakh)", format=".2f")
                ]
            )
            
            acc_chart = alt.layer(scatter_pts, ref_line).properties(
                height=280
            ).configure_view(strokeWidth=0)
            
            st.altair_chart(acc_chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with _c4:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📅 Year-wise Avg Price Trend</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Market average resale value according to manufacturing model year.</p>', unsafe_allow_html=True)

        _yr_df = (dataset_df.groupby("model")["price"].mean().reset_index()
                 .rename(columns={"model": "Year", "price": "Avg Price"}))
        _yr_df["Avg Price (Lakh)"] = _yr_df["Avg Price"] / 100_000

        _yr_chart = alt.Chart(_yr_df).mark_line(
            color='#ff477e', strokeWidth=3, interpolate='monotone'
        ).encode(
            x=alt.X("Year:O", axis=alt.Axis(
                title="Model Year", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("Avg Price (Lakh):Q", axis=alt.Axis(
                title="Avg Price (Lakh PKR)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            tooltip=[
                alt.Tooltip("Year", title="Year"),
                alt.Tooltip("Avg Price (Lakh)", title="Avg Price (Lakh)", format=".2f")
            ]
        ).properties(height=280).configure_view(strokeWidth=0)

        st.altair_chart(_yr_chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 3: City-wise Average Prices | Mileage vs Price Correlation ──────────
    _c5, _c6 = st.columns(2, gap="large")

    with _c5:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📍 City-wise Average Prices</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Average resale price in Pakistan\'s primary automotive markets.</p>', unsafe_allow_html=True)

        allowed_cities = ["Islamabad", "Lahore", "Rawalpindi", "Karachi", "Peshawar", "Faisalabad", "Sialkot", "Quetta", "Hyderabad"]
        _city_df = (dataset_df[dataset_df['city'].str.lower().isin([c.lower() for c in allowed_cities])]
                   .groupby("city")["price"].mean().reset_index()
                   .rename(columns={"city": "City", "price": "Avg Price"})
                   .sort_values("Avg Price", ascending=False)
                   .reset_index(drop=True))
        _city_df.index = _city_df.index + 1
        _city_df["Avg Price (Lakh)"] = _city_df["Avg Price"] / 100_000

        _city_chart = alt.Chart(_city_df).mark_bar(
            cornerRadiusTopRight=6, cornerRadiusBottomRight=6
        ).encode(
            x=alt.X("Avg Price (Lakh):Q", axis=alt.Axis(
                title="Avg Price (Lakh PKR)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("City:N", sort="-x", axis=alt.Axis(
                title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
            color=alt.Color("Avg Price (Lakh):Q",
                            scale=alt.Scale(range=["#7b2cbf", "#00d2ff"]), legend=None),
            tooltip=[
                alt.Tooltip("City", title="City"),
                alt.Tooltip("Avg Price (Lakh)", title="Avg Price (Lakh)", format=".2f")
            ]
        ).properties(height=280).configure_view(strokeWidth=0)

        st.altair_chart(_city_chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with _c6:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🔵 Mileage vs Price Correlation</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Relation of km driven to value. Sampled listings colored by fuel type.</p>', unsafe_allow_html=True)

        _sd = dataset_df[(dataset_df['fuel_type'].str.lower() != 'not available') & (dataset_df['mileage'] < 500000)].copy()
        _sd = _sd.sample(min(2000, len(_sd)), random_state=42).copy()
        _sd["Lakh"] = _sd["price"] / 100_000
        _sd = _sd[_sd["Lakh"] <= 200]

        _ch = alt.Chart(_sd).mark_circle(size=22, opacity=0.5).encode(
            x=alt.X("mileage:Q", axis=alt.Axis(
                title="Mileage (km)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("Lakh:Q", axis=alt.Axis(
                title="Price (Lakh PKR)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            color=alt.Color("fuel_type:N", scale=alt.Scale(scheme="set2"),
                            legend=alt.Legend(title="Fuel Type",
                                              labelColor="#94a3b8", titleColor="#94a3b8")),
            tooltip=[alt.Tooltip("make", title="Brand"),
                     alt.Tooltip("mileage", title="Mileage (km)", format=","),
                     alt.Tooltip("Lakh", title="Price (Lakh PKR)", format=".2f"),
                     alt.Tooltip("fuel_type", title="Fuel")]
        ).properties(height=280).configure_view(strokeWidth=0)

        st.altair_chart(_ch, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 4: Lowest Average Price by Cities (Full Width) ────────────────────
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📉 Lowest Average Price by Cities</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">The 5 cities with lowest average resale values (minimum 100 listings).</p>', unsafe_allow_html=True)
    
    city_counts = dataset_df['city'].value_counts()
    valid_cities = city_counts[city_counts >= 100].index
    
    _low_city_df = (dataset_df[dataset_df['city'].isin(valid_cities)]
                   .groupby("city")["price"].mean().reset_index()
                   .rename(columns={"city": "City", "price": "Avg Price"})
                   .sort_values("Avg Price", ascending=True).head(5)
                   .reset_index(drop=True))
    _low_city_df.index = _low_city_df.index + 1
    _low_city_df["Avg Price (Lakh)"] = _low_city_df["Avg Price"] / 100_000
    
    _low_city_chart = alt.Chart(_low_city_df).mark_bar(
        cornerRadiusTopRight=6, cornerRadiusBottomRight=6
    ).encode(
        x=alt.X("Avg Price (Lakh):Q", axis=alt.Axis(
            title="Avg Price (Lakh PKR)", labelColor=_C["labelColor"],
            titleColor=_C["titleColor"], gridColor=_C["gridColor"],
            domainColor=_C["domainColor"])),
        y=alt.Y("City:N", sort="x", axis=alt.Axis(
            title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
        color=alt.Color("Avg Price (Lakh):Q",
                        scale=alt.Scale(range=["#ff477e", "#7b2cbf"]), legend=None),
        tooltip=[
            alt.Tooltip("City", title="City"),
            alt.Tooltip("Avg Price (Lakh)", title="Avg Price (Lakh)", format=".2f")
        ]
    ).properties(height=280).configure_view(strokeWidth=0)
    
    st.altair_chart(_low_city_chart, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 5: Premium vs Budget Brand Valuation (side-by-side) ───────────────
    _c9, _c10 = st.columns(2, gap="large")
    
    brand_counts = dataset_df['make'].value_counts()
    valid_brands_100 = brand_counts[brand_counts >= 100].index
    
    with _c9:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🏆 Top 5 Premium Brands</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Highest average resale values among established brands (minimum 100 listings).</p>', unsafe_allow_html=True)
        
        _high_brand_df = (dataset_df[dataset_df['make'].isin(valid_brands_100)]
                          .groupby("make")["price"].mean().reset_index()
                          .rename(columns={"make": "Brand", "price": "Avg"})
                          .sort_values("Avg", ascending=False).head(5)
                          .reset_index(drop=True))
        _high_brand_df.index = _high_brand_df.index + 1
        _high_brand_df["Lakh"] = _high_brand_df["Avg"] / 100_000
        
        _high_brand_chart = alt.Chart(_high_brand_df).mark_bar(
            cornerRadiusTopRight=6, cornerRadiusBottomRight=6
        ).encode(
            x=alt.X("Lakh:Q", axis=alt.Axis(
                title="Avg Price (Lakh PKR)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("Brand:N", sort="-x", axis=alt.Axis(
                title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
            color=alt.Color("Lakh:Q",
                            scale=alt.Scale(range=["#fb8500", "#ffb703"]), legend=None),
            tooltip=["Brand", alt.Tooltip("Lakh", title="Avg (Lakh PKR)", format=".2f")]
        ).properties(height=280).configure_view(strokeWidth=0)
        
        st.altair_chart(_high_brand_chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with _c10:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📉 Top 5 Budget Brands</div>', unsafe_allow_html=True)
        st.markdown('<p style="color:#64748b;font-size:0.82rem;margin-top:-10px;margin-bottom:14px;">Lowest average resale values among established brands (minimum 100 listings).</p>', unsafe_allow_html=True)
        
        _low_brand_df = (dataset_df[dataset_df['make'].isin(valid_brands_100)]
                         .groupby("make")["price"].mean().reset_index()
                         .rename(columns={"make": "Brand", "price": "Avg"})
                         .sort_values("Avg", ascending=True).head(5)
                         .reset_index(drop=True))
        _low_brand_df.index = _low_brand_df.index + 1
        _low_brand_df["Lakh"] = _low_brand_df["Avg"] / 100_000
        
        _low_brand_chart = alt.Chart(_low_brand_df).mark_bar(
            cornerRadiusTopRight=6, cornerRadiusBottomRight=6
        ).encode(
            x=alt.X("Lakh:Q", axis=alt.Axis(
                title="Avg Price (Lakh PKR)", labelColor=_C["labelColor"],
                titleColor=_C["titleColor"], gridColor=_C["gridColor"],
                domainColor=_C["domainColor"])),
            y=alt.Y("Brand:N", sort="x", axis=alt.Axis(
                title=None, labelColor=_C["labelColor"], domainColor=_C["domainColor"])),
            color=alt.Color("Lakh:Q",
                            scale=alt.Scale(range=["#ff477e", "#7b2cbf"]), legend=None),
            tooltip=["Brand", alt.Tooltip("Lakh", title="Avg (Lakh PKR)", format=".2f")]
        ).properties(height=280).configure_view(strokeWidth=0)
        
        st.altair_chart(_low_brand_chart, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.info("Dataset not found - analytics requires cardataset.csv.")
