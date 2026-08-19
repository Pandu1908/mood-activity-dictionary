mood = input("How are you feeling? ").lower()

activities = {
    "happy": "Try something creative or spend time with friends.",
    "sad": "Talk to someone you trust or do something relaxing.",
    "angry": "Take a break and try some calm breathing.",
    "tired": "Take some rest and reduce unnecessary screen time.",
    "bored": "Learn something new or try a hobby."
}

print(activities.get(
    mood,
    "Try an activity that helps you relax and feel comfortable."
))
