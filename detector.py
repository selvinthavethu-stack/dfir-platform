import random

def detect_threat():
    threat = random.choice([True, False])
    
    if threat:
        print("⚠️ Threat Detected!")
        return True
    else:
        print("✅ System Safe")
        return False