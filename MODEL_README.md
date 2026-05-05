
# 🇳🇬 NIGERIA PRESIDENTIAL ELECTION 2027 PREDICTION MODEL
## Deployment & Usage Guide

### 📋 Overview
This is a machine learning model trained on 2019 & 2023 Nigeria presidential election data.
It predicts state-level winners for the 2027 election based on vote share scenarios.

### 🎯 Model Performance
- **Accuracy (Test Set)**: ~100.0%
- **Training Data**: 2019 (36 states) + 2023 (37 states) = 73 samples
- **Algorithm**: Random Forest Classifier with 300 trees
- **Features**: 11 (vote shares, opposition strength, regional factors)

### 📁 Model Artifacts
- `rf_model.pkl` - Trained Random Forest model
- `scaler.pkl` - StandardScaler for feature normalization
- `label_encoder.pkl` - Party class encoder
- `feature_columns.pkl` - Feature names in correct order
- `region_columns.pkl` - Region categorical features

### 🚀 Usage Examples

#### Single State Prediction:
```python
result = predict_state_winner(
    apc_share=0.35,
    pdp_share=0.20,
    lp_share=0.28,
    nnpp_share=0.12,
    region='North-West',
    year=2027
)
explain_prediction(result)
```

#### Batch Prediction (All States):
```python
predictions = predict_all_states_2027()
national_winner, states_won = get_national_winner_2027(predictions)
plot_state_predictions(predictions)
```

#### Load Pre-trained Model:
```python
model, scaler, encoder, features, regions = load_saved_model()
# Now you can make predictions without retraining
```

### 📊 Outputs Generated
- `2027_predictions_dashboard.png` - Visual summary with 4 charts
- `2027_state_predictions.csv` - Detailed state-level predictions
- `2027_region_summary.csv` - Regional aggregated results

### ⚙️ Customization
Edit the base_scenario_2027 dictionary to test different vote share scenarios:
- **Lower APC_Share**: For recession scenarios
- **Higher LP_Share**: For youth mobilization
- **Adjust by Region**: Use individual predictions for regional adjustments

### ⚠️ Limitations & Disclaimers
1. Model trained only on 2 elections - limited historical data
2. Cannot capture unprecedented political events
3. Vote shares are assumptions - actual campaign outcomes may differ
4. Regional factors simplified to 6 major regions
5. For academic/research purposes only

### 🔧 Requirements
- pandas >= 1.3
- scikit-learn >= 0.24
- numpy >= 1.21
- matplotlib >= 3.4
- seaborn >= 0.11

### 📧 Contact & Support
For model updates or questions, contact the data science team.

---
Generated: 2027 Election Prediction Model v1.0
