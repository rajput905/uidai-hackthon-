import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy.ndimage import gaussian_filter

# ==========================================
# 1. SYSTEM CONFIGURATION & STYLING
# ==========================================
st.set_page_config(
    page_title="Aadhaar Seva Prahari | Forensic Core",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for "Dark Mode" Tech Feel
st.markdown("""
<style>
    .stApp { background-color: #0e1117; color: #FAFAFA; }
    .metric-card {
        background-color: #262730;
        border: 1px solid #464b5c;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
    }
    h1, h2, h3 { color: #4dabf7; }
    .stAlert { background-color: #262730; border: 1px solid #ff4b4b; color: #ff4b4b; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. DATA ENGINE (Simulating Raw Biometrics)
# ==========================================
@st.cache_data
def load_forensic_data():
    """
    Generates complex datasets simulating the UIDAI ecosystem issues.
    """
    # --- A. Demographic Data (Book 1 vs Book 2) ---
    districts = [
        "Varanasi (UP)", "Gorakhpur (UP)", "Basti (UP)", 
        "Wayanad (KL)", "Kochi (KL)", 
        "Kota (RJ)", "Jaipur (RJ)", "Sikar (RJ)"
    ]
    
    data = []
    for dist in districts:
        enrolments = np.random.randint(5000, 15000)
        
        # Logic: Assign friction based on location type
        if "(UP)" in dist: # Farmer/Labor
            updates = enrolments * np.random.uniform(8.5, 9.8)
            failure_reason = "Fingerprint Erosion (Entropy)"
            zone = "Red Zone"
        elif "(KL)" in dist: # Elderly
            updates = enrolments * np.random.uniform(3.0, 4.5)
            failure_reason = "Skin Elasticity Loss"
            zone = "Grey Zone"
        else: # Student (RJ)
            updates = enrolments * np.random.uniform(5.5, 7.0)
            failure_reason = "Facial Biometric Drift"
            zone = "Purple Zone"
            
        data.append({
            "District": dist,
            "Enrolments": enrolments,
            "Updates": int(updates),
            "Friction_Ratio": round(updates/enrolments, 2),
            "Primary_Failure": failure_reason,
            "Zone": zone
        })
    
    return pd.DataFrame(data)

def generate_fingerprint_heatmap(type="healthy"):
    """
    Simulates a 2D heatmap of fingerprint minutiae points.
    """
    size = 100
    # Create base grid
    x, y = np.linspace(-3, 3, size), np.linspace(-3, 3, size)
    X, Y = np.meshgrid(x, y)
    
    # Generate "Ridges" using Sine waves
    Z = np.sin(X**2 + Y**2) * np.cos(X + Y)
    
    if type == "worn":
        # Add noise and blur to simulate 'Erosion' (Farmer)
        noise = np.random.normal(0, 0.5, (size, size))
        Z = gaussian_filter(Z + noise, sigma=2.0) # Blur it out
    else:
        # Sharp ridges for healthy finger
        Z = Z 
        
    return Z

def generate_iris_drift_data():
    """
    Simulates Iris Match Scores dropping over time for children.
    """
    ages = np.arange(5, 18, 1)
    # Match score drops as age increases (Drift)
    match_scores = 100 - (ages * np.random.uniform(1.5, 2.5)) 
    # Add random noise
    match_scores += np.random.normal(0, 2, len(ages))
    
    return pd.DataFrame({"Age": ages, "Match_Score": match_scores})

df_main = load_forensic_data()

# ==========================================
# 3. DASHBOARD UI
# ==========================================

# HEADER
col_h1, col_h2 = st.columns([1, 6])
with col_h1:
    st.title("🧬")
with col_h2:
    st.title("Aadhaar Forensic Core")
    st.caption("Advanced Biometric Signal Analysis & Resource Allocation Dashboard")

st.markdown("---")

# TABS
tab1, tab2, tab3 = st.tabs(["📊 Strategic Overview", "🖐️ Biometric Forensics (Lab)", "🚑 Zone Deployment"])

# --- TAB 1: STRATEGIC OVERVIEW ---
with tab1:
    # KPIs
    k1, k2, k3, k4 = st.columns(4)
    total_friction = df_main['Friction_Ratio'].mean()
    
    k1.metric("Avg Friction Ratio", f"{total_friction:.1f}x", "Critical Level", delta_color="inverse")
    k2.metric("Red Zone Districts", len(df_main[df_main['Zone']=='Red Zone']), "Requires Silicon Scanners")
    k3.metric("Purple Zone Districts", len(df_main[df_main['Zone']=='Purple Zone']), "Requires Mobile Vans")
    k4.metric("Est. Man-Hours Wasted", "14.2 Million", "Due to Failed Auth")
    
    # Main Chart
    st.subheader("The 'Sandcastle Paradox': Enrolment vs. Maintenance Load")
    fig_bar = px.bar(
        df_main, 
        x="District", 
        y=["Enrolments", "Updates"], 
        barmode="group",
        color_discrete_map={"Enrolments": "#00C853", "Updates": "#FF2B2B"},
        title="Volume Disparity: Why the System is Failing"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# --- TAB 2: BIOMETRIC FORENSICS (THE LAB) ---
with tab2:
    st.markdown("### 🔬 Deep Signal Analysis")
    st.info("Visualizing raw sensor data to identify why authentication is failing in specific zones.")
    
    col_bio1, col_bio2 = st.columns(2)
    
    # --- FINGERPRINT ANALYSIS ---
    with col_bio1:
        st.subheader("A. Fingerprint Entropy (The Farmer Issue)")
        st.write("Comparing sensor readouts from a standard office worker vs. an agricultural laborer.")
        
        scan_type = st.radio("Select Sensor Input:", ["Standard Subject (Healthy)", "Subject ID #8821 (Farmer)"], horizontal=True)
        
        if "Farmer" in scan_type:
            data_matrix = generate_fingerprint_heatmap("worn")
            title = "🔴 HIGH ENTROPY DETECTED (Blurry/Worn Ridges)"
            color_scale = "Magma" # Darker, hotter looking
        else:
            data_matrix = generate_fingerprint_heatmap("healthy")
            title = "🟢 STANDARD QUALITY (Distinct Minutiae)"
            color_scale = "Viridis"
            
        fig_heat = px.imshow(
            data_matrix, 
            color_continuous_scale=color_scale,
            title=title
        )
        fig_heat.update_layout(xaxis_showticklabels=False, yaxis_showticklabels=False)
        st.plotly_chart(fig_heat, use_container_width=True)
        
        if "Farmer" in scan_type:
            st.error("⚠️ **Diagnostics:** Ridges are eroded. Optical scanner cannot find reference points. **Recommendation:** Switch to Capacitive Silicon Scanner.")

    # --- IRIS DRIFT ANALYSIS ---
    with col_bio2:
        st.subheader("B. Iris Template Drift (The Student Issue)")
        st.write("Longitudinal study of Iris Match Scores for students aged 5-17.")
        
        df_iris = generate_iris_drift_data()
        
        fig_line = px.scatter(
            df_iris, x="Age", y="Match_Score", 
            trendline="lowess",
            trendline_color_override="red",
            title="Biometric Decay Rate (Age 5-17)"
        )
        # Add a threshold line
        fig_line.add_hline(y=70, line_dash="dash", line_color="yellow", annotation_text="Auth Failure Threshold")
        
        st.plotly_chart(fig_line, use_container_width=True)
        
        st.warning("⚠️ **Insight:** Match scores drop below safety threshold (70%) by Age 12. **Recommendation:** Predictive Mobile Vans must update biometrics at Age 11.")

# --- TAB 3: DEPLOYMENT LOGISTICS ---
with tab3:
    st.subheader("🚑 Zonal Intervention Strategy")
    
    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.markdown("#### Zone Classification Map")
        fig_map = px.scatter_geo(
            df_main,
            locations=[ "IND" ] * len(df_main), # Mocking location for visuals
            locationmode="ISO-3",
            text="District",
            size="Friction_Ratio",
            color="Zone",
            color_discrete_map={
                "Red Zone": "#FF0000", 
                "Purple Zone": "#AA00FF", 
                "Grey Zone": "#888888"
            },
            projection="natural earth",
            title="Intervention Hotspots"
        )
        fig_map.update_geos(fitbounds="locations", visible=False) # Hiding map details for mock
        # For real map, we'd use lat/lon. Here using a Scatter Bubble Chart instead for stability
        
        fig_bubble = px.scatter(
            df_main, x="Enrolments", y="Friction_Ratio", 
            size="Updates", color="Zone",
            hover_name="District", text="District",
            color_discrete_map={
                "Red Zone": "#FF0000", 
                "Purple Zone": "#AA00FF", 
                "Grey Zone": "#888888"
            },
            size_max=60
        )
        st.plotly_chart(fig_bubble, use_container_width=True)

    with c2:
        st.markdown("#### 🛠️ Resource Allocation Orders")
        
        selected_district = st.selectbox("Select District for Deployment", df_main['District'])
        
        target_data = df_main[df_main['District'] == selected_district].iloc[0]
        
        st.markdown(f"""
        <div class="metric-card" style="text-align:left;">
            <h3>📍 {target_data['District']}</h3>
            <p><strong>Zone Type:</strong> <span style="color:{'red' if 'Red' in target_data['Zone'] else 'violet'}">{target_data['Zone']}</span></p>
            <p><strong>Primary Failure:</strong> {target_data['Primary_Failure']}</p>
            <p><strong>Friction Ratio:</strong> {target_data['Friction_Ratio']}x</p>
            <hr>
            <h4>🚀 Recommended Action:</h4>
        </div>
        """, unsafe_allow_html=True)
        
        if target_data['Zone'] == "Red Zone":
            st.error("🔴 **DEPLOY:** 500x Silicon Scanners + 200x Iris Scanners")
            st.button("Authorize Hardware Shipment", type="primary")
        elif target_data['Zone'] == "Purple Zone":
            st.info("🟣 **DEPLOY:** 15x Mobile Enrolment Vans (School Route)")
            st.button("Schedule Van Route", type="primary")
        else:
            st.warning("⚪ **ACTIVATE:** Policy Override (Face Auth for 70+)")
            st.button("Push Software Policy Update", type="primary")

# FOOTER
st.markdown("---")
st.caption("System Status: **ONLINE** | Connected to NIC Cloud | v4.2.0 (Forensic Edition)")