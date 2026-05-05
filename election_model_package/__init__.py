"""
Nigeria Presidential Election 2027 Prediction Model
Version: 1.0.0
Package: election_predictor

A machine learning model for predicting Nigeria's 2027 presidential election outcomes
at the state level based on vote share scenarios.
"""

__version__ = "1.0.0"
__author__ = "Daniel Taiwo"
__package_name__ = "election_predictor"

from .model import ElectionPredictor, predict_state_winner, explain_prediction

__all__ = [
    'ElectionPredictor',
    'predict_state_winner',
    'explain_prediction'
]
