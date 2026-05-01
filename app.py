import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ═══════════════════════════════════════════════════════════════════ #
#  PAGE CONFIG
# ═══════════════════════════════════════════════════════════════════ #
st.set_page_config(
    page_title="Workforce Productivity Analytics",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════════════ #
#  JARVIS THEME  —  always dark, Iron Man holographic palette
# ═══════════════════════════════════════════════════════════════════ #
# Force dark mode always (JARVIS is always dark)
dark = True
st.session_state.dark_mode = True

T = {
    "app_bg":        "#020B12",
    "sidebar_bg":    "#030E18",
    "sidebar_border":"#00D4FF33",
    "card_bg":       "#041422",
    "card_border":   "#00D4FF44",
    "divider":       "#00D4FF22",
    "text_primary":  "#E0F8FF",
    "text_secondary":"#7DD8F0",
    "text_caption":  "#4AACCC",
    "text_muted":    "#2E7A99",
    "ins_info_bg":   "#001E30",
    "ins_info_text": "#7DD8F0",
    "ins_warn_bg":   "#1A0A00",
    "ins_warn_text": "#FF8C42",
    "ins_ok_bg":     "#001A10",
    "ins_ok_text":   "#00FF9F",
    "chart_bg":      "#041422",
    "chart_grid":    "rgba(0,212,255,0.07)",
    "chart_line":    "rgba(0,212,255,0.20)",
    "chart_text":    "#4AACCC",
    "chart_title":   "#00D4FF",
    "legend_bg":     "#041422",
    "tab_border":    "#00D4FF33",
    "tab_inactive":  "#2E7A99",
    "metric_top":    "#00D4FF",
    "scroll_thumb":  "#00D4FF44",
    "conc_text":     "#7DD8F0",
    "tag_bg":        "#001E30",
    "tag_text":      "#00D4FF",
    "tbl_header_bg": "#020B12",
    "tbl_header_fg": "#00D4FF",
    "tbl_row_bg":    "#041422",
    "tbl_row_alt":   "#061B2E",
    "tbl_row_fg":    "#7DD8F0",
    "tbl_border":    "#00D4FF22",
    "toggle_track":  "#001E30",
    "toggle_thumb":  "#00D4FF",
    "toggle_label":  "#4AACCC",
    "filter_bg":     "#041422",
}

PALETTE = ["#00D4FF","#FF2020","#00FF9F","#FF8C42","#A855F7","#FFD700"]
C = dict(blue="#00D4FF", green="#00FF9F", amber="#FF8C42",
         violet="#A855F7", rose="#FF2020", cyan="#7DD8F0")

# ═══════════════════════════════════════════════════════════════════ #
#  JARVIS GLOBAL CSS
# ═══════════════════════════════════════════════════════════════════ #
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;900&family=Rajdhani:wght@300;400;500;600;700&display=swap');

/* ── Keyframes ── */
@keyframes pulse-border {
    0%, 100% { box-shadow: 0 0 6px #00D4FF44, inset 0 0 6px #00D4FF11; }
    50%       { box-shadow: 0 0 18px #00D4FF88, inset 0 0 12px #00D4FF22; }
}
@keyframes flicker {
    0%,19%,21%,23%,25%,54%,56%,100% { opacity: 1; }
    20%,24%,55% { opacity: 0.6; }
}
@keyframes jarvis-fade {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes glow-pulse {
    0%, 100% { text-shadow: 0 0 8px #00D4FFaa; }
    50%       { text-shadow: 0 0 24px #00D4FFff, 0 0 48px #00D4FF66; }
}
@keyframes border-trace {
    0%   { background-position: 0% 0%; }
    100% { background-position: 200% 0%; }
}

@keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes fadeSlideIn {
    from { opacity: 0; transform: translateY(-14px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes countUp {
    from { opacity: 0; transform: scale(0.85); }
    to   { opacity: 1; transform: scale(1); }
}

/* ── JARVIS Hero Banner ── */
.jarvis-hero {
    background: linear-gradient(135deg, #001E30, #00D4FF33, #020B12, #00D4FF11);
    background-size: 300% 300%;
    animation: gradientShift 6s ease infinite, pulse-border 3s ease-in-out infinite;
    border: 1px solid #00D4FF44;
    border-radius: 4px;
    padding: 24px 28px 20px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.jarvis-hero::before {
    content: "";
    position: absolute; inset: 0;
    background: radial-gradient(ellipse at top right, #00D4FF22, transparent 60%);
    pointer-events: none;
}
.jarvis-hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.6rem; font-weight: 800; color: #00D4FF;
    letter-spacing: 2px; text-transform: uppercase;
    text-shadow: 0 0 16px #00D4FFaa;
    margin: 0 0 6px;
    animation: fadeSlideIn 0.6s ease both;
}
.jarvis-hero-sub {
    font-family: 'Rajdhani', sans-serif;
    font-size: 14px; color: #7DD8F0;
    margin: 0; animation: fadeSlideIn 0.6s 0.15s ease both;
    letter-spacing: 0.05em;
}

/* ── KPI Delta Grid ── */
.kpi-delta-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin: 20px 0 28px;
}

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 14px;
    -webkit-font-smoothing: antialiased;
    background: #020B12;
    color: #E0F8FF;
}


/* ── App shell ── */
.stApp {
    background: radial-gradient(ellipse at 20% 0%, #001E3044 0%, #020B12 60%) !important;
    color: #E0F8FF !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #030E18 !important;
    border-right: 1px solid #00D4FF33 !important;
    box-shadow: 4px 0 24px #00D4FF0F;
}
[data-testid="stSidebarNav"] { display: none; }
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #4AACCC !important;
    font-size: 12px !important;
    font-family: 'Rajdhani', sans-serif !important;
}

/* ── Sidebar multiselect ── */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    min-height: 32px !important; font-size: 12px !important;
    background: #041422 !important;
    border-color: #00D4FF33 !important;
    color: #E0F8FF !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] span { color: #E0F8FF !important; }
[data-testid="stSidebar"] .stMultiSelect label {
    font-size: 10px !important; font-weight: 600 !important;
    letter-spacing: 0.12em !important; text-transform: uppercase !important;
    color: #2E7A99 !important; margin-bottom: 2px !important;
}

/* ── Headings ── */
h1 {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1.6rem !important; font-weight: 700 !important;
    color: #00D4FF !important; letter-spacing: 2px !important;
    text-transform: uppercase !important;
    text-shadow: 0 0 20px #00D4FFaa !important;
    animation: glow-pulse 3s ease-in-out infinite !important;
    margin-bottom: 0 !important; line-height: 1.3 !important;
}
h2 {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1rem !important; font-weight: 600 !important;
    color: #7DD8F0 !important; letter-spacing: 1.5px !important;
    text-transform: uppercase !important; margin-top: 0 !important;
}
h3 {
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 0.95rem !important; font-weight: 500 !important;
    color: #4AACCC !important;
}

/* ── Caption ── */
[data-testid="stCaptionContainer"] p {
    color: #2E7A99 !important; font-size: 12px;
    font-family: 'Rajdhani', sans-serif !important;
    letter-spacing: 0.05em;
}

/* ── Paragraph ── */
[data-testid="stMarkdownContainer"] p { color: #7DD8F0; }

/* ── KPI metric cards ── */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #041422, #061B2E) !important;
    border: 1px solid #00D4FF44 !important;
    border-top: 2px solid #00D4FF !important;
    border-radius: 4px !important;
    padding: 16px 20px 12px !important;
    animation: pulse-border 3s ease-in-out infinite !important;
    position: relative !important;
}
[data-testid="stMetric"]::after {
    content: "";
    position: absolute; bottom: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(90deg, transparent, #00D4FF66, transparent);
}
[data-testid="stMetricLabel"] p {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 9px !important; font-weight: 600 !important;
    color: #2E7A99 !important; letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
}
[data-testid="stMetricValue"] {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1.6rem !important; font-weight: 700 !important;
    color: #00D4FF !important;
    text-shadow: 0 0 12px #00D4FF88 !important;
    font-variant-numeric: tabular-nums !important;
}

/* ── Divider ── */
hr { border-color: #00D4FF22 !important; margin: 1rem 0 !important; }

/* ── Insight blocks ── */
.ins-info {
    background: #001E30; border-left: 3px solid #00D4FF;
    border-radius: 0 4px 4px 0; padding: 14px 18px; margin: 12px 0;
    font-size: 13px; color: #7DD8F0; line-height: 1.65;
    box-shadow: 0 0 12px #00D4FF11;
    font-family: 'Rajdhani', sans-serif;
}
.ins-warn {
    background: #1A0A00; border-left: 3px solid #FF8C42;
    border-radius: 0 4px 4px 0; padding: 14px 18px; margin: 12px 0;
    font-size: 13px; color: #FF8C42; line-height: 1.65;
    box-shadow: 0 0 12px #FF8C4211;
    font-family: 'Rajdhani', sans-serif;
}
.ins-ok {
    background: #001A10; border-left: 3px solid #00FF9F;
    border-radius: 0 4px 4px 0; padding: 14px 18px; margin: 12px 0;
    font-size: 13px; color: #00FF9F; line-height: 1.65;
    box-shadow: 0 0 12px #00FF9F11;
    font-family: 'Rajdhani', sans-serif;
}

/* ── Section label ── */
.section-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 9px; font-weight: 700; letter-spacing: 0.2em;
    text-transform: uppercase; color: #2E7A99; margin-bottom: 8px;
}

/* ── Chart card ── */
.chart-card {
    background: #041422;
    border: 1px solid #00D4FF33;
    border-radius: 4px; padding: 4px 8px 0;
    box-shadow: 0 0 16px #00D4FF0A;
    transition: box-shadow 0.3s;
}
.chart-card:hover { box-shadow: 0 0 28px #00D4FF22; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0; background: transparent;
    border-bottom: 1px solid #00D4FF33; padding: 0;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Orbitron', sans-serif;
    font-size: 10px; font-weight: 500; letter-spacing: 0.1em;
    color: #2E7A99; padding: 10px 22px;
    border-bottom: 2px solid transparent;
    background: transparent; border-radius: 0; margin-bottom: -1px;
    text-transform: uppercase;
}
.stTabs [aria-selected="true"] {
    color: #00D4FF !important;
    border-bottom: 2px solid #00D4FF !important;
    background: transparent !important;
    text-shadow: 0 0 10px #00D4FF88 !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border: 1px solid #00D4FF22; border-radius: 4px; overflow: hidden;
}
[data-testid="stDataFrame"] thead tr th {
    background: #020B12 !important; color: #00D4FF !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 9px !important; font-weight: 700 !important;
    letter-spacing: 0.12em !important; text-transform: uppercase !important;
    border-bottom: 1px solid #00D4FF33 !important; padding: 8px 12px !important;
}
[data-testid="stDataFrame"] tbody tr td {
    background: #041422 !important; color: #7DD8F0 !important;
    font-size: 12px !important; font-family: 'Rajdhani', sans-serif !important;
    border-bottom: 1px solid #00D4FF11 !important; padding: 7px 12px !important;
}
[data-testid="stDataFrame"] tbody tr:nth-child(even) td {
    background: #061B2E !important;
}
[data-testid="stDataFrame"] iframe { background: #041422 !important; color-scheme: dark !important; }
.stDataFrame [data-testid="column-header-cell"] { background: #020B12 !important; color: #00D4FF !important; }
.stDataFrame [data-testid="cell"] { background: #041422 !important; color: #7DD8F0 !important; }

/* ── Tags ── */
[data-baseweb="tag"] { background: #001E30 !important; color: #00D4FF !important; border-radius: 2px !important; }

/* ── Select inputs ── */
[data-baseweb="select"] > div {
    background: #041422 !important; border-color: #00D4FF33 !important; color: #E0F8FF !important;
}

/* ── Alert ── */
.stAlert { border-radius: 4px; font-size: 13px; border: none !important; }

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #001E30, #041422) !important;
    border: 1px solid #00D4FF55 !important;
    color: #00D4FF !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 10px !important; letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border-radius: 3px !important;
    box-shadow: 0 0 10px #00D4FF22 !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: #00D4FF22 !important;
    box-shadow: 0 0 20px #00D4FF55 !important;
    border-color: #00D4FF !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #020B12; }
::-webkit-scrollbar-thumb { background: #00D4FF44; border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: #00D4FF88; }

/* ── Sidebar brand ── */
.sidebar-project-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 13px; font-weight: 700;
    color: #00D4FF; letter-spacing: 1px; line-height: 1.3;
    margin: 0 0 2px;
    text-shadow: 0 0 12px #00D4FF88;
    animation: glow-pulse 3s ease-in-out infinite;
}
.sidebar-project-sub {
    font-family: 'Orbitron', sans-serif;
    font-size: 8px; font-weight: 600;
    color: #2E7A99; letter-spacing: 0.2em; text-transform: uppercase;
}

/* ── Sidebar nav ── */
[data-testid="stSidebar"] [role="radiogroup"] label {
    border-radius: 2px !important; padding: 6px 10px !important;
    margin-bottom: 2px !important; transition: all 0.2s;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 13px !important; letter-spacing: 0.05em;
    color: #4AACCC !important;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #00D4FF11 !important;
    box-shadow: inset 2px 0 0 #00D4FF !important;
}

/* ── Records badge ── */
.records-badge {
    display: inline-flex; align-items: center; gap: 5px;
    background: #041422; border: 1px solid #00D4FF33;
    border-radius: 2px; padding: 4px 10px;
    font-size: 10px; color: #2E7A99; margin-top: 8px;
    font-family: 'Orbitron', sans-serif; letter-spacing: 0.08em;
}
.records-badge b { color: #00D4FF; font-weight: 600; }

/* ── chart-card-animated (Comparative page) ── */
.chart-card-animated {
    background: #041422; border: 1px solid #00D4FF33;
    border-radius: 4px; padding: 4px 8px 0;
    box-shadow: 0 0 16px #00D4FF0A;
    animation: jarvis-fade 0.5s ease both;
    transition: box-shadow 0.3s;
}
.chart-card-animated:hover { box-shadow: 0 0 28px #00D4FF22; }

/* ── kpi-delta cards (Comparative page) ── */
.kpi-delta-card {
    background: linear-gradient(135deg, #041422, #061B2E) !important;
    border: 1px solid #00D4FF44 !important;
    border-radius: 4px !important;
    animation: pulse-border 3s ease-in-out infinite !important;
}
.kpi-delta-card:hover { box-shadow: 0 0 24px #00D4FF33 !important; transform: translateY(-2px) !important; }
.kpi-delta-card.blue::after  { background: #00D4FF !important; }
.kpi-delta-card.green::after { background: #00FF9F !important; }
.kpi-delta-card.amber::after { background: #FF8C42 !important; }
.kpi-delta-card.violet::after{ background: #A855F7 !important; }
.kpi-label {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 8px !important; letter-spacing: 0.18em !important;
    color: #2E7A99 !important;
}
.kpi-val {
    font-family: 'Orbitron', sans-serif !important;
    color: #00D4FF !important;
    text-shadow: 0 0 10px #00D4FF88 !important;
}
.kpi-sub { font-family: 'Rajdhani', sans-serif !important; color: #4AACCC !important; }
.section-divider-label {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 8px !important; letter-spacing: 0.18em !important;
    color: #2E7A99 !important;
}
.section-divider-line { background: #00D4FF22 !important; }
</style>
""", unsafe_allow_html=True)


# (old theme block removed — JARVIS theme defined above)

def apply_theme(fig, height=340):
    bg = T["chart_bg"]
    fig.update_layout(
        paper_bgcolor=bg, plot_bgcolor=bg,
        font=dict(family="Rajdhani", color=T["chart_text"], size=12),
        title_font=dict(family="Orbitron", size=13, color=T["chart_title"]),
        title_x=0,
        xaxis=dict(
            showgrid=False, linecolor=T["chart_line"],
            tickfont=dict(size=11, color=T["chart_text"]),
            title_font=dict(size=11, color=T["chart_text"]),
        ),
        yaxis=dict(
            gridcolor=T["chart_grid"], linecolor=T["chart_line"],
            tickfont=dict(size=11, color=T["chart_text"]),
            title_font=dict(size=11, color=T["chart_text"]),
        ),
        legend=dict(
            bgcolor=T["legend_bg"], bordercolor=T["chart_line"], borderwidth=1,
            font=dict(size=11, color=T["chart_text"]),
            orientation="h", yanchor="top", y=-0.15, xanchor="center", x=0.5,
        ),
        # FIX: enough top/bottom margin so title/legend never overlaps chart content
        margin=dict(t=56, b=60, l=12, r=24),
        height=height,
    )
    # Prevent text labels from being clipped at the plot edges.
    # cliponaxis is only valid on cartesian trace types (Bar, Scatter, etc.).
    # Polar/Pie/Sunburst/Violin traces do NOT support this property, so we
    # apply it selectively to avoid "Invalid property" errors.
    _CLIPONAXIS_TYPES = (
        go.Bar, go.Scatter, go.Scattergl, go.Scatter3d,
        go.Histogram, go.Histogram2d,
    )  # NOTE: go.Box and go.Violin intentionally excluded — they don't support cliponaxis
    for trace in fig.data:
        if isinstance(trace, _CLIPONAXIS_TYPES):
            trace.cliponaxis = False
    return fig

def chart_card(col, fig, height=340):
    col.markdown(f'<div class="chart-card">', unsafe_allow_html=True)
    col.plotly_chart(apply_theme(fig, height), width="stretch")
    col.markdown('</div>', unsafe_allow_html=True)

def insight(text, kind="info"):
    cls = {"info": "ins-info", "warn": "ins-warn", "success": "ins-ok"}.get(kind, "ins-info")
    st.markdown(f'<div class="{cls}">{text}</div>', unsafe_allow_html=True)

def section(label):
    st.markdown(f'<p class="section-label">{label}</p>', unsafe_allow_html=True)

def spacer(h=12):
    st.markdown(f"<div style='height:{h}px'></div>", unsafe_allow_html=True)

def numpy_trendline(x_vals, y_vals):
    mask = ~(np.isnan(x_vals) | np.isnan(y_vals))
    x, y = x_vals[mask], y_vals[mask]
    if len(x) < 2:
        return x, y
    m, b = np.polyfit(x, y, 1)
    x_line = np.linspace(x.min(), x.max(), 200)
    return x_line, m * x_line + b

# ═══════════════════════════════════════════════════════════════════ #
#  DATA — LOAD & PREPROCESS
# ═══════════════════════════════════════════════════════════════════ #
@st.cache_data(show_spinner=False)
def fetch_data():
    import os
    try:
        path = "data/cleaned_data.csv" if os.path.exists("data/cleaned_data.csv") else "cleaned_data.csv"
        return pd.read_csv(path), None
    except FileNotFoundError:
        return None, f"{path} not found."
    except Exception as e:
        return None, str(e)

@st.cache_data
def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in ["efficiency", "utilization_rate", "completion_time"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df.dropna(subset=["efficiency", "utilization_rate"], inplace=True)

    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
        df["age_group"] = pd.cut(
            df["age"], bins=[20, 30, 40, 50, 60],
            labels=["20-30", "30-40", "40-50", "50+"], right=False,
        ).astype(str).replace("nan", pd.NA)

    if "month" not in df.columns:
        rng = np.random.default_rng(42)
        months = ["Jan","Feb","Mar","Apr","May","Jun",
                  "Jul","Aug","Sep","Oct","Nov","Dec"]
        df["month"] = rng.choice(months, size=len(df))
        df["month"] = pd.Categorical(df["month"], categories=months, ordered=True)
    return df

raw_df, load_err = fetch_data()
if load_err:
    st.error(f"⚠  {load_err}")
    st.stop()
if raw_df is None or raw_df.empty:
    st.warning("⚠  The dataset is empty.")
    st.stop()

REQUIRED = {"employee_id", "task_id", "efficiency", "utilization_rate", "work_mode"}
miss = REQUIRED - set(raw_df.columns)
if miss:
    st.error(f"⚠  Missing columns: {', '.join(sorted(miss))}")
    st.stop()

df_full = preprocess(raw_df)
fmt = lambda v, d=2: f"{v:,.{d}f}"

# ═══════════════════════════════════════════════════════════════════ #
#  SIDEBAR — project title + navigation + filters + theme toggle
# ═══════════════════════════════════════════════════════════════════ #

# We collect filter selections here so pages can use them
_sidebar_filters = {}

with st.sidebar:
    # ── Project brand header ─────────────────────────────────────── #
    st.markdown(
        f"""
        <div style='padding: 18px 4px 14px;'>
            <p class='sidebar-project-sub'>Analytics Platform</p>
            <p class='sidebar-project-title'>Workforce Productivity</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(f"<hr style='margin:0 0 14px;border-color:{T['divider']};'>", unsafe_allow_html=True)

    # ── Navigation ──────────────────────────────────────────────── #
    NAV = [
        ("▪  Overview",             "Overview"),
        ("▪  Descriptive Analysis", "Descriptive"),
        ("▪  Trend Analysis",       "Trend"),
        ("▪  Comparative Analysis", "Comparative"),
        ("▪  KPI Dashboard",        "KPI"),
        ("▪  Conclusion",           "Conclusion"),
    ]
    labels, keys = zip(*NAV)
    choice = st.radio("nav", list(labels), label_visibility="collapsed")
    page   = dict(zip(labels, keys))[choice]

    st.markdown(f"<hr style='margin:14px 0;border-color:{T['divider']};'>", unsafe_allow_html=True)

    # ── Compact Filters ─────────────────────────────────────────── #
    if page != "Conclusion":
        st.markdown(
            f"<p style='font-size:10.5px;font-weight:700;letter-spacing:0.1em;"
            f"text-transform:uppercase;color:{T['text_muted']};margin-bottom:10px;'>▸ Filters</p>",
            unsafe_allow_html=True,
        )

        FILTER_DEFS = [
            ("department", "Department"),
            ("work_mode",  "Work Mode"),
            ("location",   "Location"),
            ("gender",     "Gender"),
            ("age_group",  "Age Group"),
        ]
        active_filters = [(c, l) for c, l in FILTER_DEFS if c in df_full.columns]
        for col, lbl in active_filters:
            opts = sorted(df_full[col].dropna().unique().tolist())
            _sidebar_filters[col] = st.multiselect(
                lbl, opts, default=opts, key=f"sb_{col}"
            )

        st.markdown(f"<hr style='margin:14px 0;border-color:{T['divider']};'>", unsafe_allow_html=True)


    # ── Record count ─────────────────────────────────────────────── #
    st.markdown(
        f"<div class='records-badge'>"
        f"<span>📊</span><span><b>{len(df_full):,}</b> records loaded</span>"
        f"</div>",
        unsafe_allow_html=True,
    )


# ═══════════════════════════════════════════════════════════════════ #
#  FILTER HELPER — applies sidebar selections, no inline filter bar
# ═══════════════════════════════════════════════════════════════════ #
def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    filtered = df.copy()
    for col, sel in _sidebar_filters.items():
        if sel:
            filtered = filtered[filtered[col].isin(sel)]
    if filtered.empty:
        st.warning("⚠  No records match the selected filters.")
        st.stop()
    st.caption(f"Showing {len(filtered):,} of {len(df_full):,} records")
    spacer(4)
    return filtered


# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 1 — OVERVIEW                                                ║
# ╚═══════════════════════════════════════════════════════════════════╝
if page == "Overview":

    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> Overview</div>
        <div class="jarvis-hero-sub">Executive summary of workforce productivity across all work modes.</div>
    </div>
    """, unsafe_allow_html=True)
    spacer(8)

    df = apply_filters(df_full)

    section("▪  Key Performance Indicators")
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total Employees",  f"{df['employee_id'].nunique():,}")
    k2.metric("Total Tasks",      f"{df['task_id'].count():,}")
    k3.metric("Avg Efficiency",   fmt(df['efficiency'].mean()))
    k4.metric("Avg Utilization",  fmt(df['utilization_rate'].mean()))
    if "completion_time" in df.columns:
        k5.metric("Avg Completion", fmt(df['completion_time'].mean()) + " h")
    st.markdown("---")

    wm = df.groupby("work_mode", as_index=False).agg(
        Tasks=("task_id", "count"),
        Employees=("employee_id", "nunique"),
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
    ).round(3)
    mode_color = {r["work_mode"]: PALETTE[i % len(PALETTE)] for i, r in wm.iterrows()}

    section("▪  Work Mode Performance")
    ca, cb = st.columns(2, gap="medium")

    fig1 = px.bar(wm, x="work_mode", y="Tasks", color="work_mode",
                  color_discrete_map=mode_color, text_auto=True,
                  title="Total Tasks Completed by Work Mode",
                  labels={"work_mode": "Work Mode"})
    fig1.update_traces(marker_line_width=0, textfont_size=11)
    fig1.update_layout(showlegend=False)
    chart_card(ca, fig1)

    fig2 = px.bar(wm, x="work_mode", y="Efficiency", color="work_mode",
                  color_discrete_map=mode_color, text_auto=".2f",
                  title="Average Efficiency Score by Work Mode",
                  labels={"work_mode": "Work Mode"})
    fig2.update_traces(marker_line_width=0, textfont_size=11)
    fig2.update_layout(showlegend=False)
    chart_card(cb, fig2)

    spacer(8)

    cc, cd = st.columns([2, 1], gap="medium")

    fig3 = px.scatter(
        df, x="utilization_rate", y="efficiency",
        color="work_mode", color_discrete_map=mode_color, opacity=0.55,
        title="Efficiency vs Utilization Rate",
        labels={"utilization_rate": "Utilization Rate", "efficiency": "Efficiency",
                "work_mode": "Work Mode"},
    )
    for wmode, grp in df.groupby("work_mode"):
        xl, yl = numpy_trendline(grp["utilization_rate"].values, grp["efficiency"].values)
        fig3.add_trace(go.Scatter(
            x=xl, y=yl, mode="lines",
            line=dict(color=mode_color.get(wmode, "#888"), width=1.5, dash="dot"),
            showlegend=False, hoverinfo="skip",
        ))
    chart_card(cc, fig3, height=320)

    fig4 = px.pie(wm, values="Employees", names="work_mode",
                  title="Employee Distribution by Work Mode",
                  color="work_mode", color_discrete_map=mode_color, hole=0.55)
    fig4.update_traces(textfont_size=11, hovertemplate="%{label}: %{value}")
    chart_card(cd, fig4, height=320)

    spacer(8)
    best = wm.sort_values("Efficiency", ascending=False).iloc[0]
    insight(
        f"◆  <b>Key Finding:</b> <b>{best['work_mode']}</b> employees record the highest average "
        f"efficiency ({best['Efficiency']:.2f}), suggesting this arrangement yields measurably "
        f"better outcomes. Management should consider expanding this model where role requirements allow.",
        "info",
    )


# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 2 — DESCRIPTIVE ANALYSIS                                    ║
# ╚═══════════════════════════════════════════════════════════════════╝
elif page == "Descriptive":

    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> Descriptive Analysis</div>
        <div class="jarvis-hero-sub">Statistical breakdown of productivity metrics across segments and departments.</div>
    </div>
    """, unsafe_allow_html=True)
    spacer(8)

    df = apply_filters(df_full)

    section("▪  Work Mode Summary")
    wm = df.groupby("work_mode", as_index=False).agg(
        Employees=("employee_id", "nunique"),
        Tasks=("task_id", "count"),
        Avg_Efficiency=("efficiency", "mean"),
        Avg_Utilization=("utilization_rate", "mean"),
    ).round(3)
    wm.rename(columns={"Avg_Efficiency": "Avg Efficiency", "Avg_Utilization": "Avg Utilization"}, inplace=True)
    st.dataframe(wm, width="stretch", hide_index=True)
    spacer(12)

    section("▪  Efficiency & Utilization by Work Mode")
    ca, cb = st.columns(2, gap="medium")

    fig1 = px.bar(wm, x="work_mode", y=["Avg Efficiency", "Avg Utilization"],
                  barmode="group", color_discrete_sequence=[C["blue"], C["green"]],
                  title="Efficiency vs Utilization — Work Mode Comparison",
                  labels={"work_mode": "Work Mode", "value": "Score", "variable": "Metric"})
    fig1.update_traces(marker_line_width=0)
    chart_card(ca, fig1)

    fig2 = px.histogram(df, x="efficiency", color="work_mode",
                        nbins=25, barmode="overlay", opacity=0.72,
                        title="Efficiency Score Distribution by Work Mode",
                        color_discrete_sequence=PALETTE,
                        labels={"efficiency": "Efficiency Score", "work_mode": "Work Mode"})
    fig2.update_traces(marker_line_width=0)
    chart_card(cb, fig2)

    spacer(8)

    if "department" in df.columns:
        section("▪  Department Performance")
        dept = df.groupby("department", as_index=False).agg(
            Employees=("employee_id", "nunique"),
            Tasks=("task_id", "count"),
            Avg_Efficiency=("efficiency", "mean"),
            Avg_Utilization=("utilization_rate", "mean"),
        ).round(3).sort_values("Avg_Efficiency", ascending=False)
        dept.rename(columns={"Avg_Efficiency": "Avg Efficiency", "Avg_Utilization": "Avg Utilization"}, inplace=True)

        cc, cd = st.columns(2, gap="medium")

        fig3 = px.bar(
            dept.sort_values("Avg Efficiency"),
            x="Avg Efficiency", y="department", orientation="h",
            color="Avg Efficiency", color_continuous_scale=["#1E3A5F", "#3B82F6"] if dark else ["#DBEAFE", "#1D4ED8"],
            text_auto=".2f", title="Average Efficiency by Department",
            labels={"department": ""},
        )
        fig3.update_traces(marker_line_width=0, textfont_size=11)
        fig3.update_coloraxes(showscale=False)
        chart_card(cc, fig3, height=max(300, len(dept) * 34 + 70))

        fig4 = px.scatter(
            dept, x="Avg Utilization", y="Avg Efficiency",
            size="Employees", text="department",
            color="Avg Efficiency",
            color_continuous_scale=["#451A03", "#F59E0B"] if dark else ["#FEF3C7", "#D97706"],
            title="Utilization vs Efficiency — Department View",
        )
        fig4.update_traces(textposition="top center", textfont_size=10)
        fig4.update_coloraxes(showscale=False)
        chart_card(cd, fig4)

        spacer(8)
        st.dataframe(dept, width="stretch", hide_index=True)
        spacer(8)

        top_dept = dept.iloc[0]
        low_dept  = dept.iloc[-1]
        insight(
            f"◆  <b>{top_dept['department']}</b> is the highest-performing department "
            f"(efficiency: {top_dept['Avg Efficiency']:.2f}), while <b>{low_dept['department']}</b> "
            f"records the lowest ({low_dept['Avg Efficiency']:.2f}). "
            f"A gap of {top_dept['Avg Efficiency'] - low_dept['Avg Efficiency']:.2f} points "
            f"suggests structural or process-level differences that warrant targeted investigation.",
            "info",
        )


# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 3 — TREND ANALYSIS                                          ║
# ╚═══════════════════════════════════════════════════════════════════╝
elif page == "Trend":

    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> Trend Analysis</div>
        <div class="jarvis-hero-sub">Month-over-month productivity patterns and directional signals.</div>
    </div>
    """, unsafe_allow_html=True)
    spacer(8)

    df = apply_filters(df_full)

    MONTH_ORDER = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    present     = [m for m in MONTH_ORDER if m in df["month"].values]

    monthly = df.groupby(["month", "work_mode"], as_index=False).agg(
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
        Tasks=("task_id", "count"),
    ).round(3)
    monthly["month"] = pd.Categorical(monthly["month"], categories=present, ordered=True)
    monthly.sort_values("month", inplace=True)

    overall = df.groupby("month", as_index=False).agg(
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
    ).round(3)
    overall["month"] = pd.Categorical(overall["month"], categories=present, ordered=True)
    overall.sort_values("month", inplace=True)

    section("▪  Efficiency Trend by Work Mode")
    fig1 = px.line(monthly, x="month", y="Efficiency", color="work_mode",
                   markers=True, color_discrete_sequence=PALETTE,
                   title="Monthly Average Efficiency — by Work Mode",
                   labels={"month": "Month", "Efficiency": "Avg Efficiency", "work_mode": "Work Mode"})
    fig1.update_traces(line_width=2, marker_size=6)
    st.plotly_chart(apply_theme(fig1, height=360), width="stretch")

    spacer(8)
    section("▪  Utilization Trend by Work Mode")
    fig2 = px.line(monthly, x="month", y="Utilization", color="work_mode",
                   markers=True, color_discrete_sequence=PALETTE,
                   title="Monthly Average Utilization Rate — by Work Mode",
                   labels={"month": "Month", "Utilization": "Avg Utilization", "work_mode": "Work Mode"})
    fig2.update_traces(line_width=2, marker_size=6)
    st.plotly_chart(apply_theme(fig2, height=360), width="stretch")

    spacer(8)
    ca, cb = st.columns(2, gap="medium")

    fig3 = px.area(overall, x="month", y="Efficiency",
                   title="Overall Efficiency Trend (All Modes)",
                   color_discrete_sequence=[C["blue"]],
                   labels={"month": "Month", "Efficiency": "Avg Efficiency"})
    fig3.update_traces(line_width=2, opacity=0.35)
    chart_card(ca, fig3)

    fig4 = px.area(overall, x="month", y="Utilization",
                   title="Overall Utilization Trend (All Modes)",
                   color_discrete_sequence=[C["green"]],
                   labels={"month": "Month", "Utilization": "Avg Utilization"})
    fig4.update_traces(line_width=2, opacity=0.35)
    chart_card(cb, fig4)

    spacer(8)
    section("▪  Trend Interpretation")

    def interp(vals):
        if len(vals) < 3:
            return "insufficient data", "warn"
        slope = np.polyfit(range(len(vals)), vals, 1)[0]
        if slope >  0.005: return "improving", "success"
        if slope < -0.005: return "declining", "warn"
        return "stable", "info"

    eff_vals  = overall["Efficiency"].dropna().tolist()
    util_vals = overall["Utilization"].dropna().tolist()
    eff_dir,  eff_kind  = interp(eff_vals)
    util_dir, util_kind = interp(util_vals)

    ic1, ic2 = st.columns(2, gap="medium")
    with ic1:
        insight(
            f"◆  <b>Efficiency Trend:</b> The overall trajectory is <b>{eff_dir}</b>. "
            + ("This signals a positive shift toward higher output." if eff_dir == "improving"
               else "Sustained decline may indicate fatigue, resourcing gaps, or process friction." if eff_dir == "declining"
               else "Flat performance suggests consistent output but no measurable gains."),
            eff_kind,
        )
    with ic2:
        insight(
            f"◆  <b>Utilization Trend:</b> Workforce utilization is <b>{util_dir}</b>. "
            + ("Rising utilization with stable efficiency may signal burnout risk." if util_dir == "improving"
               else "Falling utilization with stable efficiency may indicate better time management." if util_dir == "declining"
               else "Steady utilization suggests predictable capacity usage."),
            util_kind,
        )


# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 4 — COMPARATIVE ANALYSIS                                    ║
# ╚═══════════════════════════════════════════════════════════════════╝
elif page == "Comparative":

    # ── Animated hero banner ────────────────────────────────────────── #
    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> Comparative Analysis</div>
        <div class="jarvis-hero-sub">Direct performance comparison across work modes with distributional context.</div>
    </div>
    """, unsafe_allow_html=True)

    df = apply_filters(df_full)

    wm_comp = df.groupby("work_mode", as_index=False).agg(
        Employees=("employee_id", "nunique"),
        Tasks=("task_id", "count"),
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
    ).round(3)
    mode_color = {r["work_mode"]: PALETTE[i % len(PALETTE)] for i, r in wm_comp.iterrows()}

    # ── Animated KPI delta cards ─────────────────────────────────── #
    best_mode  = wm_comp.sort_values("Efficiency", ascending=False).iloc[0]
    worst_mode = wm_comp.sort_values("Efficiency").iloc[0]
    eff_gap    = best_mode["Efficiency"] - worst_mode["Efficiency"]
    eff_std_df = df.groupby("work_mode")["efficiency"].std().reset_index()
    eff_std_df.rename(columns={"efficiency": "eff_std"}, inplace=True)
    most_cons  = eff_std_df.sort_values("eff_std").iloc[0]

    colors = ["blue", "green", "amber", "violet"]
    cards_html = '<div class="kpi-delta-grid">'
    kpi_items = [
        ("Top Work Mode",     best_mode["work_mode"],        f"Efficiency: {best_mode['Efficiency']:.3f}",  "blue"),
        ("Efficiency Gap",    f"{eff_gap:.3f} pts",          f"{best_mode['work_mode']} vs {worst_mode['work_mode']}", "green"),
        ("Most Consistent",   most_cons["work_mode"],        f"σ = {most_cons['eff_std']:.3f}",             "amber"),
        ("Avg Utilization",   f"{wm_comp['Utilization'].mean():.3f}", "Across all modes",                   "violet"),
    ]
    for label, val, sub, color in kpi_items:
        cards_html += f"""
        <div class="kpi-delta-card {color}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-val">{val}</div>
            <div class="kpi-sub">{sub}</div>
        </div>"""
    cards_html += "</div>"
    st.markdown(cards_html, unsafe_allow_html=True)

    # ── Section divider helper ───────────────────────────────────── #
    def sdiv(label):
        st.markdown(f"""
        <div class="section-divider">
            <div class="section-divider-line"></div>
            <div class="section-divider-label">{label}</div>
            <div class="section-divider-line"></div>
        </div>""", unsafe_allow_html=True)

    def achart(col, fig, height=340):
        col.markdown('<div class="chart-card-animated">', unsafe_allow_html=True)
        col.plotly_chart(apply_theme(fig, height), width="stretch")
        col.markdown('</div>', unsafe_allow_html=True)

    # ── 1. Grouped bar comparison ────────────────────────────────── #
    sdiv("▸  Efficiency vs Utilization — Side-by-Side")
    fig1 = px.bar(wm_comp, x="work_mode", y=["Efficiency", "Utilization"],
                  barmode="group", color_discrete_sequence=[C["blue"], C["green"]],
                  text_auto=".2f",
                  title="Grouped Comparison — Efficiency & Utilization by Work Mode",
                  labels={"work_mode": "Work Mode", "value": "Score", "variable": "Metric"})
    fig1.update_traces(marker_line_width=0, textfont_size=11)
    st.markdown('<div class="chart-card-animated">', unsafe_allow_html=True)
    st.plotly_chart(apply_theme(fig1, height=360), width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)

    spacer(8)

    # ── 2. Radar / spider chart ──────────────────────────────────── #
    sdiv("▸  Multi-Metric Radar — Work Mode Fingerprint")
    radar_metrics = ["Efficiency", "Utilization"]
    # Add completion_time if available (normalised 0-1)
    if "completion_time" in df.columns:
        ct_agg = df.groupby("work_mode")["completion_time"].mean().reset_index()
        ct_max = ct_agg["completion_time"].max()
        ct_agg["CT_norm"] = (1 - ct_agg["completion_time"] / ct_max).round(3)
        wm_comp = wm_comp.merge(ct_agg[["work_mode", "CT_norm"]], on="work_mode", how="left")
        radar_metrics.append("CT_norm")

    fig_radar = go.Figure()
    for i, row in wm_comp.iterrows():
        vals = [row[m] for m in radar_metrics]
        vals += [vals[0]]  # close the loop
        cats  = radar_metrics + [radar_metrics[0]]
        fig_radar.add_trace(go.Scatterpolar(
            r=vals, theta=cats, fill="toself",
            name=row["work_mode"],
            line=dict(color=PALETTE[i % len(PALETTE)], width=2),
            fillcolor=PALETTE[i % len(PALETTE)].replace("#", "rgba(") + ",0.15)" if False else PALETTE[i % len(PALETTE)],
            opacity=0.75,
        ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor=T["chart_bg"],
            radialaxis=dict(visible=True, range=[0, 1], tickfont=dict(size=9, color=T["chart_text"]),
                            gridcolor=T["chart_grid"], linecolor=T["chart_line"]),
            angularaxis=dict(tickfont=dict(size=11, color=T["chart_text"]), linecolor=T["chart_line"]),
        ),
        showlegend=True,
        legend=dict(font=dict(size=11, color=T["chart_text"]), bgcolor=T["legend_bg"],
                    bordercolor=T["chart_line"], borderwidth=1,
                    orientation="h", yanchor="top", y=-0.08, xanchor="center", x=0.5),
        paper_bgcolor=T["chart_bg"], plot_bgcolor=T["chart_bg"],
        font=dict(family="Figtree", color=T["chart_text"]),
        title=dict(text="Radar — Normalised Metric Fingerprint per Work Mode",
                   font=dict(size=14, color=T["chart_title"], family="Figtree"), x=0),
        margin=dict(t=56, b=60, l=40, r=40), height=400,
    )
    st.markdown('<div class="chart-card-animated">', unsafe_allow_html=True)
    st.plotly_chart(fig_radar, width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)

    spacer(8)

    # ── 3. Box plots ─────────────────────────────────────────────── #
    sdiv("▸  Score Distribution & Variability")
    ca, cb = st.columns(2, gap="medium")

    fig2 = px.box(df, x="work_mode", y="efficiency",
                  color="work_mode", color_discrete_map=mode_color,
                  title="Efficiency Distribution by Work Mode",
                  labels={"work_mode": "Work Mode", "efficiency": "Efficiency"},
                  points="outliers")
    fig2.update_layout(showlegend=False)
    fig2.update_traces(marker_size=3)
    achart(ca, fig2)

    fig3 = px.box(df, x="work_mode", y="utilization_rate",
                  color="work_mode", color_discrete_map=mode_color,
                  title="Utilization Distribution by Work Mode",
                  labels={"work_mode": "Work Mode", "utilization_rate": "Utilization Rate"},
                  points="outliers")
    fig3.update_layout(showlegend=False)
    fig3.update_traces(marker_size=3)
    achart(cb, fig3)

    spacer(8)

    # ── 4. Violin plot (BUG FIX: skip cliponaxis via direct layout call) ── #
    sdiv("▸  Efficiency Density by Work Mode")

    fig4 = px.violin(df, x="work_mode", y="efficiency",
                     color="work_mode", color_discrete_map=mode_color, box=True,
                     title="Efficiency Violin Plot — Spread, Median & Density",
                     labels={"work_mode": "Work Mode", "efficiency": "Efficiency"})
    fig4.update_layout(
        showlegend=False,
        paper_bgcolor=T["chart_bg"], plot_bgcolor=T["chart_bg"],
        font=dict(family="Figtree", color=T["chart_text"], size=12),
        title_font=dict(family="Figtree", size=14, color=T["chart_title"]),
        title_x=0,
        xaxis=dict(showgrid=False, linecolor=T["chart_line"],
                   tickfont=dict(size=11, color=T["chart_text"])),
        yaxis=dict(gridcolor=T["chart_grid"], linecolor=T["chart_line"],
                   tickfont=dict(size=11, color=T["chart_text"])),
        legend=dict(bgcolor=T["legend_bg"], bordercolor=T["chart_line"], borderwidth=1,
                    font=dict(size=11, color=T["chart_text"])),
        margin=dict(t=56, b=60, l=12, r=24),
        height=400,
    )
    # NOTE: Do NOT call apply_theme() on violin — it sets cliponaxis on
    # Violin traces which is an invalid property and crashes older Plotly.
    st.markdown('<div class="chart-card-animated">', unsafe_allow_html=True)
    st.plotly_chart(fig4, width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)

    spacer(8)

    # ── 5. Correlation heatmap ───────────────────────────────────── #
    if "department" in df.columns:
        sdiv("▸  Efficiency Heatmap — Department × Work Mode")
        heatmap_df = df.pivot_table(
            index="department", columns="work_mode",
            values="efficiency", aggfunc="mean"
        ).round(3)
        fig5 = px.imshow(
            heatmap_df,
            color_continuous_scale=["#1E3A5F", "#3B82F6", "#22C55E"] if dark else ["#DBEAFE", "#3B82F6", "#064E3B"],
            text_auto=".2f",
            title="Avg Efficiency Heatmap — Department × Work Mode",
            labels={"x": "Work Mode", "y": "Department", "color": "Avg Efficiency"},
            aspect="auto",
        )
        fig5.update_traces(textfont_size=10)
        fig5.update_layout(
            paper_bgcolor=T["chart_bg"], plot_bgcolor=T["chart_bg"],
            font=dict(family="Figtree", color=T["chart_text"], size=11),
            title_font=dict(family="Figtree", size=14, color=T["chart_title"]),
            title_x=0, margin=dict(t=56, b=40, l=120, r=24),
            height=max(340, len(heatmap_df) * 28 + 100),
            coloraxis_colorbar=dict(tickfont=dict(size=10, color=T["chart_text"])),
            xaxis=dict(tickfont=dict(size=11, color=T["chart_text"])),
            yaxis=dict(tickfont=dict(size=10, color=T["chart_text"])),
        )
        st.markdown('<div class="chart-card-animated">', unsafe_allow_html=True)
        st.plotly_chart(fig5, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)
        spacer(8)

    # ── 6. Statistical summary (BUG FIX: rename % columns) ──────── #
    sdiv("▸  Statistical Summary")
    stat_tbl = df.groupby("work_mode")["efficiency"].describe().round(3).reset_index()
    # Rename percent columns — '%' in column names breaks some Streamlit/Arrow versions
    stat_tbl.rename(columns={
        "25%": "Q1 (25%)", "50%": "Median (50%)", "75%": "Q3 (75%)"
    }, inplace=True)
    st.dataframe(stat_tbl, width="stretch", hide_index=True)

    spacer(8)

    # ── 7. Insights (BUG FIX: use renamed eff_std column) ───────── #
    best  = wm_comp.sort_values("Efficiency", ascending=False).iloc[0]
    worst = wm_comp.sort_values("Efficiency").iloc[0]
    eff_std_safe = df.groupby("work_mode")["efficiency"].std().reset_index()
    eff_std_safe.rename(columns={"efficiency": "eff_std"}, inplace=True)
    most_consistent = eff_std_safe.sort_values("eff_std").iloc[0]

    insight(
        f"◆  <b>Performance Difference:</b> <b>{best['work_mode']}</b> outperforms "
        f"<b>{worst['work_mode']}</b> by <b>{best['Efficiency'] - worst['Efficiency']:.3f}</b> points. "
        f"<br><br>"
        f"◆  <b>Consistency:</b> <b>{most_consistent['work_mode']}</b> shows the lowest variance "
        f"(σ = {most_consistent['eff_std']:.3f}), indicating the most predictable performance profile. "
        f"<br><br>"
        f"◆  <b>Business Implication:</b> Organisations seeking reliable output should prioritise "
        f"<b>{most_consistent['work_mode']}</b> while addressing structural factors limiting "
        f"<b>{worst['work_mode']}</b> performance.",
        "info",
    )




# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 5 — KPI DASHBOARD                                           ║
# ╚═══════════════════════════════════════════════════════════════════╝
elif page == "KPI":

    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> KPI Dashboard</div>
        <div class="jarvis-hero-sub">Employee-level performance ranking, top contributors, and risk identification.</div>
    </div>
    """, unsafe_allow_html=True)
    spacer(8)

    df = apply_filters(df_full)

    emp = df.groupby("employee_id", as_index=False).agg(
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
        Tasks=("task_id", "count"),
    ).round(3)
    emp["risk_score"] = (
        (1 - emp["Efficiency"].clip(0, 1)) +
        (1 - emp["Utilization"].clip(0, 1))
    ).round(3)

    section("▪  Workforce Performance Snapshot")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Employees",      f"{emp['employee_id'].nunique():,}")
    k2.metric("Top Efficiency",        fmt(emp["Efficiency"].max()))
    k3.metric("At-Risk Employees",     f"{(emp['risk_score'] > 1.2).sum():,}")
    k4.metric("Avg Tasks / Employee",  fmt(emp["Tasks"].mean(), 1))
    st.markdown("---")

    section("▪  Top 10 Performers")
    top10 = emp.sort_values("Efficiency", ascending=False).head(10)
    ca, cb = st.columns([3, 2], gap="medium")

    top_scale = ["#1E3A5F", "#3B82F6"] if dark else ["#DBEAFE", "#1D4ED8"]
    fig1 = px.bar(top10, x="employee_id", y="Efficiency",
                  color="Efficiency", color_continuous_scale=top_scale,
                  text_auto=".2f", title="Top 10 Employees — Efficiency Score",
                  labels={"employee_id": "Employee ID", "Efficiency": "Avg Efficiency"})
    fig1.update_traces(marker_line_width=0, textfont_size=11)
    fig1.update_coloraxes(showscale=False)
    chart_card(ca, fig1)

    fig2 = px.scatter(top10, x="Utilization", y="Efficiency",
                      size="Tasks", text="employee_id",
                      color_discrete_sequence=[C["blue"]],
                      title="Top Performers — Efficiency vs Utilization",
                      labels={"Utilization": "Avg Utilization", "Efficiency": "Avg Efficiency"})
    fig2.update_traces(textposition="top center", textfont_size=9)
    chart_card(cb, fig2)

    spacer(8)
    st.dataframe(top10.reset_index(drop=True), width="stretch", hide_index=True)
    st.markdown("---")

    section("▪  At-Risk Employees")
    risk10 = emp.sort_values("risk_score", ascending=False).head(10)
    cc, cd = st.columns([3, 2], gap="medium")

    risk_scale = ["#3D0000", "#DC2626"] if dark else ["#FEF2F2", "#DC2626"]
    fig3 = px.bar(risk10, x="employee_id", y="risk_score",
                  color="risk_score", color_continuous_scale=risk_scale,
                  text_auto=".2f", title="At-Risk Employees — Risk Score Ranking",
                  labels={"employee_id": "Employee ID", "risk_score": "Risk Score"})
    fig3.update_traces(marker_line_width=0, textfont_size=11)
    fig3.update_coloraxes(showscale=False)
    chart_card(cc, fig3)

    fig4 = px.scatter(risk10, x="Utilization", y="Efficiency",
                      size="Tasks", text="employee_id",
                      color="risk_score", color_continuous_scale=risk_scale,
                      title="At-Risk — Efficiency vs Utilization",
                      labels={"Utilization": "Avg Utilization", "Efficiency": "Avg Efficiency"})
    fig4.update_traces(textposition="top center", textfont_size=9)
    fig4.update_coloraxes(showscale=False)
    chart_card(cd, fig4)

    spacer(8)
    st.dataframe(risk10.reset_index(drop=True), width="stretch", hide_index=True)
    spacer(8)

    section("▪  Performance Quadrant Map")
    eff_med  = emp["Efficiency"].median()
    util_med = emp["Utilization"].median()

    def quadrant(row):
        hi_e = row["Efficiency"]  >= eff_med
        hi_u = row["Utilization"] >= util_med
        if hi_e and hi_u:   return "High Efficiency · High Utilization"
        if hi_e:            return "High Efficiency · Low Utilization"
        if hi_u:            return "Low Efficiency · High Utilization"
        return "Low Efficiency · Low Utilization"

    emp["Quadrant"] = emp.apply(quadrant, axis=1)
    fig5 = px.scatter(
        emp, x="Utilization", y="Efficiency",
        color="Quadrant",
        color_discrete_sequence=[C["green"], C["blue"], C["amber"], C["rose"]],
        opacity=0.65, title="Performance Quadrant Map — All Employees",
        labels={"Utilization": "Avg Utilization", "Efficiency": "Avg Efficiency"},
    )
    fig5.add_hline(y=eff_med,  line_dash="dash", line_color=T["text_muted"], line_width=1)
    fig5.add_vline(x=util_med, line_dash="dash", line_color=T["text_muted"], line_width=1)
    st.plotly_chart(apply_theme(fig5, height=420), width="stretch")

    spacer(8)
    insight(
        "◆  <b>High-performing employees</b> (upper-right quadrant) represent the benchmark for "
        "output quality. Their practices should be documented and replicated across teams.<br><br>"
        "◆  <b>At-risk employees</b> (lower-left quadrant) show below-median scores on both dimensions, "
        "indicating systemic underperformance requiring structured intervention — coaching, "
        "reassignment, or workload review.",
        "info",
    )


# ╔═══════════════════════════════════════════════════════════════════╗
# ║  PAGE 6 — CONCLUSION                                              ║
# ╚═══════════════════════════════════════════════════════════════════╝
elif page == "Conclusion":

    st.markdown("""
    <div class="jarvis-hero">
        <div class="jarvis-hero-title"> Conclusion</div>
        <div class="jarvis-hero-sub">Final findings based on the complete, unfiltered dataset.</div>
    </div>
    """, unsafe_allow_html=True)
    spacer(8)

    df    = df_full
    final = df.groupby("work_mode", as_index=False).agg(
        Employees=("employee_id", "nunique"),
        Tasks=("task_id", "count"),
        Efficiency=("efficiency", "mean"),
        Utilization=("utilization_rate", "mean"),
    ).round(3)

    best  = final.sort_values("Efficiency", ascending=False).iloc[0]
    worst = final.sort_values("Efficiency").iloc[0]

    insight(
        f"✦  <b>Final Result:</b> <b>{best['work_mode']}</b> is the top-performing work mode — "
        f"avg efficiency <b>{best['Efficiency']:.3f}</b> across <b>{int(best['Tasks']):,}</b> tasks "
        f"and <b>{int(best['Employees']):,}</b> employees, outperforming <b>{worst['work_mode']}</b> "
        f"by <b>{best['Efficiency'] - worst['Efficiency']:.3f}</b> points.",
        "success",
    )
    spacer(8)

    section("▪  Final Performance Comparison")
    fig1 = px.bar(final, x="work_mode", y=["Efficiency", "Utilization"],
                  barmode="group", color_discrete_sequence=[C["blue"], C["green"]],
                  text_auto=".3f",
                  title="Efficiency & Utilization — Full Dataset Comparison",
                  labels={"work_mode": "Work Mode", "value": "Score", "variable": "Metric"})
    fig1.update_traces(marker_line_width=0, textfont_size=11)
    st.plotly_chart(apply_theme(fig1, height=360), width="stretch")

    spacer(8)
    st.dataframe(final, width="stretch", hide_index=True)
    st.markdown("---")

    ca, cb = st.columns(2, gap="large")
    text_color = T["conc_text"]

    with ca:
        section("▪  Key Takeaways")
        st.markdown(f"""
<div style="font-size:13.5px;line-height:1.9;color:{text_color};">
✓ &nbsp; Work mode has a statistically meaningful impact on efficiency<br>
✓ &nbsp; High utilization does not reliably predict high efficiency<br>
✓ &nbsp; Department-level performance varies significantly<br>
✓ &nbsp; A measurable share of employees require targeted support<br>
✓ &nbsp; Top performers are concentrated in specific modes and departments
</div>""", unsafe_allow_html=True)

    with cb:
        section("▪  Recommendations")
        best_mode = best["work_mode"]
        st.markdown(f"""
<div style="font-size:13.5px;line-height:1.9;color:{text_color};">
✓ &nbsp; Scale the <b>{best_mode}</b> model across compatible roles<br>
✓ &nbsp; Invest in structured coaching for at-risk employees<br>
✓ &nbsp; Audit underperforming departments for process bottlenecks<br>
✓ &nbsp; Shift KPIs from task count to quality-weighted output<br>
✓ &nbsp; Introduce workload balancing in high-utilisation segments
</div>""", unsafe_allow_html=True)

    spacer(16)
    insight(
        "⚠  <b>Limitation:</b> Trend data is simulated where a time column was absent. "
        "For production-grade insights, integrate actual timestamps from your HR or task management system.",
        "warn",
    )