# File 3: main_pipeline.py - The main execution pipeline

main_pipeline_code = '''
#!/usr/bin/env python3
"""
Complete Financial Analysis Pipeline
From CSV bank statement to risk prediction and dashboard data preparation
"""

import json
import os
from financial_analyzer import FinancialAnalyzer
from prediction_model import FinancialRiskModel

def run_complete_analysis(csv_file_path: str, output_dir: str = "./outputs"):
    """
    Run the complete financial analysis pipeline
    
    Args:
        csv_file_path: Path to the CSV bank statement file
        output_dir: Directory to save output files
    """
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    print("="*70)
    print("COMPLETE FINANCIAL ANALYSIS PIPELINE")
    print("="*70)
    
    # Step 1: Analyze financial data
    print("\\n🔍 Step 1: Analyzing financial data from CSV...")
    analyzer = FinancialAnalyzer(csv_file_path)
    report = analyzer.generate_comprehensive_report()
    
    # Step 2: Prepare model input
    print("\\n📊 Step 2: Preparing data for ML model...")
    model_input = analyzer.prepare_model_input(report)
    
    # Save model input JSON
    model_input_path = os.path.join(output_dir, 'model_input_payload.json')
    with open(model_input_path, 'w') as f:
        json.dump(model_input, f, indent=2)
    print(f"   ✅ Model input saved: {model_input_path}")
    
    # Step 3: Make risk prediction
    print("\\n🤖 Step 3: Making risk prediction...")
    model = FinancialRiskModel()
    prediction = model.predict(model_input)
    
    # Save prediction results
    prediction_path = os.path.join(output_dir, 'prediction_results.json')
    with open(prediction_path, 'w') as f:
        json.dump(prediction, f, indent=2)
    print(f"   ✅ Prediction results saved: {prediction_path}")
    
    # Step 4: Combine data for dashboard
    print("\\n📈 Step 4: Preparing dashboard data...")
    dashboard_data = {
        'financial_analysis': report,
        'model_input': model_input,
        'prediction': prediction,
        'pipeline_status': 'completed',
        'files_generated': [
            model_input_path,
            prediction_path
        ]
    }
    
    dashboard_data_path = os.path.join(output_dir, 'dashboard_data.json')
    with open(dashboard_data_path, 'w') as f:
        json.dump(dashboard_data, f, indent=2)
    print(f"   ✅ Dashboard data saved: {dashboard_data_path}")
    
    # Display summary
    print("\\n" + "="*50)
    print("ANALYSIS SUMMARY")
    print("="*50)
    metrics = model_input['customer_data']['financial_metrics']
    print(f"Monthly Income: ₹{metrics['monthly_income']:,.2f}")
    print(f"Income Stability: {metrics['income_stability_score']}/100")
    print(f"Debt-to-Income Ratio: {metrics['debt_to_income_ratio']:.1%}")
    print(f"Average Balance: ₹{metrics['average_balance']:,.2f}")
    print(f"\\n🎯 RISK PREDICTION: {prediction['risk_category']}")
    print(f"📊 Risk Score: {prediction['risk_score']}/12")
    print(f"✅ Approval Probability: {prediction['approval_probability']}%")
    print(f"💡 Recommendation: {prediction['recommendation']}")
    
    if prediction['risk_factors']:
        print(f"⚠️ Risk Factors: {', '.join(prediction['risk_factors'])}")
    
    print("\\n" + "="*50)
    print("FILES GENERATED")
    print("="*50)
    print(f"1. {model_input_path}")
    print(f"2. {prediction_path}")
    print(f"3. {dashboard_data_path}")
    print("\\n🚀 Ready for dashboard! Run: streamlit run dashboard.py")
    
    return dashboard_data

if __name__ == "__main__":
    # Run the complete pipeline
    csv_file = "correlated_bank_statement.csv"  # Update path as needed
    
    if os.path.exists(csv_file):
        dashboard_data = run_complete_analysis(csv_file)
    else:
        print(f"❌ Error: CSV file '{csv_file}' not found!")
        print("Please ensure the bank statement CSV file is in the current directory.")
'''

# Save the main pipeline
with open('main_pipeline.py', 'w') as f:
    f.write(main_pipeline_code)

print("Created main_pipeline.py")