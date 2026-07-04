import streamlit as st
import pandas as pd

# 1. Page window setup (Keeping sidebar open)
st.set_page_config(
    page_title="RiseWave Portal", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Advanced CSS to fix Text Visibility on Metric Cards
st.markdown("""
    <style>
    /* Main Page Background stays Light/Clean */
    .stApp { background-color: #F8FAFC !important; color: #1E293B !important; }
    
    /* Main Content Top Layout Padding */
    .main-header { text-align: left; margin-top: 10px; margin-bottom: 25px; }
    .main-title { font-size: 30px !important; font-weight: 800 !important; color: #1E3A8A !important; }
    .sub-title { color: #64748B !important; font-size: 15px; }
    
    /* DARK SIDEBAR BACKGROUND CONFIGURATION */
    [data-testid="stSidebar"] {
        background-color: #0F172A !important; 
        border-right: 1px solid #1E293B !important;
    }
    
    /* Turning sidebar text labels clean white */
    [data-testid="stSidebar"] * {
        color: #F1F5F9 !important; 
    }
    
    /* METRIC CARDS TEXT VISIBILITY FIX (CRITICAL FIX) */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        padding: 20px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
    /* Forcing Label Text to be Dark Slate Gray */
    div[data-testid="stMetric"] label {
        color: #334155 !important;
        font-weight: 600 !important;
    }
    /* Forcing Big Number Text to be Navy Blue */
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #1E3A8A !important;
        font-weight: 800 !important;
    }
    
    /* Navigation Tabs Style */
    .stTabs [data-baseweb="tab-list"] { gap: 12px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 12px 28px;
        border-radius: 8px;
        font-weight: 600;
        color: #475569;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1E3A8A !important;
        color: #FFFFFF !important;
        border-color: #1E3A8A !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Safe Loading of Data Sheet
try:
    df = pd.read_csv("final_intern_report.csv")
except FileNotFoundError:
    st.error("Data tracking sheet 'final_intern_report.csv' not detected.")
    st.stop()

# ==================== 1. LOGO INSIDE THE DARK SIDEBAR ====================
with st.sidebar:
    st.markdown("<br>", unsafe_allow_html=True)
    try:
        st.image("1000065997.jpeg", width=130)
    except Exception:
        st.warning("Logo file missing.")
    
    st.markdown("<br><hr style='border-color: #334155;'>", unsafe_allow_html=True)
    st.markdown("### **System Console**")
    st.markdown("**Role:** Corporate Admin")
    st.markdown("**Core:** Production v2.0")
    st.markdown("<hr style='border-color: #334155;'>", unsafe_allow_html=True)
    st.caption("Authorized Workspace Only")

# ==================== 2. LOGO INSIDE THE MAIN PAGE TOP HEADER ====================
col_main_logo, col_main_text = st.columns([1, 5])

with col_main_logo:
    try:
        st.image("1000065997.jpeg", width=120)
    except Exception:
        pass

with col_main_text:
    st.markdown("""
    <div class='main-header'>
        <div class='main-title'>Intern Performance Management Portal</div>
        <div class='sub-title'>RiseWave Software Solution — Enterprise Data Registry</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 4. Tabs Layout
tab_overview, tab_search, tab_charts = st.tabs([
    "Executive Overview Dashboard", 
    "Advanced Filter Search Engine", 
    "Statistical Distribution Matrix"
])

# ==================== TAB 1: EXECUTIVE OVERVIEW ====================
with tab_overview:
    st.markdown("### Core Operational Performance Index")
    
    # Grid column displaying metrics clearly with proper dark text
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(label="Total Tracked Intern Assets", value=len(df))
    
    completed = len(df[df['Project_Status'] == 'Completed'])
    c2.metric(label="Project Sprints Delivered", value=completed)
    c3.metric(label="Active Sprints Pending", value=len(df) - completed)
    
    top_performer = df.loc[df['Completion_Percentage'].idxmax()]['NAME']
    c4.metric(label="Peak Evaluation Performer", value=top_performer)
    
    st.markdown("---")
    st.markdown("### Master Ledger Logs")
    st.dataframe(df, width=1300)

# ==================== TAB 2: INTERACTIVE SEARCH PORTAL ====================
with tab_search:
    st.markdown("### System Control Parameter Filters")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        selected_domain = st.selectbox("Department Sector Track:", ["All Tracks"] + list(df['DOMAIN'].unique()))
    with col_f2:
        selected_status = st.selectbox("Project Lifecycle Boundary:", ["All Parameters", "Completed", "In Progress"])
        
    filtered_df = df.copy()
    if selected_domain != "All Tracks":
        filtered_df = filtered_df[filtered_df['DOMAIN'] == selected_domain]
    if selected_status != "All Parameters":
        filtered_df = filtered_df[filtered_df['Project_Status'] == selected_status]
        
    st.dataframe(filtered_df, width=1300)

# ==================== TAB 3: STATISTICAL ANALYTICS ====================
with tab_charts:
    st.markdown("### Analytical Data Visualizations")
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        st.write("**Performance Categorization Split**")
        st.bar_chart(df['Performance_Category'].value_counts())
    with col_g2:
        st.write("**Operational Domain Track Split**")
        st.bar_chart(df['DOMAIN'].value_counts())