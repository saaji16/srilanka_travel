import tkinter as tk
from sri_lanka_chatbot import SriLankaTravelChatbot


class ChatbotGUI:
    def __init__(self, window):
        self.window = window
        self.window.title("Sri Lanka Travel & Living Assistant")
        self.chatbot = SriLankaTravelChatbot()

        self.text_area = tk.Text(window, height=25, width=85)
        self.text_area.pack(padx=10, pady=10)

        self.entry = tk.Entry(window, width=85)
        self.entry.pack(padx=10, pady=5)
        self.entry.bind("<Return>", lambda event: self.send_message())

        self.button = tk.Button(window, text="Send", command=self.send_message)
        self.button.pack(pady=5)

        self.text_area.insert(tk.END, "Bot: Hello, I can help with Sri Lanka travel and living information.\n")
        self.text_area.insert(tk.END, "Bot: Ask about places, food, transport, accommodation, weather, festivals, visa, safety or student living.\n\n")

    def send_message(self):
        user_input = self.entry.get()
        self.entry.delete(0, tk.END)
        self.text_area.insert(tk.END, "You: " + user_input + "\n")
        processed_input = self.chatbot.process_input(user_input)
        response = self.chatbot.generate_response(processed_input)
        self.text_area.insert(tk.END, "Bot: " + response + "\n\n")
        if not self.chatbot.conversation_is_active():
            self.window.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()
