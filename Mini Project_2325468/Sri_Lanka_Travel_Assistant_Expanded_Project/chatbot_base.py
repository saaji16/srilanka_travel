class ChatbotBase:
    """
    Lecturer-style base class for a chatbot.
    My own chatbot inherits from this class and overrides the main functions.
    """

    def __init__(self, name="Chatbot"):
        self.name = name
        self._conversation_is_active = True

    def greeting(self):
        print("Hello, I am", self.name)

    def farewell(self):
        print("Goodbye.")

    def conversation_is_active(self):
        return self._conversation_is_active

    def process_input(self, user_input):
        return user_input

    def generate_response(self, processed_input):
        return "I am not sure how to respond to that."

    def respond(self, previous_response=""):
        user_input = input("You: ")
        processed_input = self.process_input(user_input)
        response = self.generate_response(processed_input)
        print(self.name + ":", response)
        return response
