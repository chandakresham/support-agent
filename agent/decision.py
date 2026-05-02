# Decision Engine

# It will decide whether it needs to get escalated or responded.

def decide_action(classification):
    if classification["risk"]=="high":
        return "escalate"
    
    return "respond"