import pandas as pd

class CausalAnalyzer:
    def __init__(self, data):
        self.data = data

    def analyze_cause(self, deviation_date, deviation_type):
        """
        Analyzes the potential causes for a deviation on a specific date.
        Compares the deviation date metrics with the previous 7 days average.
        """
        target_date = pd.to_datetime(deviation_date)
        start_date = target_date - pd.Timedelta(days=7)
        
        # Get data for the target date and the baseline period
        target_data = self.data[self.data['Date'] == target_date]
        baseline_data = self.data[(self.data['Date'] >= start_date) & (self.data['Date'] < target_date)]
        
        if target_data.empty or baseline_data.empty:
            return "Insufficient data for analysis."
            
        # Aggregate metrics
        metrics = ['Sales', 'Discount', 'Ratings', 'Market_Trend_Score', 'Supply_Chain_Score']
        
        target_metrics = target_data[metrics].mean()
        baseline_metrics = baseline_data[metrics].mean()
        
        causes = []
        
        for metric in metrics:
            target_val = target_metrics[metric]
            baseline_val = baseline_metrics[metric]
            
            if baseline_val == 0:
                continue
                
            pct_change = (target_val - baseline_val) / baseline_val
            
            # Logic for identifying drivers based on deviation type
            if deviation_type == 'Decline':
                if metric == 'Sales' and pct_change < -0.1:
                    causes.append(f"{abs(pct_change):.1%} drop in Sales")
                elif metric == 'Discount' and pct_change < -0.1:
                    causes.append(f"Discount reduced by {abs(pct_change):.1%}")
                elif metric == 'Ratings' and pct_change < -0.05:
                    causes.append(f"Ratings declined by {abs(target_val - baseline_val):.1f} points")
                elif metric == 'Market_Trend_Score' and pct_change < -0.1:
                    causes.append(f"Market Trend Score fell from {baseline_val:.0f} to {target_val:.0f}")
                elif metric == 'Supply_Chain_Score' and pct_change < -0.1:
                    causes.append(f"Supply Chain Score fell from {baseline_val:.0f} to {target_val:.0f}")
            
            elif deviation_type == 'Increase':
                 if metric == 'Sales' and pct_change > 0.1:
                    causes.append(f"{abs(pct_change):.1%} increase in Sales")
                 elif metric == 'Discount' and pct_change > 0.1:
                    causes.append(f"Discount increased by {abs(pct_change):.1%}")
                 elif metric == 'Ratings' and pct_change > 0.05:
                    causes.append(f"Ratings improved by {abs(target_val - baseline_val):.1f} points")
                 elif metric == 'Market_Trend_Score' and pct_change > 0.1:
                    causes.append(f"Market Trend Score rose from {baseline_val:.0f} to {target_val:.0f}")

        if not causes:
            return "No specific drivers identified based on available metrics."
            
        return causes
