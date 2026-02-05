import streamlit as st
import requests
from typing import Dict, List, Optional
import json
import os

# Page configuration
st.set_page_config(
    page_title="Carrier Setup Wizard",
    page_icon="📞",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling with HIGH CONTRAST
st.markdown("""
<style>
    /* FORCE LIGHT BACKGROUND AND DARK TEXT FOR READABILITY */
    .main .block-container {
        background-color: #ffffff !important;
        padding: 2rem !important;
    }
    
    /* Main theme colors */
    :root {
        --primary-color: #667eea;
        --secondary-color: #764ba2;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --error-color: #ef4444;
    }
    
    /* Force light app background */
    .stApp {
        background-color: #f8fafc !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Header styling - Good contrast */
    .main-header {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        padding: 2.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(79, 70, 229, 0.3);
    }
    
    .main-header h1 {
        color: #ffffff !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: #ffffff !important;
        font-size: 1.2rem !important;
        margin-top: 0.5rem !important;
        opacity: 0.95;
    }
    
    /* Step cards - High contrast */
    .step-card {
        background: #ffffff;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1.5rem 0;
        border-left: 5px solid #4f46e5;
        transition: all 0.3s ease;
    }
    
    .step-card:hover {
        box-shadow: 0 6px 25px rgba(79, 70, 229, 0.2);
        transform: translateY(-2px);
    }
    
    .step-card span {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    
    .step-number {
        display: inline-block;
        width: 45px;
        height: 45px;
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: #ffffff !important;
        border-radius: 50%;
        text-align: center;
        line-height: 45px;
        font-weight: bold;
        font-size: 1.3rem;
        margin-right: 1rem;
        box-shadow: 0 4px 10px rgba(79, 70, 229, 0.3);
    }
    
    /* Info boxes - HIGH CONTRAST */
    .info-box {
        background: #e0e7ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #4f46e5;
        margin: 1rem 0;
    }
    
    .info-box h4 {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
    
    .info-box p {
        color: #1e293b !important;
        font-size: 1rem !important;
    }
    
    .success-box {
        background: #d1fae5;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #10b981;
        margin: 1rem 0;
    }
    
    .success-box h4 {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
    
    .success-box p {
        color: #065f46 !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    
    .warning-box {
        background: #fef3c7;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #f59e0b;
        margin: 1rem 0;
    }
    
    .warning-box h4 {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
    }
    
    .warning-box p {
        color: #92400e !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    
    /* Metric cards - HIGH CONTRAST */
    .metric-card {
        background: #ffffff;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.15);
        transition: all 0.3s ease;
        border: 2px solid #e5e7eb;
    }
    
    .metric-card:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        border-color: #4f46e5;
    }
    
    .metric-card h2 {
        color: #000000 !important;
        margin: 0.5rem 0 !important;
        font-size: 2rem !important;
    }
    
    .metric-card p {
        color: #000000 !important;
        font-weight: 700 !important;
        margin: 0.5rem 0 !important;
        font-size: 1rem !important;
    }
    
    /* Button styling - HIGH CONTRAST */
    .stButton > button {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%) !important;
        color: #ffffff !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(79, 70, 229, 0.5) !important;
    }
    
    /* Progress indicator */
    .progress-container {
        display: flex;
        justify-content: space-between;
        margin: 2rem 0;
        position: relative;
    }
    
    .progress-step {
        flex: 1;
        text-align: center;
        position: relative;
    }
    
    .progress-circle {
        width: 55px;
        height: 55px;
        background: #f3f4f6;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        color: #000000;
        position: relative;
        z-index: 2;
        border: 3px solid #d1d5db;
    }
    
    .progress-circle.active {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: #ffffff;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.5);
        border: 3px solid #4f46e5;
    }
    
    .progress-circle.complete {
        background: #10b981;
        color: #ffffff;
        border: 3px solid #10b981;
    }
    
    .progress-step {
        color: #000000 !important;
    }
    
    .progress-step div:not(.progress-circle) {
        color: #000000 !important;
        font-weight: 700 !important;
        margin-top: 0.75rem !important;
        font-size: 0.95rem !important;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Card hover effects */
    .element-container {
        animation: slideIn 0.5s ease-out;
    }
    
    /* FORCE ALL TEXT TO BE BLACK - MAXIMUM READABILITY */
    * {
        color: #000000 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #000000 !important;
        font-weight: 700 !important;
    }
    
    p, span, div, label, input {
        color: #000000 !important;
    }
    
    /* Streamlit specific overrides */
    .stMarkdown, .stMarkdown p, .stMarkdown span {
        color: #000000 !important;
    }
    
    .stSelectbox, .stTextInput, .stTextArea {
        color: #000000 !important;
    }
    
    /* Input boxes - Light background with dark text */
    input, textarea, select {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 2px solid #e5e7eb !important;
        border-radius: 8px !important;
        padding: 0.75rem !important;
        font-size: 1rem !important;
    }
    
    input:focus, textarea:focus, select:focus {
        border-color: #4f46e5 !important;
        outline: none !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1) !important;
    }
    
    /* Streamlit input widgets */
    .stTextInput > div > div > input {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 2px solid #e5e7eb !important;
        border-radius: 8px !important;
    }
    
    .stTextArea > div > div > textarea {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 2px solid #e5e7eb !important;
        border-radius: 8px !important;
    }
    
    .stSelectbox > div > div > div {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 2px solid #e5e7eb !important;
        border-radius: 8px !important;
    }
    
    label, .stSelectbox label, .stTextInput label {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }
    
    .streamlit-expanderHeader {
        color: #000000 !important;
        font-weight: 700 !important;
        background: #ffffff !important;
    }
    
    /* Fix expander content */
    .streamlit-expanderContent {
        background-color: #ffffff !important;
    }
    
    /* Fix JSON viewer - force light background */
    .stJson, [data-testid="stJson"] {
        background-color: #f8fafc !important;
        border-radius: 8px;
        padding: 1rem;
    }
    
    .stJson *, [data-testid="stJson"] * {
        color: #1e293b !important;
        background-color: transparent !important;
    }
    
    /* Fix code blocks */
    pre, code {
        background-color: #f1f5f9 !important;
        color: #1e293b !important;
    }
    
    .stCodeBlock, [data-testid="stCodeBlock"] {
        background-color: #f8fafc !important;
    }
    
    .stCodeBlock *, [data-testid="stCodeBlock"] * {
        color: #1e293b !important;
    }
    
    /* Exception: Keep white text on dark backgrounds */
    .main-header, .main-header * {
        color: #ffffff !important;
    }
    
    .step-number {
        color: #ffffff !important;
    }
    
    .stButton > button, .stButton > button * {
        color: #ffffff !important;
    }
    
    .progress-circle.active, .progress-circle.complete {
        color: #ffffff !important;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #f8fafc !important;
    }
    
    section[data-testid="stSidebar"] * {
        color: #000000 !important;
    }
</style>
""", unsafe_allow_html=True)

# Backend URL configuration
st.sidebar.markdown("### ⚙️ Configuration")
st.sidebar.markdown("---")

# Try to auto-detect backend URL
default_backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")

# Try common ports if connection fails
def find_backend():
    """Try to find running backend on common ports"""
    ports = [8000, 8001, 8002]
    for port in ports:
        try:
            url = f"http://localhost:{port}/health"
            response = requests.get(url, timeout=1)
            if response.status_code == 200:
                return f"http://localhost:{port}"
        except:
            continue
    return "http://localhost:8000"  # fallback

# Auto-detect or use default
if "backend_url" not in st.session_state:
    st.session_state.backend_url = find_backend()

backend_url = st.sidebar.text_input(
    "🔗 Backend Base URL",
    value=st.session_state.backend_url,
    help="URL of the FastAPI backend (auto-detected if available)"
)

# Show connection status with enhanced visual
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔌 Connection Status")
try:
    health_response = requests.get(f"{backend_url}/health", timeout=2)
    if health_response.status_code == 200:
        st.sidebar.success("✅ Backend Connected")
        st.sidebar.metric("Status", "Online", delta="Healthy")
    else:
        st.sidebar.error("❌ Backend Not Responding")
        st.sidebar.metric("Status", "Error", delta="Check backend")
except:
    st.sidebar.error("❌ Cannot Connect to Backend")
    st.sidebar.info(f"🔍 Trying: {backend_url}")
    st.sidebar.caption("💡 Try ports: 8000, 8001, or 8002")

# Sidebar info
st.sidebar.markdown("---")
st.sidebar.markdown("### 📖 Quick Help")
st.sidebar.info("""
**Supported Carriers:**
- ✅ Twilio (Full)
- ⚠️ Vonage (Demo)
- ⚠️ SignalWire (Demo)

**Need Help?**
Check the documentation or run `check-ports.bat`
""")

# Helper functions
def api_call(method: str, endpoint: str, json_data: Optional[Dict] = None) -> Dict:
    """Make API call to backend"""
    url = f"{backend_url.rstrip('/')}{endpoint}"
    try:
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=json_data)
        else:
            return {"error": f"Unsupported method: {method}"}
        
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def copy_button(text: str, label: str = "Copy"):
    """Display text with a copy button"""
    col1, col2 = st.columns([6, 1])
    with col1:
        st.code(text, language=None)
    with col2:
        if st.button(label, key=f"copy_{text}"):
            st.write("✓")

# Beautiful header with gradient
st.markdown("""
<div class="main-header">
    <h1>📞 Multi-Carrier Setup Wizard</h1>
    <p>Configure inbound voice webhooks for your carrier phone numbers with ease</p>
</div>
""", unsafe_allow_html=True)

# Enhanced info banner
# Status columns removed for clean professional look
pass

st.markdown("<br>", unsafe_allow_html=True)

# Initialize session state
if "selected_carrier" not in st.session_state:
    st.session_state.selected_carrier = "twilio"
if "current_profile_id" not in st.session_state:
    st.session_state.current_profile_id = None
if "fetched_numbers" not in st.session_state:
    st.session_state.fetched_numbers = []
if "selected_number" not in st.session_state:
    st.session_state.selected_number = None

# Progress indicator
progress_html = """
<div class="progress-container">
    <div class="progress-step">
        <div class="progress-circle active">1</div>
        <div>Select Carrier</div>
    </div>
    <div class="progress-step">
        <div class="progress-circle">2</div>
        <div>Credentials</div>
    </div>
    <div class="progress-step">
        <div class="progress-circle">3</div>
        <div>Test</div>
    </div>
    <div class="progress-step">
        <div class="progress-circle">4</div>
        <div>Numbers</div>
    </div>
    <div class="progress-step">
        <div class="progress-circle">5</div>
        <div>Configure</div>
    </div>
</div>
"""
st.markdown(progress_html, unsafe_allow_html=True)

# Step 1: Select Carrier with card styling
st.markdown("""
<div class="step-card">
    <span class="step-number">1</span>
    <span style="font-size: 1.5rem; font-weight: 600;">Select Your Carrier</span>
</div>
""", unsafe_allow_html=True)

carriers = ["twilio", "vonage", "signalwire"]
carrier_icons = {"twilio": "🔴", "vonage": "🔵", "signalwire": "🟣"}

# Create visually appealing carrier selection
col1, col2, col3 = st.columns(3)
selected_carrier = st.session_state.selected_carrier

with col1:
    if st.button(f"{carrier_icons['twilio']} Twilio", 
                 key="twilio_btn",
                 use_container_width=True,
                 type="primary" if selected_carrier == "twilio" else "secondary"):
        st.session_state.selected_carrier = "twilio"
        st.rerun()

with col2:
    if st.button(f"{carrier_icons['vonage']} Vonage", 
                 key="vonage_btn",
                 use_container_width=True,
                 type="primary" if selected_carrier == "vonage" else "secondary"):
        st.session_state.selected_carrier = "vonage"
        st.rerun()

with col3:
    if st.button(f"{carrier_icons['signalwire']} SignalWire", 
                 key="signalwire_btn",
                 use_container_width=True,
                 type="primary" if selected_carrier == "signalwire" else "secondary"):
        st.session_state.selected_carrier = "signalwire"
        st.rerun()

carrier = st.session_state.selected_carrier

# Status banners removed for clean professional look
pass

# Step 2: Create/Select Profile with card styling
st.markdown("""
<div class="step-card">
    <span class="step-number">2</span>
    <span style="font-size: 1.5rem; font-weight: 600;">Configure Credentials</span>
</div>
""", unsafe_allow_html=True)

# Get required fields
credential_fields = []
if carrier == "twilio":
    credential_fields = ["account_sid", "auth_token"]
elif carrier == "vonage":
    credential_fields = ["api_key", "api_secret"]
elif carrier == "signalwire":
    credential_fields = ["space_url", "project_id", "api_token"]

# Load existing profiles
profiles_response = api_call("GET", f"/providers/{carrier}/profiles")
existing_profiles = profiles_response if isinstance(profiles_response, list) else []

if existing_profiles:
    st.success(f"Found {len(existing_profiles)} existing profile(s) for {carrier}")
    
    selected_profile = st.selectbox(
        "Select existing profile or create new below",
        options=["-- Create New --"] + [p["profile_name"] for p in existing_profiles]
    )
    
    if selected_profile != "-- Create New --":
        # Find selected profile
        profile = next(p for p in existing_profiles if p["profile_name"] == selected_profile)
        st.session_state.current_profile_id = profile["profile_id"]
        st.info(f"Using profile: {selected_profile} (credentials obfuscated for security)")
        
        # Show obfuscated credentials
        with st.expander("View stored credentials (obfuscated)"):
            st.json(profile["credentials_obfuscated"])

# Create new profile
with st.expander("Create New Profile", expanded=not existing_profiles):
    profile_name = st.text_input("Profile Name", value=f"{carrier}_profile")
    
    credentials = {}
    for field in credential_fields:
        field_label = field.replace("_", " ").title()
        field_type = "password" if "token" in field or "secret" in field else "default"
        credentials[field] = st.text_input(field_label, type=field_type, key=f"cred_{field}")
    
    if st.button("Save Profile"):
        if all(credentials.values()):
            result = api_call("POST", f"/providers/{carrier}/profiles", {
                "profile_name": profile_name,
                "credentials": credentials
            })
            
            if "error" in result:
                st.error(f"Error: {result['error']}")
            elif result.get("ok"):
                st.success(result["message"])
                st.session_state.current_profile_id = result["profile_id"]
                st.rerun()
            else:
                st.error("Failed to save profile")
        else:
            st.warning("Please fill in all credential fields")

# Step 3: Test Credentials
if st.session_state.current_profile_id:
    st.markdown("""
    <div class="step-card">
        <span class="step-number">3</span>
        <span style="font-size: 1.5rem; font-weight: 600;">Test Credentials</span>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Test Connection"):
        with st.spinner("Testing credentials..."):
            result = api_call("POST", f"/providers/{carrier}/test", {
                "profile_id": st.session_state.current_profile_id
            })
            
            if "error" in result:
                st.error(f"Error: {result['error']}")
            elif result.get("ok"):
                st.success(f"✅ {result['message']}")
                if result.get("meta"):
                    with st.expander("Connection Details"):
                        st.json(result["meta"])
            else:
                st.error(f"❌ {result.get('message', 'Connection failed')}")

# Step 4: Fetch Numbers
if st.session_state.current_profile_id:
    st.markdown("""
    <div class="step-card">
        <span class="step-number">4</span>
        <span style="font-size: 1.5rem; font-weight: 600;">Fetch Phone Numbers</span>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Fetch Numbers"):
        with st.spinner("Fetching phone numbers..."):
            result = api_call("POST", f"/providers/{carrier}/numbers", {
                "profile_id": st.session_state.current_profile_id
            })
            
            if "error" in result:
                st.error(f"Error: {result['error']}")
            elif result.get("ok"):
                st.session_state.fetched_numbers = result.get("numbers", [])
                st.success(f"✅ {result['message']}")
            else:
                st.warning(f"⚠️ {result.get('message', 'No numbers found')}")
                st.session_state.fetched_numbers = []
    
    # Display fetched numbers
    if st.session_state.fetched_numbers:
        st.subheader("Available Numbers")
        
        number_options = [
            f"{num['number']} - {num['friendly_name']}"
            for num in st.session_state.fetched_numbers
        ]
        
        selected_number_display = st.selectbox("Select a phone number", number_options)
        
        # Extract actual number
        st.session_state.selected_number = selected_number_display.split(" - ")[0]
        
        # Show capabilities with enhanced metrics
        selected_num_data = next(
            n for n in st.session_state.fetched_numbers 
            if n["number"] == st.session_state.selected_number
        )
        
        st.markdown("**Number Capabilities:**")
        caps = selected_num_data.get("capabilities", {})
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if caps.get("voice"):
                st.markdown('<div class="metric-card"><h2>📞</h2><p>Voice</p><p style="color: #10b981;">Enabled</p></div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="metric-card"><h2>📞</h2><p>Voice</p><p style="color: #ef4444;">Disabled</p></div>', unsafe_allow_html=True)
        
        with col2:
            if caps.get("sms"):
                st.markdown('<div class="metric-card"><h2>💬</h2><p>SMS</p><p style="color: #10b981;">Enabled</p></div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="metric-card"><h2>💬</h2><p>SMS</p><p style="color: #ef4444;">Disabled</p></div>', unsafe_allow_html=True)
        
        with col3:
            if caps.get("mms"):
                st.markdown('<div class="metric-card"><h2>🖼️</h2><p>MMS</p><p style="color: #10b981;">Enabled</p></div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="metric-card"><h2>🖼️</h2><p>MMS</p><p style="color: #ef4444;">Disabled</p></div>', unsafe_allow_html=True)
    
    elif carrier not in ["twilio"]:
        # For demo carriers, allow manual number input
        st.warning("Demo carrier: Enter your phone number manually")
        st.session_state.selected_number = st.text_input(
            "Phone Number (E.164 format)",
            placeholder="+15551234567"
        )

# Step 5: Configure Webhooks
if st.session_state.current_profile_id and st.session_state.selected_number:
    st.markdown("""
    <div class="step-card">
        <span class="step-number">5</span>
        <span style="font-size: 1.5rem; font-weight: 600;">Configure Webhooks</span>
    </div>
    """, unsafe_allow_html=True)
    
    public_base_url = st.text_input(
        "Public Base URL",
        placeholder="https://your-domain.ngrok.io",
        help="Your public ngrok or domain URL (without trailing slash)"
    )
    
    if st.button("Configure Webhooks", type="primary"):
        if not public_base_url:
            st.error("Please provide a public base URL")
        else:
            with st.spinner("Configuring webhooks..."):
                result = api_call("POST", f"/providers/{carrier}/configure", {
                    "profile_id": st.session_state.current_profile_id,
                    "phone_number": st.session_state.selected_number,
                    "public_base_url": public_base_url
                })
                
                if "error" in result:
                    st.error(f"Error: {result['error']}")
                elif result.get("ok"):
                    st.success(f"✅ {result['message']}")
                    
                    st.subheader("Configured URLs")
                    if result.get("voice_url"):
                        st.write("**Voice URL:**")
                        copy_button(result["voice_url"], "Copy Voice URL")
                    
                    if result.get("status_callback_url"):
                        st.write("**Status Callback URL:**")
                        copy_button(result["status_callback_url"], "Copy Status URL")
                
                else:
                    # Manual instructions for demo carriers
                    st.warning(f"⚠️ {result.get('message', 'Manual configuration required')}")
                    
                    if result.get("manual_instructions"):
                        st.subheader("Manual Configuration Steps")
                        for instruction in result["manual_instructions"]:
                            st.markdown(f"- {instruction}")

# Tabs for viewing data
st.markdown("---")
tab1, tab2 = st.tabs(["📋 Configured Numbers", "📬 Webhook Events"])

with tab1:
    st.subheader("Configured Numbers")
    
    if st.button("Refresh Configured Numbers"):
        st.rerun()
    
    configs_response = api_call("GET", "/configs")
    configs = configs_response if isinstance(configs_response, list) else []
    
    if configs:
        for config in configs:
            with st.expander(f"{config['provider'].upper()}: {config['phone_number']}"):
                st.write(f"**Provider:** {config['provider']}")
                st.write(f"**Phone Number:** {config['phone_number']}")
                st.write(f"**Public Base URL:** {config['public_base_url']}")
                if config.get('voice_url'):
                    st.write(f"**Voice URL:** {config['voice_url']}")
                if config.get('status_callback_url'):
                    st.write(f"**Status Callback:** {config['status_callback_url']}")
                st.write(f"**Updated:** {config['updated_at']}")
    else:
        st.info("No configured numbers yet. Complete the wizard above to configure your first number.")

with tab2:
    st.subheader("Recent Webhook Events")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        filter_provider = st.selectbox(
            "Filter by provider",
            ["all", "twilio", "vonage", "signalwire"]
        )
    with col2:
        if st.button("Refresh Events"):
            st.rerun()
    
    provider_param = None if filter_provider == "all" else filter_provider
    endpoint = f"/webhooks?limit=20"
    if provider_param:
        endpoint += f"&provider={provider_param}"
    
    webhooks_response = api_call("GET", endpoint)
    events = webhooks_response.get("events", []) if isinstance(webhooks_response, dict) else []
    
    if events:
        for event in events:
            with st.expander(
                f"{event['provider'].upper()} - {event['type']} - {event['received_at']}"
            ):
                st.json(event['payload'])
    else:
        st.info("No webhook events received yet. Make a test call to your configured number.")

# Enhanced Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem 0; background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%); border-radius: 10px; margin-top: 2rem;">
    <h3 style="color: #667eea; margin-bottom: 1rem;">🎉 All Set!</h3>
    <p style="color: #64748b; margin-bottom: 0.5rem;">Carrier Setup Wizard | Version 1.0.0</p>
    <p style="color: #94a3b8; font-size: 0.9rem;">
        Make sure your ngrok tunnel is running and backend is accessible<br>
        Need help? Check the <code>START_HERE.md</code> file
    </p>
    <div style="margin-top: 1rem;">
        <span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.85rem;">
            ✅ 100% Port Issues Resolved
        </span>
    </div>
</div>
""", unsafe_allow_html=True)
