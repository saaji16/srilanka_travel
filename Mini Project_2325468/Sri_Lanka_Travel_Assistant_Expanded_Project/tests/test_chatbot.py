import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from sri_lanka_chatbot import SriLankaTravelChatbot


def test_basic_responses():
    bot = SriLankaTravelChatbot()
    questions = [
        "hello",
        "what food should I try?",
        "tell me about Kandy",
        "how can I travel from Colombo to Galle?",
        "do I need a visa?",
        "can I book a hotel?",
        "bye",
    ]
    for question in questions:
        response = bot.generate_response(question)
        assert isinstance(response, str)
        assert len(response) > 0


if __name__ == "__main__":
    test_basic_responses()
    print("All simple tests passed.")
