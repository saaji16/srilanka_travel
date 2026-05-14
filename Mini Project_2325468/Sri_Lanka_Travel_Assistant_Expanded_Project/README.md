# Sri Lanka Travel & Living Assistant Chatbot

Student name: Sajitha Rasathurai  
Student number: 2325468  
Module: FGCT5026 Introduction to Artificial Intelligence
Project Title: Sri Lanka Travel & Living Assistant Chatbot


## Project summary
This is a local Python chatbot that helps users ask simple questions about Sri Lanka travel and student living. It can answer about places, districts, provinces, routes, food, accommodation, culture, safety, weather/season notes, visa reminders, festivals and simulated booking guidance.

## Important rules followed
- No OpenAI API
- No Gemini API
- No Claude API
- No Dialogflow
- No maps API
- No weather API
- No booking API
- No external API or cloud service
- No untrained base LLM

The chatbot uses local CSV files and class-taught methods: string processing, regex, intent recognition, local retrieval and simple context memory.

## Main file to run
Run this file:

```bash
python run_chatbot.py
```

On Windows, if `python` does not work:

```bash
py run_chatbot.py
```

## Optional GUI

```bash
python gui.py
```

## Example questions
- hi
- my name is Sajitha
- what food should I try in Sri Lanka?
- tell me about Kandy
- what can I see in Jaffna?
- how can I travel from Colombo to Galle?
- what is the weather like in Ella?
- do I need a visa?
- can I book a hotel?
- tell me about Vesak
- give me safety tips
- make a 3 day itinerary
- export chat log
- bye

## Data files
The project includes multiple local datasets:

- `sri_lanka_knowledge.csv`
- `tourism_data.csv`
- `districts.csv`
- `provinces.csv`
- `road_routes.csv`
- `routes.csv`
- `weather.csv`
- `festivals.csv`
- `visa_info.csv`
- `booking_data.csv`
- `map_coordinates.csv`

