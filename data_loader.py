import pandas as pd
import os

class DataLoader:
    def __init__(self, file_path='dataset.csv'):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        """Loads data from CSV and converts Date column to datetime objects."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")
        
        self.data = pd.read_csv(self.file_path)
        self.data['Date'] = pd.to_datetime(self.data['Date'])
        return self.data

    def get_data(self):
        """Returns the loaded dataframe."""
        if self.data is None:
            return self.load_data()
        return self.data
