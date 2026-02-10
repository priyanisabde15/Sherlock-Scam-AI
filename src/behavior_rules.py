"""
Rule-based behavior scoring system.
These rules are based on common scam patterns I researched.
Not perfect but works pretty well for a first version!
"""

import numpy as np
from feature_engineering import get_suspicious_words

class BehaviorRiskScorer:
    """Calculate risk score based on behavioral rules"""
    
    def __init__(self):
        self.rules = []
        self.max_score = 100  # cap it at 100 so scores don't go crazy
    
    def calculate_score(self, profile_data, text):
        """
        Calculate behavior risk score (0-100)
        
        These thresholds are based on trial and error - feel free to adjust!
        
        Args:
            profile_data: dict with account_age_days, follower_count, etc.
            text: bio or message text
        
        Returns:
            score: float (0-100)
            triggered_rules: list of rule descriptions
        """
        
        score = 0
        triggered_rules = []
        
        # Rule 1: New account - scammers often create fresh accounts
        if profile_data.get('account_age_days', 999) < 30:
            points = 20
            score += points
            triggered_rules.append(f"⚠️ New account (< 30 days) +{points}")
        
        # Rule 2: Very new account
        if profile_data.get('account_age_days', 999) < 7:
            points = 10
            score += points
            triggered_rules.append(f"🚨 Very new account (< 7 days) +{points}")
        
        # Rule 3: Low followers
        if profile_data.get('follower_count', 999) < 50:
            points = 10
            score += points
            triggered_rules.append(f"⚠️ Low follower count (< 50) +{points}")
        
        # Rule 4: Very low followers
        if profile_data.get('follower_count', 999) < 10:
            points = 10
            score += points
            triggered_rules.append(f"🚨 Very low followers (< 10) +{points}")
        
        # Rule 5: Many links
        if profile_data.get('num_links', 0) > 2:
            points = 15
            score += points
            triggered_rules.append(f"⚠️ Multiple links (> 2) +{points}")
        
        # Rule 6: Excessive links
        if profile_data.get('num_links', 0) > 5:
            points = 10
            score += points
            triggered_rules.append(f"🚨 Excessive links (> 5) +{points}")
        
        # Rule 7: High message rate
        if profile_data.get('messages_per_day', 0) > 10:
            points = 10
            score += points
            triggered_rules.append(f"⚠️ High message rate (> 10/day) +{points}")
        
        # Rule 8: Very high message rate
        if profile_data.get('messages_per_day', 0) > 20:
            points = 10
            score += points
            triggered_rules.append(f"🚨 Very high message rate (> 20/day) +{points}")
        
        # Rule 9: Few posts
        if profile_data.get('post_count', 999) < 10:
            points = 5
            score += points
            triggered_rules.append(f"⚠️ Few posts (< 10) +{points}")
        
        # Rule 10: Suspicious keywords
        suspicious_words = get_suspicious_words(text)
        if len(suspicious_words) > 0:
            points = min(15 * len(suspicious_words), 30)  # Cap at 30
            score += points
            triggered_rules.append(f"🚨 Suspicious keywords ({len(suspicious_words)} found) +{points}")
        
        # Rule 11: Excessive caps
        if text:
            caps_ratio = sum(1 for c in text if c.isupper()) / max(len(text), 1)
            if caps_ratio > 0.3:
                points = 10
                score += points
                triggered_rules.append(f"⚠️ Excessive capitals ({caps_ratio:.0%}) +{points}")
        
        # Rule 12: Excessive exclamation marks
        if text and text.count('!') > 2:
            points = 5
            score += points
            triggered_rules.append(f"⚠️ Multiple exclamation marks ({text.count('!')}) +{points}")
        
        # Normalize to 0-100
        normalized_score = min(score, self.max_score)
        
        return normalized_score, triggered_rules
    
    def get_risk_level(self, score):
        """Convert score to risk level"""
        if score < 40:
            return "LOW", "🟢"
        elif score < 70:
            return "MEDIUM", "🟡"
        else:
            return "HIGH", "🔴"

if __name__ == "__main__":
    # Test behavior scoring
    scorer = BehaviorRiskScorer()
    
    # Test scam profile
    scam_profile = {
        'account_age_days': 5,
        'follower_count': 8,
        'num_links': 4,
        'messages_per_day': 25,
        'post_count': 3
    }
    scam_text = "🚨 URGENT! Free money! Click here NOW! DM me for crypto investment!"
    
    score, rules = scorer.calculate_score(scam_profile, scam_text)
    level, emoji = scorer.get_risk_level(score)
    
    print("SCAM PROFILE TEST")
    print(f"Score: {score:.1f}/100")
    print(f"Level: {emoji} {level}")
    print("\nTriggered rules:")
    for rule in rules:
        print(f"  {rule}")
    
    print("\n" + "="*50 + "\n")
    
    # Test normal profile
    normal_profile = {
        'account_age_days': 500,
        'follower_count': 1200,
        'num_links': 1,
        'messages_per_day': 2,
        'post_count': 150
    }
    normal_text = "Love photography and travel. Check out my latest posts!"
    
    score, rules = scorer.calculate_score(normal_profile, normal_text)
    level, emoji = scorer.get_risk_level(score)
    
    print("NORMAL PROFILE TEST")
    print(f"Score: {score:.1f}/100")
    print(f"Level: {emoji} {level}")
    print("\nTriggered rules:")
    if rules:
        for rule in rules:
            print(f"  {rule}")
    else:
        print("  None")
