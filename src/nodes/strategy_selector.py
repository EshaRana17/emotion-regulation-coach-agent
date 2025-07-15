"""DBT-based emotion regulation strategy selector."""

STRATEGY_MAP = {
    "high": {
        "name": "TIPP Skills",
        "description": "DBT distress tolerance for high-intensity emotions",
        "steps": ["Temperature: Splash cold water on your face or hold ice", "Intense exercise: 20 min vigorous activity", "Paced breathing: inhale 4 counts, exhale 6 counts", "Progressive relaxation: tense and release each muscle group"],
    },
    "medium": {
        "name": "ACCEPTS",
        "description": "DBT distress tolerance — distract until emotion subsides",
        "steps": ["Activities: engage in absorbing activity", "Contributing: help someone else", "Comparisons: recall harder times you got through", "Emotions: watch something funny to shift state"],
    },
    "low": {
        "name": "Mindful Observation",
        "description": "Mindfulness for mild emotional states",
        "steps": ["Notice the emotion without judgment", "Name it: 'I notice I am feeling...'", "Observe where you feel it in your body", "Let it be present without trying to change it"],
    },
}


def select_strategy(intensity: int) -> dict:
    if intensity >= 7:
        return STRATEGY_MAP["high"]
    elif intensity >= 4:
        return STRATEGY_MAP["medium"]
    else:
        return STRATEGY_MAP["low"]
