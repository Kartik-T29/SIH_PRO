# Create a complete end-to-end system connecting CSV data to dashboard
# File 1: financial_analyzer.py - The core analysis module

financial_analyzer_code = '''
import pandas as pd
import json
from datetime import datetime
import numpy as np
from typing import Dict, Any

def convert_numpy_types(obj):
    """Convert numpy types to native Python types for JSON serialization"""
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    return obj

class FinancialAnalyzer:
    """
    A comprehensive financial analyzer that processes bank statement data
    and calculates key financial metrics for credit assessment.
    """
    
    def __init__(self, csv_file_path: str):
        """Initialize with CSV file path"""
        self.csv_file_path = csv_file_path
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load and preprocess the CSV data"""
        try:
            self.df = pd.read_csv(self.csv_file_path)
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            self.df['Month'] = self.df['Date'].dt.to_period('M')
            print(f"Successfully loaded {len(self.df)} transactions")
            print(f"Data period: {self.df['Date'].min().date()} to {self.df['Date'].max().date()}")
        except Exception as e:
            print(f"Error loading data: {e}")
            raise
    
    def calculate_avg_monthly_credits(self) -> float:
        """Calculate average monthly credit amount"""
        credits = self.df[self.df['Transaction_Type'] == 'Credit']
        monthly_credits = credits.groupby('Month')['Amount'].sum()
        avg_monthly_credits = float(monthly_credits.mean())
        return round(avg_monthly_credits, 2)
    
    def calculate_income_stability(self) -> Dict[str, Any]:
        """Calculate income stability metrics"""
        credits = self.df[self.df['Transaction_Type'] == 'Credit']
        monthly_credits = credits.groupby('Month')['Amount'].sum()
        
        # Coefficient of variation (lower = more stable)
        cv = float(monthly_credits.std() / monthly_credits.mean())
        
        # Separate salary vs freelance income
        salary_income = float(credits[credits['Description'] == 'Salary']['Amount'].sum())
        freelance_income = float(credits[credits['Description'] == 'Freelance']['Amount'].sum())
        total_income = salary_income + freelance_income
        
        salary_ratio = salary_income / total_income if total_income > 0 else 0
        freelance_ratio = freelance_income / total_income if total_income > 0 else 0
        
        # Stability score (0-100, higher = more stable)
        cv_score = max(0, 50 * (1 - min(cv, 1)))
        salary_score = 30 * salary_ratio
        consistency_score = 20 * (len(monthly_credits) / 3)
        
        stability_score = min(100, cv_score + salary_score + consistency_score)
        
        return {
            'coefficient_of_variation': round(cv, 4),
            'salary_income_ratio': round(salary_ratio, 4),
            'freelance_income_ratio': round(freelance_ratio, 4),
            'stability_score': round(stability_score, 2),
            'monthly_income_variance': round(float(monthly_credits.var()), 2)
        }
    
    def calculate_debt_to_income_ratio(self) -> Dict[str, float]:
        """Calculate debt-to-income ratio based on fixed obligations"""
        credits = self.df[self.df['Transaction_Type'] == 'Credit']
        monthly_income = float(credits.groupby('Month')['Amount'].sum().mean())
        
        debits = self.df[self.df['Transaction_Type'] == 'Debit']
        debt_categories = ['EMI', 'Rent']
        monthly_debt = float(debits[debits['Description'].isin(debt_categories)].groupby('Month')['Amount'].sum().mean())
        
        monthly_expenses = float(debits.groupby('Month')['Amount'].sum().mean())
        
        debt_to_income = monthly_debt / monthly_income if monthly_income > 0 else 0
        expense_to_income = monthly_expenses / monthly_income if monthly_income > 0 else 0
        
        return {
            'debt_to_income_ratio': round(debt_to_income, 4),
            'total_expense_to_income_ratio': round(expense_to_income, 4),
            'monthly_debt_obligations': round(monthly_debt, 2),
            'monthly_income': round(monthly_income, 2),
            'monthly_expenses': round(monthly_expenses, 2),
            'disposable_income': round(monthly_income - monthly_expenses, 2)
        }
    
    def calculate_avg_balance(self) -> Dict[str, float]:
        """Calculate average account balance metrics"""
        closing_balances = self.df['Closing_Balance']
        
        avg_balance = float(closing_balances.mean())
        min_balance = float(closing_balances.min())
        max_balance = float(closing_balances.max())
        balance_volatility = float(closing_balances.std())
        
        return {
            'average_balance': round(avg_balance, 2),
            'minimum_balance': round(min_balance, 2),
            'maximum_balance': round(max_balance, 2),
            'balance_volatility': round(balance_volatility, 2),
            'balance_trend': 'increasing' if closing_balances.iloc[-1] > closing_balances.iloc[0] else 'decreasing'
        }
    
    def generate_comprehensive_report(self) -> Dict[str, Any]:
        """Generate a comprehensive financial analysis report"""
        report = {
            'analysis_date': datetime.now().isoformat(),
            'data_period': {
                'start_date': self.df['Date'].min().isoformat(),
                'end_date': self.df['Date'].max().isoformat(),
                'total_transactions': int(len(self.df)),
                'months_analyzed': len(self.df['Month'].unique())
            },
            'metrics': {
                'avg_monthly_credits': self.calculate_avg_monthly_credits(),
                'income_stability': self.calculate_income_stability(),
                'debt_ratios': self.calculate_debt_to_income_ratio(),
                'balance_analysis': self.calculate_avg_balance()
            }
        }
        
        report = convert_numpy_types(report)
        return report
    
    def prepare_model_input(self, report: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare data for model consumption"""
        model_payload = {
            'request_type': 'financial_analysis',
            'timestamp': report['analysis_date'],
            'customer_data': {
                'analysis_period_months': report['data_period']['months_analyzed'],
                'transaction_count': report['data_period']['total_transactions'],
                'financial_metrics': {
                    'monthly_income': report['metrics']['avg_monthly_credits'],
                    'income_stability_score': report['metrics']['income_stability']['stability_score'],
                    'income_variability': report['metrics']['income_stability']['coefficient_of_variation'],
                    'salary_dependency': report['metrics']['income_stability']['salary_income_ratio'],
                    'debt_to_income_ratio': report['metrics']['debt_ratios']['debt_to_income_ratio'],
                    'expense_to_income_ratio': report['metrics']['debt_ratios']['total_expense_to_income_ratio'],
                    'disposable_income': report['metrics']['debt_ratios']['disposable_income'],
                    'average_balance': report['metrics']['balance_analysis']['average_balance'],
                    'minimum_balance': report['metrics']['balance_analysis']['minimum_balance'],
                    'balance_volatility': report['metrics']['balance_analysis']['balance_volatility']
                }
            }
        }
        return model_payload
'''

# Save the financial analyzer module
with open('financial_analyzer.py', 'w') as f:
    f.write(financial_analyzer_code)

print("Created financial_analyzer.py")