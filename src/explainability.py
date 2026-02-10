"""
Generate human-readable explanations for risk predictions.
"""

import re
from feature_engineering import SUSPICIOUS_KEYWORDS

def highlight_suspicious_words(text):
    """
    Highlight suspicious keywords in text
    
    Returns:
        highlighted_text: text with HTML highlighting
        found_keywords: list of found keywords
    """
    
    found_keywords = []
    highlighted_text = text
    
    text_lower = text.lower()
    
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in text_lower:
            found_keywords.append(keyword)
            # Case-insensitive replacement with highlighting
            pattern = re.compile(re.escape(keyword), re.IGNORECASE)
            highlighted_text = pattern.sub(
                f'<mark style="background-color: #ff6b6b; padding: 2px 4px; border-radius: 3px;">{keyword}</mark>',
                highlighted_text
            )
    
    return highlighted_text, found_keywords

def generate_explanation(result, text, profile_data):
    """
    Generate detailed explanation of risk assessment
    
    Args:
        result: dict from RiskEngine.predict()
        text: original text
        profile_data: profile features
    
    Returns:
        explanation: dict with various explanation components
    """
    
    explanation = {
        'summary': '',
        'red_flags': [],
        'highlighted_text': text,
        'suspicious_keywords': []
    }
    
    # Highlight suspicious words
    highlighted_text, keywords = highlight_suspicious_words(text)
    explanation['highlighted_text'] = highlighted_text
    explanation['suspicious_keywords'] = keywords
    
    # Generate summary
    risk_level = result['risk_level']
    risk_score = result['risk_score']
    
    if risk_level == "HIGH":
        explanation['summary'] = f"⚠️ This profile shows **HIGH RISK** ({risk_score:.1f}%) of being a scam. Multiple red flags detected."
    elif risk_level == "MEDIUM":
        explanation['summary'] = f"⚠️ This profile shows **MEDIUM RISK** ({risk_score:.1f}%). Some suspicious patterns found."
    else:
        explanation['summary'] = f"✅ This profile shows **LOW RISK** ({risk_score:.1f}%). Appears mostly normal."
    
    # Collect red flags
    red_flags = []
    
    # From triggered rules
    if result['triggered_rules']:
        red_flags.extend(result['triggered_rules'])
    
    # From NLP score
    if result['nlp_score'] > 50:
        red_flags.append(f"🤖 AI detected scam language (confidence: {result['nlp_score']:.1f}%)")
    
    # From suspicious keywords
    if keywords:
        red_flags.append(f"🔍 Found suspicious keywords: {', '.join(keywords)}")
    
    explanation['red_flags'] = red_flags if red_flags else ["No major red flags detected"]
    
    return explanation

if __name__ == "__main__":
    # Test explainability
    text = "🚨 URGENT! Free money! Click here NOW! DM me for crypto investment!"
    
    highlighted, keywords = highlight_suspicious_words(text)
    
    print("Original text:")
    print(text)
    print("\nSuspicious keywords found:")
    print(keywords)
    print("\nHighlighted text (HTML):")
    print(highlighted)
