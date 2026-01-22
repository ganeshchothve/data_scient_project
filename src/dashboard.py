"""
COVID-19 Interactive Dashboard
Creates an interactive dashboard to visualize COVID-19 data and predictions
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

class CovidDashboard:
    """Create interactive COVID-19 dashboard"""
    
    def __init__(self, country='India'):
        self.country = country
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        self.viz_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'visualizations')
        
    def load_data(self):
        """Load country-specific COVID-19 data"""
        data_path = os.path.join(self.data_dir, f'covid_{self.country.lower().replace(" ", "_")}_data.csv')
        
        if not os.path.exists(data_path):
            print(f"✗ Data file not found: {data_path}")
            return None
        
        df = pd.read_csv(data_path)
        df['date'] = pd.to_datetime(df['date'])
        print(f"✓ Loaded {len(df)} records for {self.country}")
        return df
    
    def create_overview_dashboard(self, df):
        """Create comprehensive overview dashboard"""
        # Calculate moving averages
        df['cases_7day'] = df['new_cases'].rolling(window=7, min_periods=1).mean()
        df['deaths_7day'] = df['new_deaths'].rolling(window=7, min_periods=1).mean() if 'new_deaths' in df.columns else 0
        
        # Create subplots
        fig = make_subplots(
            rows=4, cols=2,
            subplot_titles=(
                'Daily New Cases (7-Day Average)',
                'Daily Deaths (7-Day Average)',
                'Cumulative Total Cases',
                'Cumulative Total Deaths',
                'Daily Vaccinations',
                'Vaccination Coverage (%)',
                'Active Cases Trend',
                'Case Fatality Rate (%)'
            ),
            vertical_spacing=0.08,
            horizontal_spacing=0.10,
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # 1. Daily Cases (7-day avg)
        fig.add_trace(
            go.Scatter(x=df['date'], y=df['cases_7day'],
                      name='Cases (7-day avg)', line=dict(color='#3366CC', width=2),
                      fill='tozeroy', fillcolor='rgba(51, 102, 204, 0.2)'),
            row=1, col=1
        )
        
        # 2. Daily Deaths (7-day avg)
        if 'deaths_7day' in df.columns:
            fig.add_trace(
                go.Scatter(x=df['date'], y=df['deaths_7day'],
                          name='Deaths (7-day avg)', line=dict(color='#DC3912', width=2),
                          fill='tozeroy', fillcolor='rgba(220, 57, 18, 0.2)'),
                row=1, col=2
            )
        
        # 3. Cumulative Cases
        if 'total_cases' in df.columns:
            fig.add_trace(
                go.Scatter(x=df['date'], y=df['total_cases'],
                          name='Total Cases', line=dict(color='#0099C6', width=2)),
                row=2, col=1
            )
        
        # 4. Cumulative Deaths
        if 'total_deaths' in df.columns:
            fig.add_trace(
                go.Scatter(x=df['date'], y=df['total_deaths'],
                          name='Total Deaths', line=dict(color='#DD4477', width=2)),
                row=2, col=2
            )
        
        # 5. Daily Vaccinations
        if 'new_vaccinations' in df.columns:
            vax_7day = df['new_vaccinations'].rolling(window=7, min_periods=1).mean()
            fig.add_trace(
                go.Scatter(x=df['date'], y=vax_7day,
                          name='Vaccinations (7-day avg)', line=dict(color='#109618', width=2),
                          fill='tozeroy', fillcolor='rgba(16, 150, 24, 0.2)'),
                row=3, col=1
            )
        
        # 6. Vaccination Coverage
        if 'people_fully_vaccinated' in df.columns and 'population' in df.columns:
            vax_coverage = (df['people_fully_vaccinated'] / df['population']) * 100
            fig.add_trace(
                go.Scatter(x=df['date'], y=vax_coverage,
                          name='Vaccination Coverage', line=dict(color='#0D8050', width=2),
                          fill='tozeroy', fillcolor='rgba(13, 128, 80, 0.2)'),
                row=3, col=2
            )
        
        # 7. Active Cases (if available)
        if all(col in df.columns for col in ['total_cases', 'total_deaths']):
            # Estimate active cases (this is approximate)
            active_cases = df['total_cases'] - df['total_deaths']
            if 'total_recoveries' in df.columns:
                active_cases = active_cases - df['total_recoveries']
            
            fig.add_trace(
                go.Scatter(x=df['date'], y=active_cases,
                          name='Active Cases', line=dict(color='#FF9900', width=2)),
                row=4, col=1
            )
        
        # 8. Case Fatality Rate
        if 'total_cases' in df.columns and 'total_deaths' in df.columns:
            cfr = (df['total_deaths'] / df['total_cases']) * 100
            cfr = cfr.fillna(0)
            fig.add_trace(
                go.Scatter(x=df['date'], y=cfr,
                          name='Case Fatality Rate', line=dict(color='#990099', width=2)),
                row=4, col=2
            )
        
        # Update layout
        fig.update_layout(
            title_text=f"<b>{self.country} - COVID-19 Comprehensive Dashboard</b>",
            title_font_size=20,
            height=1600,
            showlegend=False,
            hovermode='x unified',
            template='plotly_white'
        )
        
        # Update axes
        for i in range(1, 5):
            for j in range(1, 3):
                fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='LightGray', row=i, col=j)
                fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='LightGray', row=i, col=j)
        
        return fig
    
    def save_dashboard(self, fig):
        """Save dashboard as HTML"""
        output_path = os.path.join(self.viz_dir, f'{self.country.lower().replace(" ", "_")}_dashboard.html')
        fig.write_html(output_path)
        print(f"✓ Dashboard saved to {output_path}")
        return output_path
    
    def display_summary_stats(self, df):
        """Display summary statistics"""
        print("\n" + "="*70)
        print(f"COVID-19 SUMMARY STATISTICS - {self.country.upper()}")
        print("="*70)
        
        if 'total_cases' in df.columns:
            print(f"\n📊 CASES:")
            print(f"   Total Cases: {df['total_cases'].max():,.0f}")
            print(f"   Peak Daily Cases: {df['new_cases'].max():,.0f}")
            print(f"   Recent 7-day Average: {df['new_cases'].tail(7).mean():,.0f}")
        
        if 'total_deaths' in df.columns:
            print(f"\n💀 DEATHS:")
            print(f"   Total Deaths: {df['total_deaths'].max():,.0f}")
            if 'total_cases' in df.columns:
                cfr = (df['total_deaths'].max() / df['total_cases'].max()) * 100
                print(f"   Case Fatality Rate: {cfr:.2f}%")
        
        if 'total_vaccinations' in df.columns:
            print(f"\n💉 VACCINATIONS:")
            print(f"   Total Doses: {df['total_vaccinations'].max():,.0f}")
            if 'people_fully_vaccinated' in df.columns:
                print(f"   Fully Vaccinated: {df['people_fully_vaccinated'].max():,.0f}")
                if 'population' in df.columns:
                    coverage = (df['people_fully_vaccinated'].max() / df['population'].iloc[0]) * 100
                    print(f"   Coverage: {coverage:.2f}%")
        
        print("="*70 + "\n")

def main():
    """Main function to create dashboard"""
    # Initialize dashboard
    dashboard = CovidDashboard(country='India')
    
    # Load data
    df = dashboard.load_data()
    if df is None:
        print("Please run data_collector.py first!")
        return
    
    # Display summary
    dashboard.display_summary_stats(df)
    
    # Create dashboard
    print("Creating interactive dashboard...")
    fig = dashboard.create_overview_dashboard(df)
    
    # Save dashboard
    output_path = dashboard.save_dashboard(fig)
    
    print(f"\n✓ Dashboard creation completed!")
    print(f"Open {output_path} in your browser to view the dashboard.")

if __name__ == "__main__":
    main()
