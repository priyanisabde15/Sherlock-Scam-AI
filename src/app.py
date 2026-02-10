"""
Streamlit Dashboard for Sherlock Scam AI
Built during a hackathon weekend - still rough around the edges but it works!
TODO: Clean up the UI, add more visualizations
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
import sys

# Quick hack to make imports work - should probably use proper package structure
sys.path.append(str(Path(__file__).parent))

from risk_engine import RiskEngine
from explainability import generate_explanation

# Page config - went with wide layout because it looks better
st.set_page_config(
    page_title="Sherlock Scam AI",
    page_icon="🕵️",
    layout="wide"
)

# Initialize risk engine - using cache so we don't reload the model every time
@st.cache_resource
def load_engine():
    return RiskEngine()

engine = load_engine()

# TODO: Add model version info somewhere

# Custom CSS
st.markdown("""
<style>
.big-font {
    font-size: 24px !important;
    font-weight: bold;
}
.risk-high {
    color: #ff4444;
    font-weight: bold;
}
.risk-medium {
    color: #ff9800;
    font-weight: bold;
}
.risk-low {
    color: #4caf50;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🕵️ Sherlock Scam AI")
st.markdown("**AI-powered scam detection for social media profiles and messages**")


# Sidebar
st.sidebar.header("⚙️ Settings")
mode = st.sidebar.radio("Analysis Mode", ["Single Analysis", "Bulk Upload"])

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Model Info")


# Main content
if mode == "Single Analysis":
    st.header("🔍 Analyze Single Profile/Message")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Text Content")
        text_input = st.text_area(
            "Enter bio or message text:",
            height=150,
            placeholder="e.g., 🚨 URGENT! Free money! Click here NOW!"
        )
    
    with col2:
        st.subheader("👤 Profile Features")
        
        account_age = st.slider("Account Age (days)", 1, 1000, 100)
        follower_count = st.slider("Follower Count", 0, 10000, 500)
        post_count = st.slider("Post Count", 0, 1000, 50)
        num_links = st.slider("Number of Links", 0, 10, 1)
        messages_per_day = st.slider("Messages per Day", 0.0, 50.0, 2.0)
    
    # Analyze button
    if st.button("🔍 Analyze", type="primary", use_container_width=True):
        if not text_input:
            st.error("Please enter some text to analyze!")
        else:
            with st.spinner("Analyzing..."):
                # Prepare profile data
                profile_data = {
                    'account_age_days': account_age,
                    'follower_count': follower_count,
                    'post_count': post_count,
                    'num_links': num_links,
                    'messages_per_day': messages_per_day
                }
                
                # Get prediction
                result = engine.predict(text_input, profile_data)
                
                # Generate explanation
                explanation = generate_explanation(result, text_input, profile_data)
                
                # Display results
                st.markdown("---")
                st.header("📊 Analysis Results")
                
                # Risk score gauge
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    # Create gauge chart
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number+delta",
                        value=result['risk_score'],
                        domain={'x': [0, 1], 'y': [0, 1]},
                        title={'text': "Risk Score", 'font': {'size': 24}},
                        delta={'reference': 50},
                        gauge={
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "darkblue"},
                            'steps': [
                                {'range': [0, 40], 'color': "lightgreen"},
                                {'range': [40, 70], 'color': "yellow"},
                                {'range': [70, 100], 'color': "red"}
                            ],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 70
                            }
                        }
                    ))
                    fig.update_layout(height=300)
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.metric("Risk Level", f"{result['risk_emoji']} {result['risk_level']}")
                    st.metric("NLP Score", f"{result['nlp_score']:.1f}%")
                
                with col3:
                    st.metric("Behavior Score", f"{result['behavior_score']:.1f}%")
                    st.markdown(f"**Action:**")
                    st.markdown(f"<p style='color: {result['action_color']}; font-size: 18px;'>{result['action']}</p>", 
                               unsafe_allow_html=True)
                
                # Summary
                st.markdown("---")
                st.markdown(explanation['summary'])
                
                # Highlighted text
                st.subheader("📝 Text Analysis")
                st.markdown(explanation['highlighted_text'], unsafe_allow_html=True)
                
                # Red flags
                st.subheader("🚩 Red Flags Detected")
                if explanation['red_flags']:
                    for flag in explanation['red_flags']:
                        st.markdown(f"- {flag}")
                else:
                    st.success("No red flags detected")

else:  # Bulk Upload
    st.header("📤 Bulk Analysis")
    
    st.markdown("""
    Upload a CSV file with the following columns:
    - `text` (required)
    - `account_age_days`
    - `follower_count`
    - `post_count`
    - `num_links`
    - `messages_per_day`
    """)
    
    uploaded_file = st.file_uploader("Choose CSV file", type=['csv'])
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        
        st.success(f"✅ Loaded {len(df)} records")
        st.dataframe(df.head())
        
        if st.button("🔍 Analyze All", type="primary"):
            with st.spinner("Analyzing all records..."):
                results = []
                
                for idx, row in df.iterrows():
                    profile_data = {
                        'account_age_days': row.get('account_age_days', 100),
                        'follower_count': row.get('follower_count', 500),
                        'post_count': row.get('post_count', 50),
                        'num_links': row.get('num_links', 1),
                        'messages_per_day': row.get('messages_per_day', 2)
                    }
                    
                    result = engine.predict(row['text'], profile_data)
                    
                    results.append({
                        'text': row['text'][:50] + '...' if len(row['text']) > 50 else row['text'],
                        'risk_score': result['risk_score'],
                        'risk_level': result['risk_level'],
                        'action': result['action']
                    })
                
                results_df = pd.DataFrame(results)
                
                # Display summary
                st.markdown("---")
                st.header("📊 Bulk Analysis Results")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    high_risk = len(results_df[results_df['risk_level'] == 'HIGH'])
                    st.metric("🔴 High Risk", high_risk)
                
                with col2:
                    medium_risk = len(results_df[results_df['risk_level'] == 'MEDIUM'])
                    st.metric("🟡 Medium Risk", medium_risk)
                
                with col3:
                    low_risk = len(results_df[results_df['risk_level'] == 'LOW'])
                    st.metric("🟢 Low Risk", low_risk)
                
                # Results table
                st.subheader("📋 Detailed Results")
                st.dataframe(results_df, use_container_width=True)
                
                # Download results
                csv = results_df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Results",
                    data=csv,
                    file_name="scam_analysis_results.csv",
                    mime="text/csv"
                )

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("Built with ❤️ for safer social media")
with col2:
    st.caption("Sherlock Scam AI v1.0 (hackathon edition)")
with col3:
    st.caption("⚠️ Use responsibly - not production ready!")
