"""
COVID-19 Prediction Model
Uses Prophet for time series forecasting of COVID-19 cases
"""

import pandas as pd
import numpy as np
from prophet import Prophet
import matplotlib.pyplot as plt
import pickle
import os
from datetime import timedelta

class CovidPredictor:
    """Predict future COVID-19 cases using Prophet"""
    
    def __init__(self, country='India'):
        self.country = country
        self.model = None
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        self.model_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
        self.viz_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'visualizations')
        
    def load_data(self):
        """Load country-specific COVID-19 data"""
        data_path = os.path.join(self.data_dir, f'covid_{self.country.lower().replace(" ", "_")}_data.csv')
        
        if not os.path.exists(data_path):
            print(f"✗ Data file not found: {data_path}")
            print("Please run data_collector.py first!")
            return None
        
        df = pd.read_csv(data_path)
        df['date'] = pd.to_datetime(df['date'])
        print(f"✓ Loaded {len(df)} records for {self.country}")
        return df
    
    def prepare_data(self, df, target='new_cases'):
        """Prepare data for Prophet model"""
        # Select date and target columns
        prophet_df = df[['date', target]].copy()
        prophet_df.columns = ['ds', 'y']
        
        # Remove rows with NaN values
        prophet_df = prophet_df.dropna()
        
        # Ensure y is non-negative (Prophet works better with non-negative values)
        prophet_df['y'] = prophet_df['y'].clip(lower=0)
        
        print(f"✓ Prepared {len(prophet_df)} records for prediction")
        print(f"  Date range: {prophet_df['ds'].min()} to {prophet_df['ds'].max()}")
        print(f"  Target: {target}")
        
        return prophet_df
    
    def train_model(self, df, target='new_cases'):
        """Train Prophet forecasting model"""
        print(f"\nTraining Prophet model for {target}...")
        
        # Prepare data
        prophet_df = self.prepare_data(df, target)
        
        if prophet_df is None or len(prophet_df) < 30:
            print("✗ Insufficient data for training")
            return None
        
        # Initialize and train Prophet model
        self.model = Prophet(
            changepoint_prior_scale=0.05,
            seasonality_prior_scale=10,
            daily_seasonality=False,
            weekly_seasonality=True,
            yearly_seasonality=True
        )
        
        self.model.fit(prophet_df)
        print("✓ Model training completed!")
        
        # Save model
        model_path = os.path.join(self.model_dir, f'prophet_model_{self.country.lower().replace(" ", "_")}_{target}.pkl')
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"✓ Model saved to {model_path}")
        
        return self.model
    
    def predict(self, days_ahead=30):
        """Make predictions for future days"""
        if self.model is None:
            print("✗ Model not trained. Please train the model first.")
            return None
        
        # Create future dataframe
        future = self.model.make_future_dataframe(periods=days_ahead)
        
        # Make predictions
        forecast = self.model.predict(future)
        print(f"✓ Generated predictions for {days_ahead} days ahead")
        
        return forecast
    
    def visualize_predictions(self, forecast, df, target='new_cases'):
        """Create visualization of predictions"""
        # Plot forecast
        fig1 = self.model.plot(forecast)
        plt.title(f'{self.country} - COVID-19 {target.replace("_", " ").title()} Forecast')
        plt.xlabel('Date')
        plt.ylabel(target.replace('_', ' ').title())
        plt.tight_layout()
        
        # Save plot
        plot_path = os.path.join(self.viz_dir, f'{self.country.lower().replace(" ", "_")}_{target}_forecast.png')
        plt.savefig(plot_path, dpi=300, bbox_inches='tight')
        print(f"✓ Forecast plot saved to {plot_path}")
        
        # Plot components
        fig2 = self.model.plot_components(forecast)
        plt.tight_layout()
        
        # Save components plot
        comp_path = os.path.join(self.viz_dir, f'{self.country.lower().replace(" ", "_")}_{target}_components.png')
        plt.savefig(comp_path, dpi=300, bbox_inches='tight')
        print(f"✓ Components plot saved to {comp_path}")
        
        plt.close('all')
    
    def evaluate_model(self, df, target='new_cases'):
        """Evaluate model performance"""
        print("\nEvaluating model performance...")
        
        prophet_df = self.prepare_data(df, target)
        
        # Split data into train and test
        train_size = int(len(prophet_df) * 0.8)
        train_df = prophet_df[:train_size]
        test_df = prophet_df[train_size:]
        
        # Train on training data
        model = Prophet(
            changepoint_prior_scale=0.05,
            seasonality_prior_scale=10,
            daily_seasonality=False,
            weekly_seasonality=True,
            yearly_seasonality=True
        )
        model.fit(train_df)
        
        # Predict on test data
        test_pred = model.predict(test_df[['ds']])
        
        # Calculate metrics
        y_true = test_df['y'].values
        y_pred = test_pred['yhat'].values
        
        mae = np.mean(np.abs(y_true - y_pred))
        rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
        mape = np.mean(np.abs((y_true - y_pred) / (y_true + 1))) * 100
        
        print(f"  Mean Absolute Error (MAE): {mae:,.2f}")
        print(f"  Root Mean Squared Error (RMSE): {rmse:,.2f}")
        print(f"  Mean Absolute Percentage Error (MAPE): {mape:.2f}%")
        
        return {'mae': mae, 'rmse': rmse, 'mape': mape}

def main():
    """Main function to train model and make predictions"""
    # Initialize predictor
    predictor = CovidPredictor(country='India')
    
    # Load data
    df = predictor.load_data()
    if df is None:
        return
    
    # Train model for new cases
    print("\n" + "="*60)
    print("Training model for NEW CASES prediction")
    print("="*60)
    model = predictor.train_model(df, target='new_cases')
    
    if model is not None:
        # Make predictions
        forecast = predictor.predict(days_ahead=30)
        
        # Visualize
        predictor.visualize_predictions(forecast, df, target='new_cases')
        
        # Evaluate
        predictor.evaluate_model(df, target='new_cases')
        
        print("\n✓ Prediction pipeline completed successfully!")
        print(f"Check the 'visualizations' folder for plots.")

if __name__ == "__main__":
    main()
