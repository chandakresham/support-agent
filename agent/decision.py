def decide_action(classification):
    if classification["risk"]=="high":
        return "escalate"
    
    return "respond"
