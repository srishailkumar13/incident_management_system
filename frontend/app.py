import streamlit as st
from streamlit_autorefresh import st_autorefresh
import requests, time
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(layout="wide")
try:
    response = requests.get("http://127.0.0.1:8000/metrics", timeout=2)

    response.raise_for_status()  # ✅ ALWAYS CHECK FIRST

    if response.text.strip():
        data = response.json()
    else:
        raise ValueError("Empty response")

    print("DATA FROM API:", data)

except Exception as e:
    print("ERROR FETCHING API:", e)

    data = {
        "signals_per_sec": 0,
        "total_signals": 0,
        "components": [],
        "alerts": []
    }

# 💣 FULL RESET CSS
st.markdown("""
<style>

/* ===== REMOVE EVERYTHING STREAMLIT DEFAULT ===== */
html, body, [class*="css"] {
    background: #f8fafc !important;
    color: #111827 !important;
    font-family: 'Segoe UI', sans-serif !important;
}

/* REMOVE ALL SHADOW / GLOW / EFFECTS */
* {
    text-shadow: none !important;
}

/* ===== MAIN CONTAINER ===== */
.block-container {
    padding-top: 2rem !important;
    max-width: 1100px;
    margin: auto;
}

/* ===== TITLE ===== */
h1 {
    text-align: center;
    color: #1d4ed8;
    font-weight: 800;
    margin-bottom: 20px;
}

/* ===== METRIC CARDS ===== */
div[data-testid="stMetric"] {
    background: #ffffff !important;
    border-radius: 12px !important;
    padding: 16px !important;

    border: 1px solid #e5e7eb !important;

    box-shadow: 0 6px 18px rgba(0,0,0,0.08) !important;
}

/* ===== LIVE CARD ===== */
div[data-testid="stMetric"]:nth-child(3) {
    background: linear-gradient(135deg, #2563eb, #1e40af) !important;
    color: white !important;

    box-shadow: 0 10px 25px rgba(37,99,235,0.25) !important;
}

/* ===== CHART ===== */
div[data-testid="stPlotlyChart"] {
    background: #111827 !important;
    border-radius: 12px !important;
    padding: 10px !important;

    box-shadow: 0 10px 30px rgba(0,0,0,0.25) !important;
}

/* ===== HEADINGS ===== */
h3 {
    color: #111827;
    font-weight: 600;
    margin-top: 10px;
}

/* ===== REMOVE STREAMLIT WEIRD ELEMENTS ===== */
header, footer, .stDeployButton {
    display: none !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* ===== SOFT PREMIUM DEPTH ===== */
div[data-testid="stMetric"] {
    box-shadow: 
        0 8px 20px rgba(0,0,0,0.08) !important,
        0 2px 4px rgba(0,0,0,0.05) !important;
}

/* ===== LIVE CARD ENHANCEMENT ===== */
div[data-testid="stMetric"]:nth-child(3) {
    box-shadow:
        0 10px 25px rgba(37,99,235,0.35) !important;
}

/* ===== TITLE SLIGHT GLOW (CONTROLLED) ===== */
h1 {
    text-shadow: 0px 3px 8px rgba(37, 99, 235, 0.15);
}

/* ===== CHART BORDER POLISH ===== */
div[data-testid="stPlotlyChart"] {
    border: 1px solid rgba(255,255,255,0.05);
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* ===== CLEAN BACKGROUND ===== */
.stApp {
    background: linear-gradient(135deg, #f8fbff, #eef5ff);
}

/* ===== TITLE (REMOVE BLUR GLOW) ===== */
h1 {
    text-align: center;
    color: #1d4ed8;
    font-weight: 800;

    /* ❌ remove foggy glow */
    text-shadow: none;
}

/* ===== METRIC CARDS (CLEAN 3D) ===== */
div[data-testid="stMetric"] {
    background: #ffffff !important;
    border-radius: 14px !important;
    padding: 14px !important;

    /* clean shadow (no glow spread) */
    box-shadow:
        0 6px 16px rgba(0,0,0,0.12);

    border: 1px solid #e5e7eb;
}

/* ===== LIVE CARD ===== */
div[data-testid="stMetric"]:nth-child(3) {
    background: linear-gradient(135deg, #2563eb, #1e40af) !important;
    color: white !important;

    box-shadow:
        0 8px 20px rgba(37,99,235,0.25);
}

/* ===== CHART ===== */
div[data-testid="stPlotlyChart"] {
    background: #111827 !important;
    border-radius: 14px !important;

    padding: 8px !important;
    margin-top: 8px;

    box-shadow:
        0 8px 20px rgba(0,0,0,0.25);
}

/* ===== HEADINGS ===== */
h3 {
    color: #111827;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(layout="wide")

# 🔄 AUTO REFRESH
st_autorefresh(interval=1000, key="realtime")

# ======================
# 🎨 ULTRA PREMIUM UI
# ======================

st.markdown("""
<style>

/* BACKGROUND */
body {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: white;
}

/* HEADER */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
    text-shadow: 0 0 30px #38bdf8;
}

/* 3D CARD */
.card {
    background: rgba(255,255,255,0.05);
    border-radius: 20px;
    padding: 20px;
    backdrop-filter: blur(20px);
    box-shadow: 
        0 10px 30px rgba(0,0,0,0.6),
        inset 0 1px 1px rgba(255,255,255,0.1);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px) scale(1.01);
    box-shadow: 
        0 20px 40px rgba(0,0,0,0.8),
        0 0 20px rgba(56,189,248,0.5);
}

/* SMALL LIVE WIDGET */
.live-box {
    background: linear-gradient(135deg, #0ea5e9, #22d3ee);
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 0 25px rgba(34,211,238,0.7);
    font-size: 22px;
    font-weight: bold;
}

/* METRIC TEXT */
.metric {
    font-size: 38px;
    font-weight: bold;
}

/* SECTION */
.section {
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# ======================
# 🚀 HEADER
# ======================
st.markdown('<div class="title">🚀 Signal Monitoring Dashboard</div>', unsafe_allow_html=True)

# ======================
# 📡 FETCH DATA
# ======================

# ======================
# 🔥 TOP LAYOUT
# ======================
left, right = st.columns([3,1])

# 🔵 MAIN METRICS (LEFT)
with left:
    col1, col2 = st.columns(2)

    col1.markdown(f"""
    <div class="card">
        ⚡ Signals/sec
        <div class="metric">{data['signals_per_sec']}</div>
    </div>
    """, unsafe_allow_html=True)

    col2.markdown(f"""
    <div class="card">
        📦 Total Signals
        <div class="metric">{data['total_signals']}</div>
    </div>
    """, unsafe_allow_html=True)

# 🟢 SMALL LIVE TRACK (RIGHT)
with right:
    st.markdown(f"""
    <div class="live-box">
        LIVE ⚡<br>
        {data['signals_per_sec']}
    </div>
    """, unsafe_allow_html=True)

# ======================
# 📈 COMPACT 3D-LIKE GRAPH
# ======================
st.markdown("### 📈 Live Signal Trend")

if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append(data["signals_per_sec"])

df = pd.DataFrame({
    "signals": st.session_state.history[-25:]
})

fig = go.Figure()

fig.add_trace(go.Scatter(
    y=df["signals"],
    mode="lines+markers",
    line=dict(width=3, color="#38bdf8"),
    marker=dict(size=6)
))

fig.update_layout(
    height=250,   # 👈 SMALL COMPACT GRAPH
    margin=dict(l=10, r=10, t=10, b=10),
    plot_bgcolor="#020617",
    paper_bgcolor="#020617",
    font_color="white"
)

st.plotly_chart(fig, use_container_width=True, key="line_chart")

# ======================
# 📊 COMPONENT GRAPH
# ======================
st.markdown("### 📊 Component Distribution")

comp_df = pd.DataFrame(data["components"])

if not comp_df.empty:
    comp_df = comp_df.rename(columns={"_id": "component"})

    fig2 = go.Figure(data=[
        go.Bar(
            x=comp_df["component"],
            y=comp_df["count"],
            marker=dict(
                color=comp_df["count"],
                colorscale="Blues"
            )
        )
    ])

    fig2.update_layout(
        plot_bgcolor="#020617",
        paper_bgcolor="#020617",
        font_color="white"
    )

    st.plotly_chart(fig2, use_container_width=True, key="bar_chart")

# ======================
# 🧩 COMPONENT CARDS (3D)
# ======================
st.markdown("### 🧩 Component Summary")

for comp in data["components"]:
    severity = comp.get("max_severity", "LOW")

    color = "#22c55e"
    if severity == "MEDIUM":
        color = "#f59e0b"
    elif severity == "HIGH":
        color = "#ef4444"

    st.markdown(f"""
    <div class="card" style="border-left:6px solid {color}; margin-bottom:10px;">
        <b>{comp['_id']}</b><br>
        Count: {comp['count']}<br>
        Severity: <span style="color:{color}">{severity}</span>
    </div>
    """, unsafe_allow_html=True)

# ======================
# 🚨 ALERT SECTION
# ======================
st.markdown("### 🚨 Alerts")

if data.get("alerts"):
    for alert in data["alerts"]:
        st.error(alert)
else:
    st.success("System Healthy 🚀")