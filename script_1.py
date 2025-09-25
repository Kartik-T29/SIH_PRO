# File 2: prediction_model.py - The ML model for risk classification

prediction_model_code = '''
import json
import numpy as np
from typing import Dict, Any

class FinancialRiskModel:
    """
    Financial Risk Assessment Model
    Classifies customers into risk categories based on financial metrics
    """
    
    def __init__(self):
        """Initialize the model with predefined risk thresholds"""
        self.risk_weights = {
            'low_income': 2.5,
            'high_debt_ratio': 3.0,
            'low_stability': 2.0,
            'low_balance': 1.5,
            'high_expenses': 2.0,
            'high_volatility': 1.0
        }
        
        self.thresholds = {
            'low_income_threshold': 20000,
            'high_debt_ratio_threshold': 0.5,
            'low_stability_threshold': 60,
            'low_balance_threshold': 15000,
            'high_expense_ratio_threshold': 0.8,
            'high_volatility_threshold': 10000
        }
    
    def calculate_risk_score(self, metrics: Dict[str, float]) -> float:
        """Calculate risk score based on financial metrics"""
        risk_score = 0.0
        risk_factors = []
        
        # Check each risk factor
        if metrics['monthly_income'] < self.thresholds['low_income_threshold']:
            risk_score += self.risk_weights['low_income']
            risk_factors.append('Low Income')
        
        if metrics['debt_to_income_ratio'] > self.thresholds['high_debt_ratio_threshold']:
            risk_score += self.risk_weights['high_debt_ratio']
            risk_factors.append('High Debt Ratio')
        
        if metrics['income_stability_score'] < self.thresholds['low_stability_threshold']:
            risk_score += self.risk_weights['low_stability']
            risk_factors.append('Low Income Stability')
        
        if metrics['average_balance'] < self.thresholds['low_balance_threshold']:
            risk_score += self.risk_weights['low_balance']
            risk_factors.append('Low Average Balance')
        
        if metrics['expense_to_income_ratio'] > self.thresholds['high_expense_ratio_threshold']:
            risk_score += self.risk_weights['high_expenses']
            risk_factors.append('High Expense Ratio')
        
        if metrics['balance_volatility'] > self.thresholds['high_volatility_threshold']:
            risk_score += self.risk_weights['high_volatility']
            risk_factors.append('High Balance Volatility')
        
        return risk_score, risk_factors
    
    def classify_risk(self, metrics: Dict[str, float]) -> Dict[str, Any]:
        """Classify customer risk level"""
        risk_score, risk_factors = self.calculate_risk_score(metrics)
        
        # Determine risk category
        if risk_score >= 7.0:
            risk_category = "High Risk"
            risk_color = "#FF4B4B"
            recommendation = "Loan application requires additional documentation and collateral"
        elif risk_score >= 4.0:
            risk_category = "Moderate Risk"
            risk_color = "#FFA500"
            recommendation = "Loan application requires careful review and moderate interest rate"
        elif risk_score >= 2.0:
            risk_category = "Low Risk"
            risk_color = "#90EE90"
            recommendation = "Loan application can be approved with standard terms"
        else:
            risk_category = "Very Low Risk"
            risk_color = "#00FF00"
            recommendation = "Loan application can be approved with preferential rates"
        
        # Calculate approval probability
        approval_probability = max(0, min(100, 100 - (risk_score * 10)))
        
        return {
            'risk_category': risk_category,
            'risk_score': round(risk_score, 2),
            'risk_factors': risk_factors,
            'risk_color': risk_color,
            'approval_probability': round(approval_probability, 1),
            'recommendation': recommendation,
            'confidence_level': 'High' if len(risk_factors) >= 2 else 'Medium' if len(risk_factors) == 1 else 'Low'
        }
    
    def predict(self, financial_data: Dict[str, Any]) -> Dict[str, Any]:
        """Main prediction method"""
        metrics = financial_data['customer_data']['financial_metrics']
        prediction = self.classify_risk(metrics)
        
        # Add timestamp and customer info
        prediction.update({
            'prediction_timestamp': financial_data['timestamp'],
            'analysis_period_months': financial_data['customer_data']['analysis_period_months'],
            'transaction_count': financial_data['customer_data']['transaction_count']
        })
        
        return prediction

def load_and_predict(json_file_path: str) -> Dict[str, Any]:
    """Convenience function to load data and make prediction"""
    with open(json_file_path, 'r') as f:
        financial_data = json.load(f)
    
    model = FinancialRiskModel()
    prediction = model.predict(financial_data)
    
    return prediction, financial_data
'''

# Save the prediction model
with open('prediction_model.py', 'w') as f:
    f.write(prediction_model_code)

print("Created prediction_model.py")