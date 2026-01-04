import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data(days=90):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    categories = ['Electronics', 'Fashion', 'Home & Kitchen', 'Beauty', 'Sports']
    
    for date in dates:
        # Simulate some seasonality/trend
        trend_factor = 1 + (date.dayofyear % 365) / 1000
        
        for category in categories:
            # Base metrics
            base_revenue = np.random.randint(5000, 15000) * trend_factor
            if category == 'Electronics':
                base_revenue *= 1.5
            
            # Introduce some deviations
            if np.random.random() < 0.1:
                base_revenue *= 0.7 # Sudden drop
            
            sales = int(base_revenue / np.random.randint(50, 150))
            discount = np.random.uniform(0, 0.3)
            ratings = np.random.uniform(3.5, 5.0)
            market_trend_score = np.random.randint(50, 100)
            supply_chain_score = np.random.randint(60, 100)
            
            # Correlate metrics with revenue for causal analysis
            if base_revenue < 5000:
                market_trend_score -= 20
                supply_chain_score -= 10
                ratings -= 0.5
            
            data.append({
                'Date': date.strftime('%Y-%m-%d'),
                'Category': category,
                'Revenue': round(base_revenue, 2),
                'Sales': sales,
                'Discount': round(discount, 2),
                'Ratings': round(ratings, 1),
                'Market_Trend_Score': market_trend_score,
                'Supply_Chain_Score': supply_chain_score
            })
            
    df = pd.DataFrame(data)
    df.to_csv('kpi_data.csv', index=False)
    print(f"Generated {len(df)} rows of data in kpi_data.csv")

if __name__ == "__main__":
    generate_data()
