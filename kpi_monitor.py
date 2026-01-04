import pandas as pd

class KPIMonitor:
    def __init__(self, data):
        self.data = data

    def get_daily_revenue(self):
        """Aggregates revenue by date."""
        return self.data.groupby('Date')['Revenue'].sum().reset_index()

    def get_revenue_by_category(self, days=30):
        """Gets revenue by category for the last N days."""
        end_date = self.data['Date'].max()
        start_date = end_date - pd.Timedelta(days=days)
        filtered_data = self.data[self.data['Date'] >= start_date]
        return filtered_data.groupby('Category')['Revenue'].sum().reset_index()

    def get_latest_metrics(self):
        """Returns the latest available metrics."""
        latest_date = self.data['Date'].max()
        return self.data[self.data['Date'] == latest_date]
