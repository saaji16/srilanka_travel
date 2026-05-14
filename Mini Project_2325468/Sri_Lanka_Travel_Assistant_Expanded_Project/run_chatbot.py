from sri_lanka_chatbot import SriLankaTravelChatbot


if __name__ == "__main__":
    chatbot = SriLankaTravelChatbot()
    chatbot.greeting()

    response = "How can I help you?"
    while chatbot.conversation_is_active():
        response = chatbot.respond(response)

    chatbot.farewell()
