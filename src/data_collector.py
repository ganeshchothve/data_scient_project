"""
COVID-19 Data Collection Script
Downloads COVID-19 data from Our World in Data repository
"""

import pandas as pd
import requests
from datetime import datetime
import os

class CovidDataCollector:
    """Collect COVID-19 data for specified country"""
    
    def __init__(self, country='India'):
        self.country = country
        self.data_url = 'https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv'
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        
    def download_data(self):
        """Download COVID-19 data from Our World in Data"""
        print(f"Downloading COVID-19 data...")
        try:
            # Download the full dataset
            df = pd.read_csv(self.data_url)
            print(f"✓ Downloaded {len(df)} records from {len(df['location'].unique())} locations")
            
            # Save full dataset
            full_data_path = os.path.join(self.data_dir, 'covid_full_data.csv')
            df.to_csv(full_data_path, index=False)
            print(f"✓ Saved full dataset to {full_data_path}")
            
            return df
        except Exception as e:
            print(f"✗ Error downloading data: {e}")
            return None
    
    def filter_country_data(self, df=None):
        """Filter data for specific country"""
        if df is None:
            full_data_path = os.path.join(self.data_dir, 'covid_full_data.csv')
            if os.path.exists(full_data_path):
                df = pd.read_csv(full_data_path)
            else:
                df = self.download_data()
        
        if df is None:
            return None
            
        # Filter for specific country
        country_df = df[df['location'] == self.country].copy()
        
        if len(country_df) == 0:
            print(f"✗ No data found for {self.country}")
            print(f"Available countries: {sorted(df['location'].unique())[:10]}...")
            return None
        
        # Convert date to datetime
        country_df['date'] = pd.to_datetime(country_df['date'])
        
        # Save country-specific data
        country_data_path = os.path.join(self.data_dir, f'covid_{self.country.lower().replace(" ", "_")}_data.csv')
        country_df.to_csv(country_data_path, index=False)
        print(f"✓ Saved {self.country} data ({len(country_df)} records) to {country_data_path}")
        
        return country_df
    
    def get_data_summary(self, df):
        """Display summary statistics of the data"""
        if df is None or len(df) == 0:
            print("No data available")
            return
        
        print(f"\n{'='*60}")
        print(f"COVID-19 Data Summary for {self.country}")
        print(f"{'='*60}")
        print(f"Data Period: {df['date'].min()} to {df['date'].max()}")
        print(f"Total Days: {len(df)}")
        print(f"\nKey Statistics:")
        print(f"  Total Cases: {df['total_cases'].max():,.0f}" if 'total_cases' in df.columns else "  Total Cases: N/A")
        print(f"  Total Deaths: {df['total_deaths'].max():,.0f}" if 'total_deaths' in df.columns else "  Total Deaths: N/A")
        print(f"  Total Vaccinations: {df['total_vaccinations'].max():,.0f}" if 'total_vaccinations' in df.columns else "  Total Vaccinations: N/A")
        print(f"  Population: {df['population'].iloc[0]:,.0f}" if 'population' in df.columns else "  Population: N/A")
        print(f"{'='*60}\n")
        
        # Show available columns
        print(f"Available columns ({len(df.columns)}):")
        for i, col in enumerate(df.columns, 1):
            print(f"  {i}. {col}")
        print()

def main():
    """Main function to collect COVID-19 data"""
    # You can change the country here
    collector = CovidDataCollector(country='India')
    
    # Download and filter data
    full_df = collector.download_data()
    country_df = collector.filter_country_data(full_df)
    
    # Display summary
    if country_df is not None:
        collector.get_data_summary(country_df)
        print("✓ Data collection completed successfully!")
    else:
        print("✗ Data collection failed!")

if __name__ == "__main__":
    main()
