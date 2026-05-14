from sri_lanka_chatbot import SriLankaTravelChatbot

chatbot = SriLankaTravelChatbot()
chatbot.greeting()

while chatbot.conversation_is_active():
    chatbot.respond()

chatbot.farewell()
