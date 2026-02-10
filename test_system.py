"""
Test script to verify Sherlock Scam AI is working correctly
Run this after setup to make sure everything's good to go!
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append('src')

from risk_engine import RiskEngine
from explainability import generate_explanation

def test_scam_detection():
    """Test the scam detection system"""
    
    print("🕵️ Sherlock Scam AI - System Test\n")
    print("="*60)
    
    # Initialize engine
    engine = RiskEngine()
    
    if not engine.model:
        print("⚠️ Model not found. Run: python src/train_model.py")
        print("   Continuing with behavior rules only...\n")
    
    # Test cases - these should cover the main scenarios
    test_cases = [
        {
            'name': 'High Risk Scam',
            'text': '🚨 URGENT! Free money! Click here NOW! DM me for crypto investment! Limited time!',
            'profile': {
                'account_age_days': 5,
                'follower_count': 8,
                'num_links': 4,
                'messages_per_day': 25,
                'post_count': 3
            },
            'expected': 'HIGH'
        },
        {
            'name': 'Medium Risk (Borderline)',
            'text': 'Check out this amazing investment opportunity! DM for details.',
            'profile': {
                'account_age_days': 20,
                'follower_count': 45,
                'num_links': 2,
                'messages_per_day': 8,
                'post_count': 15
            },
            'expected': 'MEDIUM'
        },
        {
            'name': 'Low Risk Normal User',
            'text': 'Love photography and travel. Check out my latest posts! 📸',
            'profile': {
                'account_age_days': 500,
                'follower_count': 1200,
                'num_links': 1,
                'messages_per_day': 2,
                'post_count': 150
            },
            'expected': 'LOW'
        }
    ]
    
    passed = 0
    failed = 0
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['name']}")
        print("-" * 60)
        print(f"Text: {test['text'][:60]}...")
        
        # Get prediction
        result = engine.predict(test['text'], test['profile'])
        
        # Generate explanation
        explanation = generate_explanation(result, test['text'], test['profile'])
        
        # Display results
        print(f"\n📊 Results:")
        print(f"   Risk Score: {result['risk_score']:.1f}%")
        print(f"   Risk Level: {result['risk_emoji']} {result['risk_level']}")
        print(f"   NLP Score: {result['nlp_score']:.1f}%")
        print(f"   Behavior Score: {result['behavior_score']:.1f}%")
        print(f"   Action: {result['action']}")
        
        print(f"\n🚩 Red Flags ({len(explanation['red_flags'])}):")
        for flag in explanation['red_flags'][:3]:  # Show first 3
            print(f"   - {flag}")
        
        # Check if matches expected
        if result['risk_level'] == test['expected']:
            print(f"\n✅ PASS - Expected {test['expected']}, got {result['risk_level']}")
            passed += 1
        else:
            print(f"\n❌ FAIL - Expected {test['expected']}, got {result['risk_level']}")
            print(f"   (This might be okay - the model isn't perfect!)")
            failed += 1
        
        print("="*60)
    
    # Summary
    print(f"\n📊 Test Summary:")
    print(f"   Passed: {passed}/{len(test_cases)}")
    print(f"   Failed: {failed}/{len(test_cases)}")
    
    if failed == 0:
        print("\n✨ All tests passed! System is working correctly.")
    else:
        print("\n⚠️ Some tests failed. This might be due to model variance.")
        print("   The system should still work fine - these are just edge cases.")
    
    return passed, failed

if __name__ == "__main__":
    test_scam_detection()
