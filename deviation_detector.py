import pandas as pd

class DeviationDetector:
    def __init__(self, data, window=7, threshold=0.2):
        self.data = data
        self.window = window
        self.threshold = threshold

    def detect_deviations(self):
        """
        Detects deviations by comparing daily revenue with a rolling average.
        Returns a list of deviations.
        """
        daily_revenue = self.data.groupby('Date')['Revenue'].sum().reset_index()
        daily_revenue['Rolling_Avg'] = daily_revenue['Revenue'].rolling(window=self.window).mean()
        
        deviations = []
        
        # We start checking from the 'window'th day
        for index, row in daily_revenue.iloc[self.window:].iterrows():
            current_revenue = row['Revenue']
            rolling_avg = row['Rolling_Avg']
            
            if rolling_avg == 0:
                continue
                
            deviation_pct = (current_revenue - rolling_avg) / rolling_avg
            
            if deviation_pct < -self.threshold:
                deviations.append({
                    'Date': row['Date'],
                    'Revenue': current_revenue,
                    'Rolling_Avg': rolling_avg,
                    'Deviation_Pct': deviation_pct,
                    'Type': 'Decline'
                })
            elif deviation_pct > self.threshold:
                deviations.append({
                    'Date': row['Date'],
                    'Revenue': current_revenue,
                    'Rolling_Avg': rolling_avg,
                    'Deviation_Pct': deviation_pct,
                    'Type': 'Increase'
                })
                
        return pd.DataFrame(deviations)
