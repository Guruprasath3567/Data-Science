import streamlit as st

# Set page config - MUST be the first Streamlit command
st.set_page_config(
    page_title="AI Prediction Hub",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
    <style>
    /* Main background gradient */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    }

    [data-testid="stSidebar"] .css-1d391kg {
        color: white;
    }

    /* Card styling */
    .card {
        background: rgba(255, 255, 255, 0.95);
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        margin: 20px 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Title styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: white;
        text-align: center;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: fadeInDown 1s;
    }

    .subtitle {
        font-size: 1.3rem;
        color: rgba(255, 255, 255, 0.9);
        text-align: center;
        margin-bottom: 40px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }

    /* Feature card */
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 25px;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin: 15px 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }

    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
    }

    .feature-icon {
        font-size: 3rem;
        margin-bottom: 15px;
    }

    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 10px;
    }

    .feature-desc {
        font-size: 1rem;
        opacity: 0.9;
    }

    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 12px 30px;
        border-radius: 25px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }

    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        color: #667eea;
        font-weight: 700;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.9);
        padding: 20px;
        border-radius: 10px;
        border: 2px dashed #667eea;
    }

    /* Dataframe styling */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
    }

    /* Animation */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Success/Warning/Error boxes */
    .stSuccess, .stWarning, .stError {
        border-radius: 10px;
        padding: 15px;
    }

    /* Sidebar navigation */
    .css-1d391kg p {
        font-size: 1.1rem;
        font-weight: 500;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    </style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("<h1 style='color: white; text-align: center;'>📊 AI Prediction Hub</h1>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
        <div style='color: rgba(255,255,255,0.9); padding: 10px;'>
            <p style='font-size: 0.95rem; text-align: center;'>
                Navigate using the pages above to access different prediction models.
            </p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
        <div style='color: rgba(255,255,255,0.7); text-align: center; padding: 20px;'>
            <p style='font-size: 0.9rem;'>Powered by AI & ML</p>
            <p style='font-size: 0.8rem;'>© 2025 Prediction Hub</p>
        </div>
    """, unsafe_allow_html=True)

# Home Page
st.markdown("<h1 class='main-title'>🚀 AI Prediction Hub</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Harness the Power of Machine Learning for Accurate Predictions</p>", unsafe_allow_html=True)

# Welcome section
st.markdown("""
    <div class='card'>
        <h2 style='color: #667eea; text-align: center;'>Welcome to Your Prediction Platform</h2>
        <p style='text-align: center; font-size: 1.1rem; color: #555;'>
            Transform your data into actionable insights with our advanced machine learning models.
            Upload your datasets and get instant predictions with just a few clicks!
        </p>
    </div>
""", unsafe_allow_html=True)

# Feature cards
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>📈</div>
            <div class='feature-title'>Stock Prediction</div>
            <div class='feature-desc'>
                Predict stock market trends and prices using historical data.
                Upload your stock dataset and train custom ML models.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>💰</div>
            <div class='feature-title'>Price Prediction</div>
            <div class='feature-desc'>
                Forecast product prices and market values with precision.
                Leverage machine learning for accurate pricing strategies.
            </div>
        </div>
    """, unsafe_allow_html=True)

# How it works section
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
    <div class='card'>
        <h2 style='color: #667eea; text-align: center; margin-bottom: 30px;'>🎯 How It Works</h2>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;'>
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 2.5rem; margin-bottom: 10px;'>📤</div>
                <h3 style='color: #667eea;'>1. Upload Data</h3>
                <p style='color: #666;'>Upload your CSV dataset</p>
            </div>
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 2.5rem; margin-bottom: 10px;'>⚙️</div>
                <h3 style='color: #667eea;'>2. Configure</h3>
                <p style='color: #666;'>Select features and target</p>
            </div>
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 2.5rem; margin-bottom: 10px;'>🤖</div>
                <h3 style='color: #667eea;'>3. Train Model</h3>
                <p style='color: #666;'>AI trains on your data</p>
            </div>
            <div style='text-align: center; padding: 20px;'>
                <div style='font-size: 2.5rem; margin-bottom: 10px;'>🎯</div>
                <h3 style='color: #667eea;'>4. Predict</h3>
                <p style='color: #666;'>Get instant predictions</p>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# Stats section
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3 style='color: #667eea;'>⚡ Fast</h3>
            <p style='font-size: 1.5rem; font-weight: 600; color: #333;'>< 1 min</p>
            <p style='color: #666;'>Training Time</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3 style='color: #667eea;'>🎯 Accurate</h3>
            <p style='font-size: 1.5rem; font-weight: 600; color: #333;'>ML Powered</p>
            <p style='color: #666;'>Predictions</p>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class='card' style='text-align: center;'>
            <h3 style='color: #667eea;'>📊 Easy</h3>
            <p style='font-size: 1.5rem; font-weight: 600; color: #333;'>No Code</p>
            <p style='color: #666;'>Required</p>
        </div>
    """, unsafe_allow_html=True)
