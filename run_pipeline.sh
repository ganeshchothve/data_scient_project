#!/bin/bash

# COVID-19 Data Science Project - Complete Pipeline
# This script runs the entire analysis pipeline

echo "======================================================================"
echo "COVID-19 Data Analysis & Prediction - Complete Pipeline"
echo "======================================================================"
echo ""

# Step 1: Data Collection
echo "Step 1/4: Collecting COVID-19 data..."
python src/data_collector.py
if [ $? -ne 0 ]; then
    echo "✗ Data collection failed!"
    exit 1
fi
echo ""

# Step 2: Run Predictions
echo "Step 2/4: Training prediction model..."
python src/predictor.py
if [ $? -ne 0 ]; then
    echo "✗ Prediction failed!"
    exit 1
fi
echo ""

# Step 3: Create Dashboard
echo "Step 3/4: Creating interactive dashboard..."
python src/dashboard.py
if [ $? -ne 0 ]; then
    echo "✗ Dashboard creation failed!"
    exit 1
fi
echo ""

# Step 4: Summary
echo "Step 4/4: Pipeline completed!"
echo "======================================================================"
echo "✓ All tasks completed successfully!"
echo ""
echo "Generated files:"
echo "  - Data: data/covid_india_data.csv"
echo "  - Models: models/prophet_model_*.pkl"
echo "  - Plots: visualizations/*.png"
echo "  - Dashboard: visualizations/*_dashboard.html"
echo ""
echo "Next steps:"
echo "  1. Open notebooks/covid_eda.ipynb for detailed analysis"
echo "  2. View visualizations in the visualizations/ folder"
echo "  3. Open the HTML dashboard in your browser"
echo "======================================================================"
