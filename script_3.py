# File 4: dashboard.py - Complete Streamlit dashboard

dashboard_code = '''
import streamlit as st
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Configure Streamlit page
st.set_page_config(
    page_title="Financial Risk Assessment Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .risk-high { color: #FF4B4B; font-weight: bold; }
    .risk-moderate { color: #FFA500; font-weight: bold; }
    .risk-low { color: #90EE90; font-weight: bold; }
    .risk-very-low { color: #00FF00; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_dashboard_data():
    """Load the complete dashboard data"""
    try:
        with open('./outputs/dashboard_data.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error("Dashboard data not found! Please run main_pipeline.py first.")
        st.stop()
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()

def display_risk_prediction(prediction):
    """Display risk prediction with color coding"""
    risk_category = prediction['risk_category']
    risk_score = prediction['risk_score']
    approval_prob = prediction['approval_probability']
    
    # Color coding based on risk
    if risk_category == "High Risk":
        color = "#FF4B4B"
    elif risk_category == "Moderate Risk":
        color = "#FFA500"
    elif risk_category == "Low Risk":
        color = "#90EE90"
    else:
        color = "#00FF00"
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"### Risk Category")
        st.markdown(f'<div style="color: {color}; font-size: 2em; font-weight: bold;">{risk_category}</div>', 
                   unsafe_allow_html=True)
    
    with col2:
        st.metric("Risk Score", f"{risk_score}/12", help="Lower scores indicate lower risk")
    
    with col3:
        st.metric("Approval Probability", f"{approval_prob}%", help="Likelihood of loan approval")

def create_financial_overview_chart(metrics):
    """Create financial overview radar chart"""
    # Normalize metrics for radar chart (0-100 scale)
    categories = ['Income Level', 'Income Stability', 'Debt Management', 
                 'Balance Health', 'Financial Discipline']
    
    # Calculate normalized scores
    income_score = min(100, (metrics['monthly_income'] / 50000) * 100)
    stability_score = metrics['income_stability_score']
    debt_score = max(0, 100 - (metrics['debt_to_income_ratio'] * 200))
    balance_score = min(100, (metrics['average_balance'] / 50000) * 100)
    discipline_score = max(0, 100 - (metrics['expense_to_income_ratio'] * 125))
    
    values = [income_score, stability_score, debt_score, balance_score, discipline_score]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Financial Profile',
        line_color='rgb(32, 201, 151)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=False,
        title="Financial Health Overview"
    )
    
    return fig

def create_income_expense_chart(metrics):
    """Create income vs expense comparison chart"""
    categories = ['Monthly Income', 'Monthly Expenses', 'Disposable Income']
    values = [
        metrics['monthly_income'],
        metrics['monthly_income'] - metrics['disposable_income'],
        metrics['disposable_income']
    ]
    colors = ['#00cc96', '#ff6692', '#ab63fa']
    
    fig = go.Figure(data=[
        go.Bar(x=categories, y=values, marker_color=colors)
    ])
    
    fig.update_layout(
        title="Monthly Income vs Expenses",
        yaxis_title="Amount (₹)",
        showlegend=False
    )
    
    return fig

def main():
    """Main dashboard function"""
    # Title and header
    st.title("💰 Financial Risk Assessment Dashboard")
    st.markdown("---")
    
    # Load data
    data = load_dashboard_data()
    
    financial_analysis = data['financial_analysis']
    prediction = data['prediction']
    metrics = data['model_input']['customer_data']['financial_metrics']
    
    # Sidebar with key information
    with st.sidebar:
        st.header("📊 Analysis Overview")
        st.info(f"Analysis Date: {financial_analysis['analysis_date'][:10]}")
        st.info(f"Transactions: {financial_analysis['data_period']['total_transactions']}")
        st.info(f"Period: {financial_analysis['data_period']['months_analyzed']} months")
        
        st.header("🎯 Quick Stats")
        st.metric("Monthly Income", f"₹{metrics['monthly_income']:,.0f}")
        st.metric("Debt Ratio", f"{metrics['debt_to_income_ratio']:.1%}")
        st.metric("Avg Balance", f"₹{metrics['average_balance']:,.0f}")
    
    # Main content
    # Risk Prediction Section
    st.header("🎯 Risk Assessment Results")
    display_risk_prediction(prediction)
    
    # Recommendation
    st.markdown("### 💡 Recommendation")
    st.info(prediction['recommendation'])
    
    # Risk factors if any
    if prediction['risk_factors']:
        st.markdown("### ⚠️ Risk Factors Identified")
        for factor in prediction['risk_factors']:
            st.warning(f"• {factor}")
    
    st.markdown("---")
    
    # Financial Metrics Section
    st.header("📈 Detailed Financial Analysis")
    
    # Create two columns for metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Income Analysis")
        st.metric("Average Monthly Credits", f"₹{metrics['monthly_income']:,.2f}")
        st.metric("Income Stability Score", f"{metrics['income_stability_score']}/100")
        st.metric("Income Variability", f"{metrics['income_variability']:.3f}")
        st.metric("Salary Dependency", f"{metrics['salary_dependency']:.1%}")
    
    with col2:
        st.subheader("Expense & Balance Analysis")
        st.metric("Debt-to-Income Ratio", f"{metrics['debt_to_income_ratio']:.1%}")
        st.metric("Expense-to-Income Ratio", f"{metrics['expense_to_income_ratio']:.1%}")
        st.metric("Disposable Income", f"₹{metrics['disposable_income']:,.2f}")
        st.metric("Balance Volatility", f"₹{metrics['balance_volatility']:,.0f}")
    
    st.markdown("---")
    
    # Charts Section
    st.header("📊 Visual Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Financial overview radar chart
        radar_fig = create_financial_overview_chart(metrics)
        st.plotly_chart(radar_fig, use_container_width=True)
    
    with col2:
        # Income vs expense chart
        income_expense_fig = create_income_expense_chart(metrics)
        st.plotly_chart(income_expense_fig, use_container_width=True)
    
    # Detailed breakdown in expandable sections
    with st.expander("📋 Detailed Financial Breakdown"):
        st.json(financial_analysis['metrics'])
    
    with st.expander("🤖 Model Prediction Details"):
        st.json(prediction)
    
    # Footer
    st.markdown("---")
    st.markdown("*Dashboard generated from bank statement analysis pipeline*")
    st.caption(f"Confidence Level: {prediction.get('confidence_level', 'Medium')} | "
              f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
'''

# Save the dashboard
with open('dashboard.py', 'w') as f:
    f.write(dashboard_code)

print("Created dashboard.py")