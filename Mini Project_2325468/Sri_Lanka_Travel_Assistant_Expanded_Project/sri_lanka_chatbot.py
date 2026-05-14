from datetime import datetime
from chatbot_base import ChatbotBase
from text_processor import TextProcessor
from intent_recognizer import IntentRecognizer
from knowledge_base import KnowledgeBase
from response_builder import ResponseBuilder


class SriLankaTravelChatbot(ChatbotBase):
    """Sri Lanka Travel & Living Assistant Chatbot.

    This is a local Python NLP chatbot. It does not use external APIs.
    It uses local CSV data, intent recognition, regex/string processing and retrieval.
    """

    def __init__(self, name="Sri Lanka Travel Bot"):
        super().__init__(name)
        self.processor = TextProcessor()
        self.intent_recognizer = IntentRecognizer()
        self.knowledge_base = KnowledgeBase()
        self.response_builder = ResponseBuilder()
        self.user_name = ""
        self.previous_topic = ""
        self.previous_location = ""
        self.chat_log = []

    def greeting(self):
        print("=" * 65)
        print("Hello, I am", self.name)
        print("I can help with Sri Lanka travel and student living information.")
        print("Ask about places, districts, routes, food, accommodation, weather,")
        print("festivals, visa, booking simulation, maps, safety or student living.")
        print("Type 'help' for examples or 'bye' to exit.")
        print("=" * 65)

    def farewell(self):
        print("Thank you for using the Sri Lanka Travel & Living Assistant Chatbot.")
        print("Goodbye!")

    def process_input(self, user_input):
        return user_input.strip()

    def remember_chat(self, user_input, bot_response):
        self.chat_log.append("User: " + user_input)
        self.chat_log.append(self.name + ": " + bot_response)

    def export_chat_log(self):
        filename = "exports/chat_log.txt"
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Sri Lanka Travel & Living Assistant Chat Log\n")
            file.write("Created: " + str(datetime.now()) + "\n")
            file.write("=" * 50 + "\n\n")
            for line in self.chat_log:
                file.write(line + "\n")
        return "Your chat log has been saved in exports/chat_log.txt"

    def make_itinerary(self, user_input):
        days = self.processor.find_number(user_input)
        if days is None:
            days = 3

        if days <= 1:
            return (
                "1 day Sri Lanka plan:\n"
                "Day 1: Explore Colombo, try Sri Lankan food, visit Galle Face Green or Gangaramaya Temple.\n"
                "Keep the day simple and check opening times before travelling."
            )
        if days == 2:
            return (
                "2 day Sri Lanka plan:\n"
                "Day 1: Colombo city, local food and shopping.\n"
                "Day 2: Kandy or Galle day trip depending on your interest.\n"
                "Tip: Travel times can be long, so avoid adding too many places."
            )
        if days == 3:
            return (
                "3 day Sri Lanka plan:\n"
                "Day 1: Colombo - city walk, food and cultural places.\n"
                "Day 2: Kandy - Temple of the Tooth, lake area and hill-country culture.\n"
                "Day 3: Galle or Negombo - coastal visit and relaxed final day."
            )
        return (
            str(days) + " day Sri Lanka plan:\n"
            "Days 1-2: Colombo and nearby coastal areas.\n"
            "Days 3-4: Kandy and central hill country.\n"
            "Days 5+: Add Ella, Sigiriya, Galle, Jaffna, Trincomalee or Anuradhapura.\n"
            "Balance culture, beaches, nature and rest days."
        )

    def generate_response(self, processed_input):
        user_input = processed_input
        text = self.processor.clean_text(user_input)

        if text == "":
            response = "Please type a question."
            self.remember_chat(user_input, response)
            return response

        intent = self.intent_recognizer.detect_intent(user_input)

        if intent == "farewell":
            self._conversation_is_active = False
            response = "Goodbye. I hope your Sri Lanka travel planning goes well."
            self.remember_chat(user_input, response)
            return response

        if intent == "greeting":
            if self.user_name:
                response = "Hello " + self.user_name + ". How can I help you with Sri Lanka today?"
            else:
                response = "Hello. I can help with Sri Lanka places, food, transport, weather, visa, booking simulation and student living."
            self.remember_chat(user_input, response)
            return response

        if intent == "help":
            response = self.response_builder.help_message()
            self.remember_chat(user_input, response)
            return response

        if intent == "name":
            name = self.intent_recognizer.extract_name(user_input)
            if name:
                self.user_name = name
                response = "Nice to meet you, " + self.user_name + ". I will remember your name during this chat."
            else:
                response = "I could not find your name clearly. Try typing: my name is Sajitha"
            self.remember_chat(user_input, response)
            return response

        if intent == "export":
            response = self.export_chat_log()
            self.remember_chat(user_input, response)
            return response

        if intent == "itinerary":
            response = self.make_itinerary(user_input)
            self.previous_topic = "itinerary"
            self.remember_chat(user_input, response)
            return response

        # More specific local-data searches first.
        route = self.knowledge_base.find_route(user_input)
        if route:
            response = self.response_builder.route_response(route)
            self.previous_topic = "transport"
            self.remember_chat(user_input, response)
            return response

        if intent == "weather":
            weather = self.knowledge_base.find_weather(user_input)
            if weather:
                response = self.response_builder.weather_response(weather)
                self.previous_topic = "weather"
                self.remember_chat(user_input, response)
                return response

        if intent == "festival" or intent == "culture":
            festival = self.knowledge_base.find_festival(user_input)
            if festival:
                response = self.response_builder.festival_response(festival)
                self.previous_topic = "festival"
                self.remember_chat(user_input, response)
                return response

        if intent == "visa":
            visa = self.knowledge_base.find_visa(user_input)
            if visa:
                response = self.response_builder.visa_response(visa)
                self.previous_topic = "visa"
                self.remember_chat(user_input, response)
                return response

        if intent == "booking":
            booking = self.knowledge_base.find_booking(user_input)
            if booking:
                response = self.response_builder.booking_response(booking)
                self.previous_topic = "booking"
                self.remember_chat(user_input, response)
                return response

        if intent == "map":
            map_item = self.knowledge_base.find_map(user_input)
            if map_item:
                response = self.response_builder.map_response(map_item)
                self.previous_topic = "map"
                self.remember_chat(user_input, response)
                return response

        place = self.knowledge_base.find_tourism_place(user_input)
        if place:
            self.previous_location = place["place"]
            response = self.response_builder.tourism_response(place)
            self.previous_topic = "places"
            self.remember_chat(user_input, response)
            return response

        district = self.knowledge_base.find_district(user_input)
        if district:
            self.previous_location = district["district"]
            response = self.response_builder.district_response(district)
            self.previous_topic = "district"
            self.remember_chat(user_input, response)
            return response

        province = self.knowledge_base.find_province(user_input)
        if province:
            response = self.response_builder.province_response(province)
            self.previous_topic = "province"
            self.remember_chat(user_input, response)
            return response

        if intent != "unknown":
            rows = self.knowledge_base.search_by_category(intent)
            if rows:
                response = self.response_builder.knowledge_response(rows[0])
                self.previous_topic = intent
                self.remember_chat(user_input, response)
                return response

        keyword_item = self.knowledge_base.search_by_keywords(self.knowledge_base.knowledge, user_input)
        if keyword_item:
            response = self.response_builder.knowledge_response(keyword_item)
            self.previous_topic = keyword_item["category"]
            self.remember_chat(user_input, response)
            return response

        response = self.response_builder.fallback_message()
        self.remember_chat(user_input, response)
        return response
