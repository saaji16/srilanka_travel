import re
from text_processor import TextProcessor


class IntentRecognizer:
    """Recognises the user intent using keywords, regex and simple scoring."""

    def __init__(self):
        self.processor = TextProcessor()
        self.intent_keywords = {
            "greeting": ["hi", "hello", "hey", "good morning", "good afternoon"],
            "farewell": ["bye", "goodbye", "exit", "quit", "see you"],
            "help": ["help", "menu", "what can you do"],
            "food": ["food", "eat", "dish", "meal", "kottu", "hoppers", "curry", "restaurant"],
            "places": ["place", "places", "visit", "attraction", "destination", "see", "tour", "beach", "temple", "waterfall"],
            "district": ["district", "province", "area", "town"],
            "transport": ["transport", "bus", "train", "taxi", "tuk", "travel", "route", "road"],
            "accommodation": ["hotel", "hostel", "stay", "guest house", "homestay", "accommodation", "resort"],
            "safety": ["safe", "safety", "danger", "emergency", "hospital", "police", "risk"],
            "culture": ["culture", "festival", "temple", "respect", "custom", "language", "tradition"],
            "student_living": ["student", "sim", "budget", "university", "living", "money", "daily", "study"],
            "weather": ["weather", "rain", "season", "monsoon", "climate", "sunny"],
            "visa": ["visa", "passport", "eta", "immigration", "entry"],
            "booking": ["book", "booking", "reservation", "reserve", "ticket"],
            "map": ["map", "location", "coordinates", "where is"],
            "itinerary": ["itinerary", "plan", "days", "day trip", "schedule"],
            "export": ["export", "save", "chat log"],
        }

    def detect_intent(self, user_input):
        text = self.processor.clean_text(user_input)
        words = self.processor.tokenize(text)

        if re.search(r"\b(my name is|i am|i'm)\b", text):
            return "name"

        best_intent = "unknown"
        best_score = 0

        for intent, keywords in self.intent_keywords.items():
            score = 0
            for keyword in keywords:
                if " " in keyword:
                    if keyword in text:
                        score = score + 2
                else:
                    if keyword in words:
                        score = score + 1
            if score > best_score:
                best_score = score
                best_intent = intent

        if best_score == 0:
            return "unknown"
        return best_intent

    def extract_name(self, user_input):
        patterns = [
            r"my name is ([A-Za-z]+)",
            r"i am ([A-Za-z]+)",
            r"i'm ([A-Za-z]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                return match.group(1).capitalize()
        return None

    def extract_location(self, user_input):
        locations = [
            "colombo", "kandy", "galle", "ella", "sigiriya", "jaffna", "anuradhapura",
            "polonnaruwa", "nuwara eliya", "trincomalee", "batticaloa", "matara", "negombo",
            "hambantota", "badulla", "ratnapura", "kurunegala", "puttalam", "mannar",
            "vavuniya", "kilinochchi", "mullaitivu", "ampara", "monaragala", "kegalle",
            "kalutara", "gampaha", "matale", "mirissa", "unawatuna", "bentota", "arugam bay",
            "adams peak", "wilpattu", "yala", "dambulla", "hikkaduwa"
        ]
        text = self.processor.clean_text(user_input)
        for location in locations:
            if location in text:
                return location.title()
        return None
