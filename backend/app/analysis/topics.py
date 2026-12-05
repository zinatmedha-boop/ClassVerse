
"""
Predefined discussion topics and their related keywords.
Used by ClassVerse relevance analysis.
"""

TOPIC_KEYWORDS = {
    "Exam Stress": [
        # Exams and preparation
        "exam", "exams", "porikkha", "porikkhar",
        "exam hall", "exam preparation", "exam stress",
        "study", "studying", "porashona", "pormu",
        "past paper", "question paper", "mock test",
        "revision", "study routine", "study schedule",
        "study session", "study plan", "study sprint",
        "pomodoro", "timed test", "exam stamina",

        # Stress and emotions
        "stress", "stressed", "anxious", "anxiety",
        "pressure", "tension", "chinta", "panic",
        "procrastination", "motivation", "morale",
        "focus", "concentration", "boredom",

        # Coping and wellbeing
        "sleep", "ghum", "power nap", "deep breathing",
        "breathing", "relax", "relaxation",
        "counseling", "counselling", "mental health",
        "study break", "short walk", "music break",
        "group study", "study buddy", "group call",
        "brain warm-up", "brain dump",

        # Study strategies
        "priority", "priorities", "hard topics",
        "subject", "revision plan", "weekly plan",
        "daily task", "must-do", "progress",
        "visualization", "micro-reward", "reward",
        "timed mock test"
    ],

    "Online Learning": [
        "online learning", "online class", "virtual class",
        "internet", "wifi", "zoom", "google meet",
        "lecture", "recorded class", "e-learning",
        "course", "tutorial", "teacher", "student",
        "assignment", "platform", "video class",
        "distance learning", "digital learning"
    ],

    "Social Media": [
        "social media", "facebook", "instagram",
        "tiktok", "youtube", "twitter", "reels",
        "posts", "followers", "likes", "comments",
        "sharing", "scrolling", "viral", "influencer",
        "content creator", "online friends",
        "social networking"
    ],

    "AI in Education": [
        "ai", "artificial intelligence", "chatgpt",
        "machine learning", "technology", "automation",
        "chatbot", "generative ai", "llm",
        "assignment", "education", "learning",
        "ai tools", "robot", "digital assistant",
        "personalized learning"
    ],

    "University Life": [
        "university", "varsity", "campus",
        "semester", "class", "classes",
        "professor", "teacher", "friends",
        "assignment", "presentation", "attendance",
        "credits", "department", "club",
        "freshers", "graduation", "exam hall",
        "hostel", "student life"
    ]
}


def get_available_topics():
    """Return the predefined ClassVerse discussion topics."""
    return list(TOPIC_KEYWORDS.keys())
