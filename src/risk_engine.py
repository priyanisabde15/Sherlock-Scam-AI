"""
Risk engine that combines NLP model predictions with behavior rules.
"""

import joblib
from pathlib import Path
from behavior_rules import BehaviorRiskScorer

class RiskEngine:
    """Combine NLP and behavior scores into final risk assessment"""
    
    def __init__(self, model_path='models/scam_model.pkl', vectorizer_path='models/vectorizer.pkl'):
        self.model = None
        self.vectorizer = None
        self.behavior_scorer = BehaviorRiskScorer()
        
        # Load model if exists
        if Path(model_path).exists() and Path(vectorizer_path).exists():
            self.model = joblib.load(model_path)
            self.vectorizer = joblib.load(vectorizer_path)
    
    def predict(self, text, profile_data):
        """
        Generate risk prediction
        
        Args:
            text: bio or message text
            profile_data: dict with behavioral features
        
        Returns:
            dict with risk_score, risk_level, nlp_score, behavior_score, etc.
        """
        
        # Get NLP score
        if self.model and self.vectorizer:
            text_vectorized = self.vectorizer.transform([text])
            nlp_probability = self.model.predict_proba(text_vectorized)[0][1]
            nlp_score = nlp_probability * 100
        else:
            nlp_score = 0
            nlp_probability = 0
        
        # Get behavior score
        behavior_score, triggered_rules = self.behavior_scorer.calculate_score(profile_data, text)
        
        # Combine scores (60% NLP, 40% behavior)
        final_risk = (0.6 * nlp_score) + (0.4 * behavior_score)
        
        # Get risk level
        risk_level, risk_emoji = self.behavior_scorer.get_risk_level(final_risk)
        
        # Determine action
        if final_risk >= 70:
            action = "🚨 Send for Review"
            action_color = "red"
        elif final_risk >= 40:
            action = "⚠️ Warn User"
            action_color = "orange"
        else:
            action = "✅ No Action Needed"
            action_color = "green"
        
        return {
            'risk_score': final_risk,
            'risk_level': risk_level,
            'risk_emoji': risk_emoji,
            'nlp_score': nlp_score,
            'behavior_score': behavior_score,
            'triggered_rules': triggered_rules,
            'action': action,
            'action_color': action_color
        }

if __name__ == "__main__":
    # Test risk engine
    engine = RiskEngine()
    
    # Test scam
    scam_text = "🚨 URGENT! Free money! Click here NOW! DM me for crypto!"
    scam_profile = {
        'account_age_days': 5,
        'follower_count': 8,
        'num_links': 4,
        'messages_per_day': 25,
        'post_count': 3
    }
    
    result = engine.predict(scam_text, scam_profile)
    print("SCAM TEST:")
    print(f"Risk Score: {result['risk_score']:.1f}%")
    print(f"Level: {result['risk_emoji']} {result['risk_level']}")
    print(f"Action: {result['action']}")
