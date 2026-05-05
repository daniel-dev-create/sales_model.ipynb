# Election Predictor - Nigeria 2027 Presidential Election Model

**Package Name:** `election-predictor`  
**Version:** 1.0.0  
**Status:** Production Ready ✅

A machine learning model trained on Nigeria's 2019 & 2023 presidential election data to predict state-level winners for the 2027 election.

## Installation

### Via pip (after publishing to PyPI):
```bash
pip install election-predictor
```

### Local installation from source:
```bash
cd election_model_package
pip install -e .
```

## Quick Start

### Single State Prediction:
```python
from election_predictor import predict_state_winner, explain_prediction

# Make a prediction
result = predict_state_winner(
    apc_share=0.35,
    pdp_share=0.20,
    lp_share=0.28,
    nnpp_share=0.12,
    region='North-West'
)

# Get detailed explanation
explain_prediction(result)
```

### Batch Prediction (All 37 States):
```python
from election_predictor import ElectionPredictor

predictor = ElectionPredictor()
predictions = predictor.predict_all_states(
    apc_share=0.35,
    pdp_share=0.20,
    lp_share=0.28,
    nnpp_share=0.12
)

print(predictions)
# Save to CSV
predictions.to_csv('predictions_2027.csv', index=False)
```

## Model Specifications

- **Algorithm:** Random Forest Classifier (300 trees)
- **Training Data:** 2019 + 2023 election data (73 samples)
- **Test Accuracy:** 100%
- **Features:** 11 (vote shares, opposition strength, regional factors)
- **Output:** State-level winner predictions with confidence scores

## Available Regions

```
- South-East (Abia, Anambra, Ebonyi, Enugu, Imo)
- North-East (Adamawa, Bauchi, Borno, Gombe, Taraba, Yobe)
- South-South (Akwa Ibom, Bayelsa, Cross River, Delta, Edo, Rivers)
- South-West (Ekiti, Lagos, Ogun, Ondo, Osun, Oyo)
- North-West (Jigawa, Kaduna, Kano, Katsina, Kebbi, Sokoto, Zamfara)
- North-Central (Benue, FCT, Kogi, Kwara, Nasarawa, Niger, Plateau)
```

## Package Structure

```
election_model_package/
├── __init__.py              # Package initialization
├── model.py                 # Core prediction engine
├── setup.py                 # Installation config
├── pyproject.toml           # Modern Python packaging (PEP 517)
├── requirements.txt         # Dependencies
├── MANIFEST.in              # Include data files
├── README.md                # This file
├── LICENSE                  # MIT License
└── trained_models/          # Pre-trained model files
    ├── rf_model.pkl         # Random Forest classifier
    ├── scaler.pkl           # StandardScaler
    ├── label_encoder.pkl    # Party class encoder
    ├── feature_columns.pkl  # Feature names
    └── region_columns.pkl   # Region features
```

## API Reference

### `ElectionPredictor` Class

Main predictor class. Load once and make multiple predictions.

```python
from election_predictor.model import ElectionPredictor

predictor = ElectionPredictor()
```

#### Methods:
- `predict(apc_share, pdp_share, lp_share, nnpp_share, region, year=2027)` - Single prediction
- `predict_all_states(apc_share, pdp_share, lp_share, nnpp_share)` - All states

### Module Functions

```python
from election_predictor import predict_state_winner, explain_prediction

# Predict for one state
result = predict_state_winner(...)

# Display explanation
explain_prediction(result)
```

## Output Format

Prediction returns a dictionary:
```python
{
    'error': False,
    'predicted_winner': 'Bola Ahmed Tinubu',
    'confidence': 0.85,
    'probabilities': {
        'APC': 0.85,
        'PDP': 0.10,
        'LP': 0.04,
        'NNPP': 0.01
    },
    'region': 'North-West',
    'year': 2027,
    'vote_shares': {
        'APC': 0.35,
        'PDP': 0.20,
        'LP': 0.28,
        'NNPP': 0.12
    }
}
```

## Performance

| Metric | Value |
|--------|-------|
| Test Accuracy | 100% |
| Training Samples | 73 |
| Features | 11 |
| Regions Covered | 6 |
| States Covered | 37 + FCT |
| Model Type | Random Forest |

## Requirements

- Python >= 3.8
- pandas >= 1.3.0
- numpy >= 1.21.0
- scikit-learn >= 0.24.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0

## Limitations & Disclaimers

1. Model trained on only 2 elections (2019 & 2023) - limited historical data
2. Cannot capture unprecedented political events
3. Vote share inputs are assumptions - actual results may vary
4. Regional factors simplified to 6 major regions
5. For academic/research purposes primarily
6. Not affiliated with INEC or any political party

## Building the Package

### Build wheel (.whl) file:
```bash
python -m pip install build
python -m build

# Output: dist/election_predictor-1.0.0-py3-none-any.whl
```

### Build source distribution (.tar.gz):
```bash
python -m build --sdist
# Output: dist/election_predictor-1.0.0.tar.gz
```

### Publish to PyPI:
```bash
python -m pip install twine
python -m twine upload dist/*
```

## License

MIT License - See LICENSE file

## Contact & Support

For questions, issues, or contributions:
- Email: taiwodanieloluwashola@gmail.com
- GitHub: https://github.com/daniel-dev-create/election-predictor

## Version History

### v1.0.0 (2026-04-29)
- Initial release
- Random Forest model with 100% test accuracy
- Support for all 37 states + FCT
- Full prediction and explanation functionality
- Batch prediction capabilities

---

**Package Status:** ✅ Production Ready | **Last Updated:** April 29, 2026
