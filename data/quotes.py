"""
Quote bank + lightweight generative engine for AI Motivation Studio.

Works fully offline (no API key needed) by combining a curated quote bank
with a template-based recombination engine, so "Generate" feels fresh on
every click. If ANTHROPIC_API_KEY is set in the environment, the app will
optionally use it for true AI generation (see utils/quote_generator.py).
"""

import random

CATEGORIES = [
    "AI Engineer",
    "Entrepreneur",
    "Founder",
    "Student",
    "Fitness",
    "Leadership",
]

CATEGORY_ICONS = {
    "AI Engineer": "🤖",
    "Entrepreneur": "🚀",
    "Founder": "🧠",
    "Student": "📚",
    "Fitness": "💪",
    "Leadership": "🧭",
}

# Curated base quotes per category
QUOTE_BANK = {
    "AI Engineer": [
        "Every bug you fix today trains the engineer you'll be tomorrow.",
        "Models overfit. Great engineers don't — keep generalizing your skills.",
        "The best architectures are built one failed experiment at a time.",
        "Ship the model, learn from the drift, iterate without ego.",
        "Your gradient may vanish. Your discipline shouldn't.",
        "Data cleans slower than ambition — be patient with both.",
    ],
    "Entrepreneur": [
        "Revenue forgives almost everything. Chase signal, not noise.",
        "The market doesn't care about your deck — only your delivery.",
        "Every 'no' is just data you haven't priced in yet.",
        "Build the thing ten people love before the thing a million might.",
        "Cash flow is oxygen. Vision is the destination. Don't confuse them.",
        "Momentum is a feature you have to ship every single day.",
    ],
    "Founder": [
        "You don't need permission to start. You need conviction to continue.",
        "The company becomes what you tolerate in the first ninety days.",
        "Founders don't avoid chaos — they build the calm inside it.",
        "Your team can feel your certainty before you say a word.",
        "Zero to one isn't a milestone, it's a mindset you keep choosing.",
        "The hardest round to close is the one with yourself.",
    ],
    "Student": [
        "Every page you finish is a future version of you saying thank you.",
        "Confusion is just understanding that hasn't arrived yet.",
        "Grades fade. The discipline you build studying for them doesn't.",
        "You're not behind — you're mid-story, not at the ending.",
        "Small consistent study beats brilliant chaos every semester.",
        "The version of you who gives up learns nothing. Stay in the room.",
    ],
    "Fitness": [
        "The rep you didn't want to do is the one that changes you.",
        "Discipline is just motivation that showed up anyway.",
        "Your body keeps the score of every promise you kept to it.",
        "Strength is built in the set you almost skipped.",
        "Consistency beats intensity when intensity always shows up late.",
        "You don't find willpower. You build it, one workout at a time.",
    ],
    "Leadership": [
        "People don't follow titles. They follow certainty under pressure.",
        "The best leaders make hard decisions look like clear ones.",
        "Your team's ceiling is usually just your own comfort zone.",
        "Leadership is deciding what silence in the room actually means.",
        "Trust is built in inches and lost in seconds — guard it daily.",
        "The room remembers how you made people feel, not what you said.",
    ],
}

# Template fragments used to remix quotes into new-feeling combinations
OPENERS = [
    "Remember:",
    "Today's truth:",
    "Keep this close:",
    "A reminder:",
    "Worth repeating:",
    "",
]

CLOSERS = [
    "Keep going.",
    "That's the whole game.",
    "Own it.",
    "Now execute.",
    "Say it again tomorrow.",
    "",
]


def get_categories():
    return CATEGORIES


def generate_quote(category: str) -> str:
    """Return a freshly remixed motivational quote for a category."""
    base = random.choice(QUOTE_BANK.get(category, QUOTE_BANK["Founder"]))
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)

    parts = [p for p in [opener, base, closer] if p]
    return " ".join(parts)


def linkedin_share_text(quote: str, category: str) -> str:
    icon = CATEGORY_ICONS.get(category, "✨")
    return (
        f"{icon} {quote}\n\n"
        f"— Generated with AI Motivation Studio | #{category.replace(' ', '')} "
        f"#Motivation #Growth"
    )
