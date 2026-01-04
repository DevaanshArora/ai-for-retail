import streamlit as st
import pandas as pd
from data_loader import DataLoader
from kpi_monitor import KPIMonitor
from deviation_detector import DeviationDetector
from causal_analyzer import CausalAnalyzer
from action_recommender import ActionRecommender
from agent import LangChainAgent
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Retail KPI Monitor",
    page_icon="📈",
    layout="wide"
)

# Title and Description
st.title("📈 Retail KPI Monitoring & Action System")
st.markdown("""
This dashboard monitors key performance indicators, detects anomalies, 
analyzes drivers of change, and recommends actionable business strategies.
""")

# Initialize components
@st.cache_resource
def load_components():
    try:
        loader = DataLoader()
        data = loader.get_data()
        return {
            'data': data,
            'monitor': KPIMonitor(data),
            'detector': DeviationDetector(data),
            'analyzer': CausalAnalyzer(data),
            'recommender': ActionRecommender(),
            'agent': LangChainAgent(data)
        }
    except FileNotFoundError:
        st.error("kpi_data.csv not found. Please run generate_data.py first.")
        return None

components = load_components()

if components:
    data = components['data']
    monitor = components['monitor']
    detector = components['detector']
    analyzer = components['analyzer']
    recommender = components['recommender']
    agent = components['agent']

    # Sidebar for navigation
    st.sidebar.title("Navigation")
    
    # API Key Input
    api_key = st.sidebar.text_input("OpenAI API Key", type="password", help="Enter your OpenAI API Key to enable AI features.")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        # Re-initialize agent if key is provided and agent wasn't initialized or key changed
        if not agent.agent:
             agent._initialize_agent()
             # Also update recommender if needed, though recommender checks env var on init. 
             # Ideally we should re-init recommender too but let's focus on Agent first.
             # Actually, let's reload components if key changes to be safe? 
             # Or just update the agent instance.
             
    page = st.sidebar.radio("Go to", ["Dashboard", "Analysis & Actions", "AI Agent"])

    if page == "Dashboard":
        st.header("📊 Revenue Monitor")
        
        # Date range selection
        days = st.slider("Select number of days to view", min_value=7, max_value=90, value=30)
        
        # Revenue Chart
        revenue_data = monitor.get_daily_revenue().tail(days)
        st.line_chart(revenue_data.set_index('Date')['Revenue'])
        
        # Latest Metrics
        st.subheader("Latest Metrics")
        latest = monitor.get_latest_metrics()
        if not latest.empty:
            cols = st.columns(len(latest))
            for index, (i, row) in enumerate(latest.iterrows()):
                with cols[index % 3]: # Wrap around if too many categories
                    st.metric(
                        label=row['Category'],
                        value=f"${row['Revenue']:,.2f}",
                        delta=f"{row['Sales']} Sales"
                    )

        # Recent Deviations
        st.subheader("⚠️ Recent Deviations")
        deviations = detector.detect_deviations()
        if not deviations.empty:
            st.dataframe(deviations.tail(10).sort_values('Date', ascending=False))
        else:
            st.info("No significant deviations detected.")

    elif page == "Analysis & Actions":
        st.header("🔍 Causal Analysis & Recommendations")
        
        deviations = detector.detect_deviations()
        if not deviations.empty:
            # Selection for analysis
            deviation_options = deviations.apply(
                lambda x: f"{x['Date'].strftime('%Y-%m-%d')} - {x['Type']} ({x['Deviation_Pct']:.1%})", axis=1
            ).tolist()
            
            selected_option = st.selectbox("Select a deviation to analyze", deviation_options)
            
            if selected_option:
                # Extract date and type
                selected_index = deviation_options.index(selected_option)
                selected_row = deviations.iloc[selected_index]
                date = selected_row['Date']
                dev_type = selected_row['Type']
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Causal Analysis")
                    causes = analyzer.analyze_cause(date, dev_type)
                    if isinstance(causes, list):
                        for cause in causes:
                            st.write(f"• {cause}")
                    else:
                        st.write(causes)
                        
                with col2:
                    st.subheader("Recommended Actions")
                    recommendations = recommender.recommend_actions(causes)
                    for rec in recommendations:
                        st.success(f"• {rec}")
                        
        else:
            st.info("No deviations available for analysis.")

    elif page == "AI Agent":
        st.header("🤖 AI Assistant")
        st.markdown("Ask questions about your data in plain English.")
        
        if not os.environ.get("OPENAI_API_KEY"):
            st.warning("Please set OPENAI_API_KEY in .env file to use the AI Agent.")
        
        # Chat interface
        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("What would you like to know?"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = agent.query(prompt)
                    st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

else:
    st.error("Failed to initialize components.")
