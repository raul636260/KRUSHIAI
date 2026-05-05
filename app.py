import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ──────────────────────────────────────────────
# Page config
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="KrushiAI - Crop Recommendation",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
# Custom CSS for full-screen polished look
# ──────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:wght@400;700;900&display=swap');

    /* Root overrides */
    .stApp {
        background-color: #F5FAF7;
    }
    
    /* Main content area */
    .main .block-container {
        padding: 2rem 3rem 4rem;
        max-width: 1400px;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B4332 0%, #2D6A4F 100%);
        min-width: 260px;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3,
    section[data-testid="stSidebar"] .stMarkdown li {
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] .stRadio label p {
        color: #FFFFFF !important;
        font-weight: 500;
    }
    section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[data-checked="true"] p {
        color: #FFFFFF !important;
        font-weight: 700;
    }

    /* Main content radio buttons — must be dark on light bg */
    .main .stRadio label p,
    .main .stRadio label span,
    .main .stRadio div[role="radiogroup"] label p {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    .main .stRadio div[role="radiogroup"] label[data-checked="true"] p {
        color: #000000 !important;
        font-weight: 700 !important;
    }

    /* Headers */
    h1, h2, h3 {
        font-family: 'Fraunces', serif !important;
        color: #000000 !important;
    }
    h1 { font-weight: 900 !important; }
    h4, h5, h6 {
        color: #000000 !important;
    }

    /* All main content text */
    .main p, .main span, .main label, .main div {
        color: #000000;
    }
    .main .stMarkdown p {
        color: #000000 !important;
    }
    .main .stSelectbox label p,
    .main .stTextInput label p,
    .main .stNumberInput label p {
        color: #000000 !important;
        font-weight: 600 !important;
    }

    /* Cards */
    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #E8EDE9;
        border-radius: 16px;
        padding: 16px 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    div[data-testid="stMetric"] label {
        color: #000000 !important;
        font-size: 13px !important;
    }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #000000 !important;
        font-family: 'Fraunces', serif !important;
        font-weight: 700 !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #2D6A4F, #40916C) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 32px !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        letter-spacing: 0.02em;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 20px rgba(45,106,79,0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 24px rgba(45,106,79,0.4) !important;
    }

    /* Expanders */
    .streamlit-expanderHeader {
        background: #F0FAF4 !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        color: #000000 !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 8px 20px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: #2D6A4F !important;
        color: #FFFFFF !important;
    }

    /* Number inputs */
    input[type="number"] {
        border: 2px solid #D8F3DC !important;
        border-radius: 10px !important;
        background: #FAFFF8 !important;
        color: #000000 !important;
        font-size: 15px !important;
    }
    input[type="number"]:focus {
        border-color: #000000 !important;
    }

    /* Select boxes */
    div[data-baseweb="select"] {
        border-radius: 10px;
    }

    /* Success message */
    .stAlert {
        border-radius: 14px !important;
    }

    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Force dark text in main content area for all widgets */
    .main [data-baseweb="radio"] label {
        color: #000000 !important;
    }
    .main [data-baseweb="select"] span,
    .main [data-baseweb="select"] div {
        color: #000000 !important;
    }
    .main .stRadio > label {
        color: #000000 !important;
        font-weight: 700 !important;
    }
    .main .stSelectbox > label {
        color: #000000 !important;
    }
    
    /* Dataframe text */
    .stDataFrame, .stDataFrame td, .stDataFrame th {
        color: #000000 !important;
    }

    /* ═══ NUCLEAR OVERRIDE: Force black text on everything in main area ═══ */
    .main * {
        color: #000000 !important;
    }
    /* Except buttons on dark bg → white */
    .stButton > button,
    .stButton > button * {
        color: #FFFFFF !important;
    }
    /* Except tabs selected on dark bg → white */
    .stTabs [aria-selected="true"],
    .stTabs [aria-selected="true"] * {
        color: #FFFFFF !important;
    }
    /* Sidebar text → white on dark green bg */
    section[data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }
    /* Hero banner text → white on dark bg */
    .hero-banner, .hero-banner * {
        color: #FFFFFF !important;
    }
    /* Stat box on dark bg → white */
    .stat-box, .stat-box * {
        color: #FFFFFF !important;
    }
    /* Result badge on dark bg → white text */
    .result-badge {
        color: inherit !important;
    }
    /* Plotly charts - don't override SVG text */
    .js-plotly-plot text {
        fill: #000000 !important;
    }
    
    /* Custom crop card */
    .crop-card {
        background: white;
        border: 1px solid #E8EDE9;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .crop-card:hover {
        box-shadow: 0 8px 32px rgba(45,106,79,0.12);
        transform: translateY(-2px);
    }
    
    /* Hero banner */
    .hero-banner {
        background: linear-gradient(135deg, #1B4332, #2D6A4F, #40916C);
        border-radius: 20px;
        padding: 40px 36px;
        color: #FFFFFF;
        margin-bottom: 24px;
    }
    .hero-banner h1 {
        color: #FFFFFF !important;
        font-size: 42px !important;
        margin-bottom: 8px;
    }
    .hero-banner p {
        color: #FFFFFF;
        font-size: 17px;
        margin: 0;
    }
    
    /* Stat box */
    .stat-box {
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(10px);
        border-radius: 14px;
        padding: 16px 22px;
        display: inline-block;
        margin-right: 16px;
        margin-top: 20px;
    }
    .stat-box .number {
        font-family: 'Fraunces', serif;
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
    }
    .stat-box .label {
        font-size: 12px;
        color: #FFFFFF;
        margin-top: 2px;
    }
    
    /* Result card */
    .result-card {
        background: white;
        border: 1px solid #E8EDE9;
        border-radius: 16px;
        padding: 20px 24px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        transition: all 0.3s ease;
    }
    .result-card:hover {
        box-shadow: 0 8px 32px rgba(45,106,79,0.12);
        transform: translateY(-2px);
    }
    .result-emoji {
        font-size: 36px;
        width: 60px;
        height: 60px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .result-name {
        font-family: 'Fraunces', serif;
        font-size: 20px;
        font-weight: 700;
        color: #000000;
        text-transform: capitalize;
    }
    .result-badge {
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        display: inline-block;
        margin-left: 10px;
    }
    .result-details {
        font-size: 13px;
        color: #000000;
        margin-top: 4px;
    }
    .result-rank {
        font-family: 'Fraunces', serif;
        font-size: 32px;
        font-weight: 800;
        margin-left: auto;
        color: #000000;
    }

    /* ═══ NUCLEAR OVERRIDE — LAST RULES WIN ═══ */
    /* Force BLACK text on everything in main content */
    .main *,
    .main p,
    .main span,
    .main div,
    .main label,
    .main h1, .main h2, .main h3, .main h4, .main h5, .main h6,
    .main li, .main td, .main th,
    .main input, .main select, .main textarea,
    .main [class*="st"],
    [data-testid="stMarkdownContainer"] *,
    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"],
    [data-baseweb="select"] *,
    [data-baseweb="radio"] *,
    [data-baseweb="input"] *,
    .stRadio label p,
    .stSelectbox label p,
    .stNumberInput label p,
    .stTextInput label p {
        color: #000000 !important;
    }

    /* WHITE text exceptions — elements on dark backgrounds */
    .stButton > button,
    .stButton > button *,
    .stButton > button span {
        color: #FFFFFF !important;
    }
    .stTabs [aria-selected="true"],
    .stTabs [aria-selected="true"] * {
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] *,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] li {
        color: #FFFFFF !important;
    }
    .hero-banner, .hero-banner *,
    .hero-banner h1, .hero-banner p,
    .hero-banner span, .hero-banner div {
        color: #FFFFFF !important;
    }
    .stat-box, .stat-box *,
    .stat-box .number, .stat-box .label {
        color: #FFFFFF !important;
    }

    /* Plotly chart text */
    .js-plotly-plot text,
    .plotly text {
        fill: #000000 !important;
        color: #000000 !important;
    }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# Load data
# ──────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("karnataka_crop_dataset_V2.csv")
    return df

@st.cache_resource
def load_model():
    model = joblib.load("model.pkl")
    soil_enc = joblib.load("soil_encoder.pkl")
    season_enc = joblib.load("season_encoder.pkl")
    label_enc = joblib.load("label_encoder.pkl")
    return model, soil_enc, season_enc, label_enc

df = load_data()
model, soil_encoder, season_encoder, label_encoder = load_model()

# Crop emoji mapping
CROP_EMOJI = {
    "arecanut": "🌴", "bajra": "🌾", "banana": "🍌", "blackgram": "🫘",
    "cardamom": "🫛", "cashew": "🥜", "chickpea": "🫘", "chilli": "🌶️",
    "coconut": "🥥", "coffee": "☕", "cotton": "🧶", "ginger": "🫚",
    "grapes": "🍇", "groundnut": "🥜", "guava": "🍈", "horsegram": "🌾",
    "jowar": "🌾", "kidneybeans": "🫘", "maize": "🌽", "mango": "🥭",
    "mothbeans": "🫘", "mulberry": "🫐", "mungbean": "🫘", "muskmelon": "🍈",
    "onion": "🧅", "papaya": "🍑", "pepper": "🫑", "pigeonpeas": "🫘",
    "pomegranate": "🍎", "ragi": "🌾", "rice": "🍚", "sapota": "🍐",
    "sesame": "🌱", "sugarcane": "🎋", "sunflower": "🌻", "tobacco": "🍃",
    "tomato": "🍅", "turmeric": "🟡", "watermelon": "🍉",
}

REGION_COLORS = {
    "Coastal Karnataka": "#1B6B93",
    "Malnad": "#2D6A4F",
    "North Karnataka": "#D4A373",
    "South Karnataka": "#7B2D8E",
}

COLOR_PALETTE = ["#2D6A4F", "#40916C", "#52B788", "#74C69D", "#95D5B2",
                 "#D4A373", "#FAEDCD", "#CCD5AE", "#E9EDC9", "#344E41"]

# ──────────────────────────────────────────────
# Sidebar Navigation
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("# 🌾 KrushiAI")
    st.markdown("*Intelligent Crop Recommendation*")
    st.markdown("---")
    
    page = st.radio(
        "Navigate",
        ["📊 Dashboard", "🔮 Crop Predictor", "📖 Crop Encyclopedia",
         "🗺️ Regional Explorer", "🧩 Soil × Season"],
        label_visibility="collapsed",
    )
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown(
        f"**{len(df):,}** records  \n"
        f"**{df['label'].nunique()}** crops  \n"
        f"**{df['district'].nunique()}** districts  \n"
        f"**{df['region'].nunique()}** regions"
    )
    st.markdown("---")
    st.markdown(
        "<p style='font-size:11px; opacity:0.6;'>Built for Karnataka farmers<br>"
        "Powered by Random Forest ML</p>",
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════
# PAGE: Dashboard
# ══════════════════════════════════════════════
if page == "📊 Dashboard":
    # Hero
    st.markdown("""
    <div class="hero-banner">
        <h1>KrushiAI</h1>
        <p>Intelligent Crop Recommendation System for Karnataka</p>
        <div style="display:flex; gap:16px; flex-wrap:wrap; margin-top:24px;">
            <div class="stat-box">
                <div>📊</div>
                <div class="number">21,960</div>
                <div class="label">Records</div>
            </div>
            <div class="stat-box">
                <div>🌾</div>
                <div class="number">39</div>
                <div class="label">Crops</div>
            </div>
            <div class="stat-box">
                <div>📍</div>
                <div class="number">31</div>
                <div class="label">Districts</div>
            </div>
            <div class="stat-box">
                <div>🗺️</div>
                <div class="number">4</div>
                <div class="label">Regions</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 Crops by Records")
        top_crops = df["label"].value_counts().head(10).reset_index()
        top_crops.columns = ["Crop", "Count"]
        fig = px.bar(
            top_crops, x="Count", y="Crop", orientation="h",
            color_discrete_sequence=["#2D6A4F"],
        )
        fig.update_layout(
            yaxis=dict(autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=20, t=10, b=0), height=380,
            font=dict(family="DM Sans", color="#000000"),
        )
        fig.update_traces(marker_cornerradius=6)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Distribution by Region")
        region_counts = df["region"].value_counts().reset_index()
        region_counts.columns = ["Region", "Count"]
        fig = px.pie(
            region_counts, values="Count", names="Region",
            color="Region",
            color_discrete_map=REGION_COLORS,
            hole=0.45,
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=380,
            font=dict(family="DM Sans", color="#000000"),
        )
        st.plotly_chart(fig, use_container_width=True)

    # Season & Soil distributions
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Crops by Season")
        season_df = df.groupby("season")["label"].nunique().reset_index()
        season_df.columns = ["Season", "Unique Crops"]
        fig = px.bar(
            season_df, x="Season", y="Unique Crops",
            color="Season",
            color_discrete_sequence=["#2D6A4F", "#74C69D", "#D4A373"],
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=300,
            showlegend=False, font=dict(family="DM Sans", color="#000000"),
        )
        fig.update_traces(marker_cornerradius=8)
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        st.subheader("Crops by Soil Type")
        soil_df = df.groupby("soil_type")["label"].nunique().reset_index()
        soil_df.columns = ["Soil", "Unique Crops"]
        fig = px.bar(
            soil_df, x="Soil", y="Unique Crops",
            color="Soil",
            color_discrete_sequence=COLOR_PALETTE,
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=300,
            showlegend=False, font=dict(family="DM Sans", color="#000000"),
        )
        fig.update_traces(marker_cornerradius=8)
        st.plotly_chart(fig, use_container_width=True)

    # All crops grid
    st.subheader("All 39 Crops at a Glance")
    all_crops = sorted(df["label"].unique())
    cols = st.columns(8)
    for i, crop in enumerate(all_crops):
        with cols[i % 8]:
            emoji = CROP_EMOJI.get(crop, "🌱")
            st.markdown(
                f"<div style='background:#F0FAF4; border-radius:12px; padding:10px; "
                f"text-align:center; margin-bottom:8px;'>"
                f"<div style='font-size:24px;'>{emoji}</div>"
                f"<div style='font-size:11px; color:#000000; text-transform:capitalize; "
                f"font-weight:600; margin-top:4px;'>{crop}</div></div>",
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════
# PAGE: Crop Predictor
# ══════════════════════════════════════════════
elif page == "🔮 Crop Predictor":
    st.markdown("## 🔮 Crop Predictor")
    st.markdown("Enter your soil & climate conditions to get personalized crop recommendations")

    st.markdown("---")

    # Soil Nutrients
    st.markdown("#### 🧪 Soil Nutrients")
    c1, c2, c3 = st.columns(3)
    with c1:
        N = st.number_input("Nitrogen (N)", min_value=0, max_value=300, value=80, step=1)
    with c2:
        P = st.number_input("Phosphorus (P)", min_value=0, max_value=150, value=45, step=1)
    with c3:
        K = st.number_input("Potassium (K)", min_value=0, max_value=250, value=60, step=1)

    st.markdown("#### 🌤️ Climate Conditions")
    c4, c5, c6, c7 = st.columns(4)
    with c4:
        temp = st.number_input("Temperature (°C)", min_value=5.0, max_value=50.0, value=27.0, step=0.1)
    with c5:
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=65.0, step=0.1)
    with c6:
        ph = st.number_input("pH Level", min_value=3.0, max_value=10.0, value=6.5, step=0.1)
    with c7:
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=5000.0, value=400.0, step=1.0)

    st.markdown("#### 🌍 Land & Season")
    c8, c9 = st.columns(2)
    with c8:
        soil_input = st.selectbox("Soil Type", soil_encoder.classes_)
    with c9:
        season_input = st.selectbox("Season", season_encoder.classes_)

    st.markdown("")

    if st.button("🌾 Predict Best Crops", use_container_width=True):
        # Encode inputs
        soil_val = soil_encoder.transform([soil_input])[0]
        season_val = season_encoder.transform([season_input])[0]

        input_data = pd.DataFrame(
            [[N, P, K, temp, humidity, ph, rainfall, soil_val, season_val]],
            columns=["N", "P", "K", "temperature", "humidity", "ph",
                     "rainfall", "soil_type", "season"],
        )

        # Get probabilities for top-5
        probas = model.predict_proba(input_data)[0]
        top5_idx = probas.argsort()[-5:][::-1]
        top5_crops = label_encoder.inverse_transform(top5_idx)
        top5_scores = probas[top5_idx]

        st.markdown("---")
        st.markdown("### 🏆 Top Recommendations")

        rank_colors = ["#2D6A4F", "#40916C", "#52B788", "#74C69D", "#95D5B2"]

        for i, (crop_name, score) in enumerate(zip(top5_crops, top5_scores)):
            emoji = CROP_EMOJI.get(crop_name, "🌱")
            crop_data = df[df["label"] == crop_name]
            avg_temp = crop_data["temperature"].mean()
            avg_rain = crop_data["rainfall"].mean()
            avg_ph = crop_data["ph"].mean()
            top_soil = crop_data["soil_type"].mode().iloc[0] if len(crop_data) > 0 else "—"
            badge_bg = rank_colors[i] if i == 0 else "#D8F3DC"
            badge_color = "#FFFFFF" if i == 0 else "#000000"
            pct = score * 100

            st.markdown(f"""
            <div class="result-card">
                <div class="result-emoji" style="background:linear-gradient(135deg, {rank_colors[i]}22, {rank_colors[i]}44);">
                    {emoji}
                </div>
                <div style="flex:1;">
                    <span class="result-name">{crop_name}</span>
                    <span class="result-badge" style="background:{badge_bg}; color:{badge_color};">
                        {pct:.1f}% confidence
                    </span>
                    <div class="result-details">
                        🌡 {avg_temp:.1f}°C &nbsp; 💧 {avg_rain:.0f}mm &nbsp; 🧪 pH {avg_ph:.1f} &nbsp; 🪨 {top_soil} soil
                    </div>
                </div>
                <div class="result-rank" style="color:#000000;">#{i+1}</div>
            </div>
            """, unsafe_allow_html=True)

        # Confidence chart
        st.markdown("")
        st.markdown("#### Confidence Breakdown")
        conf_df = pd.DataFrame({"Crop": top5_crops, "Confidence": top5_scores * 100})
        fig = px.bar(
            conf_df, x="Confidence", y="Crop", orientation="h",
            color="Confidence",
            color_continuous_scale=["#B7E4C7", "#2D6A4F"],
        )
        fig.update_layout(
            yaxis=dict(autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=20, t=10, b=0), height=250,
            font=dict(family="DM Sans", color="#000000"), showlegend=False, coloraxis_showscale=False,
        )
        fig.update_traces(marker_cornerradius=6)
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════
# PAGE: Crop Encyclopedia
# ══════════════════════════════════════════════
elif page == "📖 Crop Encyclopedia":
    st.markdown("## 📖 Crop Encyclopedia")
    st.markdown("Explore detailed profiles of 39 crops grown across Karnataka")

    all_crops = sorted(df["label"].unique())
    search = st.text_input("🔍 Search crops", placeholder="Type a crop name...")
    filtered = [c for c in all_crops if search.lower() in c.lower()] if search else all_crops

    selected_crop = st.selectbox(
        "Select a crop to explore",
        filtered,
        format_func=lambda x: f"{CROP_EMOJI.get(x, '🌱')} {x.capitalize()}",
    )

    if selected_crop:
        crop_df = df[df["label"] == selected_crop]
        emoji = CROP_EMOJI.get(selected_crop, "🌱")

        # Header card
        st.markdown(f"""
        <div style="background:linear-gradient(135deg, #D8F3DC, #B7E4C7); border-radius:20px; 
                    padding:32px; margin-bottom:24px; border:none;">
            <div style="display:flex; align-items:center; gap:16px;">
                <span style="font-size:52px;">{emoji}</span>
                <div>
                    <h2 style="margin:0; font-size:34px; color:#000000 !important; text-transform:capitalize;">
                        {selected_crop}
                    </h2>
                    <p style="color:#000000; margin:4px 0 0; font-size:15px;">
                        {len(crop_df):,} records across Karnataka
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Stats row
        m1, m2, m3, m4, m5, m6, m7 = st.columns(7)
        m1.metric("Nitrogen", f"{crop_df['N'].mean():.1f}")
        m2.metric("Phosphorus", f"{crop_df['P'].mean():.1f}")
        m3.metric("Potassium", f"{crop_df['K'].mean():.1f}")
        m4.metric("Temp (°C)", f"{crop_df['temperature'].mean():.1f}")
        m5.metric("Humidity %", f"{crop_df['humidity'].mean():.1f}")
        m6.metric("pH", f"{crop_df['ph'].mean():.1f}")
        m7.metric("Rain (mm)", f"{crop_df['rainfall'].mean():.0f}")

        st.markdown("")
        col1, col2 = st.columns(2)

        # Radar chart
        with col1:
            st.markdown("##### Nutrient Profile")
            categories = ["N", "P", "K", "Temp", "Humidity", "pH"]
            values = [
                crop_df["N"].mean() / 280 * 100,
                crop_df["P"].mean() / 100 * 100,
                crop_df["K"].mean() / 200 * 100,
                crop_df["temperature"].mean() / 38 * 100,
                crop_df["humidity"].mean() / 100 * 100,
                crop_df["ph"].mean() / 8 * 100,
            ]
            fig = go.Figure()
            fig.add_trace(go.Scatterpolar(
                r=values + [values[0]],
                theta=categories + [categories[0]],
                fill="toself",
                fillcolor="rgba(45,106,79,0.25)",
                line=dict(color="#000000", width=2),
            ))
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100], showticklabels=False),
                    bgcolor="rgba(0,0,0,0)",
                ),
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=40, r=40, t=20, b=20), height=320,
                font=dict(family="DM Sans", color="#000000"),
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)

        # Soil pie
        with col2:
            st.markdown("##### Soil Distribution")
            soil_counts = crop_df["soil_type"].value_counts().reset_index()
            soil_counts.columns = ["Soil", "Count"]
            fig = px.pie(
                soil_counts, values="Count", names="Soil",
                color_discrete_sequence=COLOR_PALETTE,
            )
            fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=20, b=0), height=320,
                font=dict(family="DM Sans", color="#000000"),
            )
            st.plotly_chart(fig, use_container_width=True)

        # Season, Region, District columns
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.markdown("##### Seasons")
            for season, count in crop_df["season"].value_counts().items():
                st.markdown(
                    f"<div style='display:flex; justify-content:space-between; padding:8px 0; "
                    f"border-bottom:1px solid #F0F5F1;'>"
                    f"<span style='color:#000000;'>{season}</span>"
                    f"<span style='font-weight:700; color:#000000;'>{count}</span></div>",
                    unsafe_allow_html=True,
                )
        with col_b:
            st.markdown("##### Regions")
            for region, count in crop_df["region"].value_counts().items():
                st.markdown(
                    f"<div style='display:flex; justify-content:space-between; padding:8px 0; "
                    f"border-bottom:1px solid #F0F5F1;'>"
                    f"<span style='color:#000000;'>{region}</span>"
                    f"<span style='font-weight:700; color:#000000;'>{count}</span></div>",
                    unsafe_allow_html=True,
                )
        with col_c:
            st.markdown("##### Top Districts")
            for district, count in crop_df["district"].value_counts().head(5).items():
                st.markdown(
                    f"<div style='display:flex; justify-content:space-between; padding:8px 0; "
                    f"border-bottom:1px solid #F0F5F1;'>"
                    f"<span style='color:#000000;'>{district}</span>"
                    f"<span style='font-weight:700; color:#000000;'>{count}</span></div>",
                    unsafe_allow_html=True,
                )


# ══════════════════════════════════════════════
# PAGE: Regional Explorer
# ══════════════════════════════════════════════
elif page == "🗺️ Regional Explorer":
    st.markdown("## 🗺️ Regional Explorer")
    st.markdown("Discover crops across Karnataka's 4 agro-climatic regions and 31 districts")

    regions = sorted(df["region"].unique())
    selected_region = st.radio(
        "Select Region", regions, horizontal=True, label_visibility="collapsed",
    )

    region_df = df[df["region"] == selected_region]
    region_color = REGION_COLORS.get(selected_region, "#2D6A4F")

    # Region header
    r1, r2, r3 = st.columns([3, 1, 1])
    with r1:
        st.markdown(f"### {selected_region}")
    with r2:
        st.metric("Records", f"{len(region_df):,}")
    with r3:
        st.metric("Crops", region_df["label"].nunique())

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("##### Top Crops")
        top = region_df["label"].value_counts().head(10).reset_index()
        top.columns = ["Crop", "Count"]
        fig = px.bar(
            top, x="Count", y="Crop", orientation="h",
            color_discrete_sequence=[region_color],
        )
        fig.update_layout(
            yaxis=dict(autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=20, t=10, b=0), height=380,
            font=dict(family="DM Sans", color="#000000"),
        )
        fig.update_traces(marker_cornerradius=6)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("##### Soil Distribution")
        soil_region = region_df["soil_type"].value_counts().reset_index()
        soil_region.columns = ["Soil", "Count"]
        fig = px.pie(
            soil_region, values="Count", names="Soil",
            color_discrete_sequence=COLOR_PALETTE,
            hole=0.4,
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=380,
            font=dict(family="DM Sans", color="#000000"),
        )
        st.plotly_chart(fig, use_container_width=True)

    # District drill-down
    st.markdown("---")
    st.markdown("##### Explore by District")
    districts = sorted(region_df["district"].unique())
    selected_district = st.selectbox("Select a district", ["— All —"] + districts)

    if selected_district != "— All —":
        dist_df = df[df["district"] == selected_district]
        d1, d2 = st.columns([1, 2])
        with d1:
            st.metric("Records", f"{len(dist_df):,}")
            st.metric("Unique Crops", dist_df["label"].nunique())
            st.markdown("**Top Crops:**")
            for crop, count in dist_df["label"].value_counts().head(5).items():
                emoji = CROP_EMOJI.get(crop, "🌱")
                st.markdown(f"{emoji} **{crop.capitalize()}** — {count}")
        with d2:
            dist_top = dist_df["label"].value_counts().reset_index()
            dist_top.columns = ["Crop", "Count"]
            fig = px.bar(
                dist_top, x="Count", y="Crop", orientation="h",
                color_discrete_sequence=[region_color],
            )
            fig.update_layout(
                yaxis=dict(autorange="reversed"),
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=20, t=10, b=0), height=max(200, len(dist_top) * 35),
                font=dict(family="DM Sans", color="#000000"),
            )
            fig.update_traces(marker_cornerradius=6)
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════
# PAGE: Soil × Season
# ══════════════════════════════════════════════
elif page == "🧩 Soil × Season":
    st.markdown("## 🧩 Soil × Season Matrix")
    st.markdown("Explore which crops thrive for every soil-type and season combination")

    c1, c2 = st.columns(2)
    with c1:
        soil_pick = st.radio("Soil Type", sorted(df["soil_type"].unique()), horizontal=True)
    with c2:
        season_pick = st.radio("Season", sorted(df["season"].unique()), horizontal=True)

    combo_df = df[(df["soil_type"] == soil_pick) & (df["season"] == season_pick)]

    st.markdown(f"### {soil_pick} Soil + {season_pick} Season")
    st.markdown(f"**{len(combo_df):,}** records · **{combo_df['label'].nunique()}** crops")

    if len(combo_df) > 0:
        # Top crops cards
        top5 = combo_df["label"].value_counts().head(5)
        cols = st.columns(len(top5))
        for i, (crop, count) in enumerate(top5.items()):
            with cols[i]:
                emoji = CROP_EMOJI.get(crop, "🌱")
                st.markdown(
                    f"<div style='background:white; border:1px solid #E8EDE9; border-radius:16px; "
                    f"padding:20px; text-align:center; box-shadow:0 2px 8px rgba(0,0,0,0.04);'>"
                    f"<div style='font-size:36px;'>{emoji}</div>"
                    f"<div style='font-size:15px; font-weight:700; color:#000000; "
                    f"text-transform:capitalize; margin-top:6px;'>{crop}</div>"
                    f"<div style='font-size:12px; color:#000000; margin-top:2px;'>{count} records</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

        st.markdown("")
        # Bar chart
        combo_top = combo_df["label"].value_counts().head(10).reset_index()
        combo_top.columns = ["Crop", "Count"]
        fig = px.bar(
            combo_top, x="Crop", y="Count",
            color_discrete_sequence=["#2D6A4F"],
        )
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=10, b=0), height=300,
            font=dict(family="DM Sans", color="#000000"),
        )
        fig.update_traces(marker_cornerradius=8)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data available for this combination.")

    # Full matrix overview
    st.markdown("---")
    st.markdown("##### Complete Matrix — Top Crop per Combination")

    soils = sorted(df["soil_type"].unique())
    seasons = sorted(df["season"].unique())
    matrix_data = []
    for soil in soils:
        row = {"Soil": soil}
        for season in seasons:
            sub = df[(df["soil_type"] == soil) & (df["season"] == season)]
            if len(sub) > 0:
                top_crop = sub["label"].value_counts().index[0]
                emoji = CROP_EMOJI.get(top_crop, "🌱")
                row[season] = f"{emoji} {top_crop}"
            else:
                row[season] = "—"
        matrix_data.append(row)

    matrix_df = pd.DataFrame(matrix_data)
    st.dataframe(
        matrix_df.set_index("Soil"),
        use_container_width=True,
        height=280,
    )