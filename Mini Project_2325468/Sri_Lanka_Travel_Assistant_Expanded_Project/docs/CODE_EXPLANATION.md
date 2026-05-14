# Code explanation

## `run_chatbot.py`
This is the file you run. It creates the chatbot object, shows the greeting, and keeps the conversation running until the user types bye, exit or quit.

## `chatbot_base.py`
This is the base class. The project chatbot inherits from this class.

## `sri_lanka_chatbot.py`
This is the main chatbot class. It connects all parts of the project together:
- processes user input
- detects intent
- searches local data
- builds a response
- remembers the user name and previous topic
- exports chat logs

## `intent_recognizer.py`
This file detects what the user is asking about. It uses simple scoring with keywords and regex.

## `knowledge_base.py`
This file loads all CSV data files and searches them.

## `response_builder.py`
This file formats data into readable chatbot responses.

## `text_processor.py`
This file cleans text, removes punctuation, tokenises the input and finds numbers.

## `gui.py`
This is an optional Tkinter interface. The terminal version is the main version.

## `data/`
This folder stores all local datasets. No online API is used.
