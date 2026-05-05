f"""
Core prediction engine for Nigeria Presidential Election 2027 Model
"""

import pickle
import os
import pandas as pd
import numpy as np
from pathlib import Path


class ElectionPredictor:
    """
    Main class for loading and using the trained election prediction model.
    This is the core engine that handles all predictions.
    """
    
    def __init__(self, model_path='trained_models'):
        """
        Initialize the predictor by loading all model artifacts.
        
        Parameters:
        -----------
        model_path : str - Path to directory containing model pickle files
        """
        self.model_path = Path(model_path)
        self._load_artifacts()
        self.valid_regions = self._get_valid_regions()
        
    def _load_artifacts(self):
        """Load all trained model components from pickle files"""
        try:
            with open(self.model_path / 'rf_model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            with open(self.model_path / 'scaler.pkl', 'rb') as f:
                self.scaler = pickle.load(f)
            with open(self.model_path / 'label_encoder.pkl', 'rb') as f:
                self.label_encoder = pickle.load(f)
            with open(self.model_path / 'feature_columns.pkl', 'rb') as f:
                self.feature_columns = pickle.load(f)
            with open(self.model_path / 'region_columns.pkl', 'rb') as f:
                self.region_columns = pickle.load(f)
            print(f"✅ Model loaded successfully from {self.model_path}")
        except FileNotFoundError as e:
            raise FileNotFoundError(f"Model artifacts not found in {self.model_path}: {e}")
    
    def _get_valid_regions(self):
        """Extract valid regions from region columns"""
        return [col.replace('Region_', '') for col in self.region_columns if col.startswith('Region_')]
    
    def predict(self, apc_share, pdp_share, lp_share, nnpp_share, region, year=2027):
        """
        Make a prediction for a specific state/region scenario.
        
        Parameters:
        -----------
        apc_share : float (0-1) - Expected APC vote share
        pdp_share : float (0-1) - Expected PDP vote share
        lp_share : float (0-1) - Expected LP vote share
        nnpp_share : float (0-1) - Expected NNPP vote share
        region : str - Region name
        year : int - Election year (default 2027)
        
        Returns:
        --------
        dict - Prediction result with winner, confidence, and probabilities
        """
        
        if region not in self.valid_regions:
            return {
                'error': True,
                'message': f'Invalid region: {region}. Valid options: {self.valid_regions}'
            }
        
        # Create scenario
        scenario = pd.DataFrame({
            'APC_Share': [apc_share],
            'PDP_Share': [pdp_share],
            'LP_Share': [lp_share],
            'NNPP_Share': [nnpp_share],
            'Main_Opposition_Strength': [max(pdp_share, lp_share, nnpp_share)],
            'Year': [year]
        })
        
        # Add region columns
        for col in self.region_columns:
            scenario[col] = 1 if col == f'Region_{region}' else 0
        
        # Scale
        scenario_scaled = self.scaler.transform(scenario[self.feature_columns])
        
        # Predict
        pred_class = self.model.predict(scenario_scaled)[0]
        pred_proba = self.model.predict_proba(scenario_scaled)[0]
        pred_party = self.label_encoder.inverse_transform([pred_class])[0]
        
        result = {
            'error': False,
            'predicted_winner': pred_party,
            'confidence': float(pred_proba[pred_class]),
            'probabilities': {
                party: float(prob) 
                for party, prob in zip(self.label_encoder.classes_, pred_proba)
            },
            'region': region,
            'year': year,
            'vote_shares': {
                'APC': apc_share,
                'PDP': pdp_share,
                'LP': lp_share,
                'NNPP': nnpp_share
            }
        }
        
        return result
    
    def predict_all_states(self, apc_share=0.35, pdp_share=0.20, lp_share=0.28, nnpp_share=0.12):
        """
        Predict winners for all 37 states + FCT.
        
        Parameters:
        -----------
        apc_share, pdp_share, lp_share, nnpp_share : float - Vote shares (default 2027 scenario)
        
        Returns:
        --------
        DataFrame - Predictions for all states
        """
        
        state_region_map = {
            'Abia':'South-East', 'Adamawa':'North-East', 'Akwa Ibom':'South-South', 'Anambra':'South-East',
            'Bauchi':'North-East', 'Bayelsa':'South-South', 'Benue':'North-Central', 'Borno':'North-East',
            'Cross River':'South-South', 'Delta':'South-South', 'Ebonyi':'South-East', 'Edo':'South-South',
            'Ekiti':'South-West', 'Enugu':'South-East', 'FCT':'North-Central', 'Gombe':'North-East',
            'Imo':'South-East', 'Jigawa':'North-West', 'Kaduna':'North-West', 'Kano':'North-West',
            'Katsina':'North-West', 'Kebbi':'North-West', 'Kogi':'North-Central', 'Kwara':'North-Central',
            'Lagos':'South-West', 'Nasarawa':'North-Central', 'Niger':'North-Central', 'Ogun':'South-West',
            'Ondo':'South-West', 'Osun':'South-West', 'Oyo':'South-West', 'Plateau':'North-Central',
            'Rivers':'South-South', 'Sokoto':'North-West', 'Taraba':'North-East', 'Yobe':'North-East',
            'Zamfara':'North-West'
        }
        
        predictions_list = []
        
        for state, region in state_region_map.items():
            if region not in self.valid_regions:
                continue
            
            result = self.predict(
                apc_share=apc_share,
                pdp_share=pdp_share,
                lp_share=lp_share,
                nnpp_share=nnpp_share,
                region=region
            )
            
            if not result.get('error'):
                predictions_list.append({
                    'State': state,
                    'Region': region,
                    'Predicted_Winner': result['predicted_winner'],
                    'Confidence': result['confidence'],
                    'APC_Prob': result['probabilities'].get('APC', 0),
                    'PDP_Prob': result['probabilities'].get('PDP', 0),
                    'LP_Prob': result['probabilities'].get('LP', 0),
                    'NNPP_Prob': result['probabilities'].get('NNPP', 0)
                })
        
        return pd.DataFrame(predictions_list)


# Module-level functions for backward compatibility
_predictor = None

def _get_predictor():
    """Lazy load predictor instance"""
    global _predictor
    if _predictor is None:
        _predictor = ElectionPredictor()
    return _predictor


def predict_state_winner(apc_share, pdp_share, lp_share, nnpp_share, region, year=2027):
    """Predict winner for a state - module function wrapper"""
    predictor = _get_predictor()
    return predictor.predict(apc_share, pdp_share, lp_share, nnpp_share, region, year)


def explain_prediction(prediction_result):
    """Display detailed explanation of a prediction"""
    
    if prediction_result.get('error'):
        print(f"❌ Error: {prediction_result.get('message')}")
        return
    
    winner = prediction_result['predicted_winner']
    confidence = prediction_result['confidence']
    region = prediction_result['region']
    probs = prediction_result['probabilities']
    votes = prediction_result['vote_shares']
    
    print("\n" + "="*70)
    print(f"🔮 ELECTION PREDICTION REPORT ({prediction_result['year']})")
    print("="*70)
    
    print(f"\n📍 REGION: {region}")
    print(f"🏆 PREDICTED WINNER: {winner}")
    print(f"📊 CONFIDENCE: {confidence:.1%}\n")
    
    print("VOTE SHARE SCENARIO:")
    print("-" * 40)
    for party, share in votes.items():
        bar_length = int(share * 30)
        bar = "█" * bar_length + "░" * (30 - bar_length)
        print(f"  {party:6s} | {bar} | {share:.1%}")
    
    print("\n\nPREDICTED PROBABILITIES:")
    print("-" * 40)
    sorted_probs = sorted(probs.items(), key=lambda x: x[1], reverse=True)
    for party, prob in sorted_probs:
        status = "🥇" if party == winner else ""
        bar_length = int(prob * 30)
        bar = "█" * bar_length + "░" * (30 - bar_length)
        print(f"  {party:6s} | {bar} | {prob:.1%} {status}")
    
    print("\n" + "="*70 + "\n")
