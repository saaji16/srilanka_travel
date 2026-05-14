class ResponseBuilder:
    """Formats answers from local data into clear chatbot responses."""

    def safety_warning(self):
        return "\nNote: This is general guidance. For visas, health, weather, legal, emergency or booking decisions, check official sources."

    def help_message(self):
        return (
            "You can ask about Sri Lanka travel and living topics.\n"
            "Examples:\n"
            "- What food should I try?\n"
            "- Tell me about Kandy\n"
            "- How can I travel from Colombo to Galle?\n"
            "- What is the weather like in Ella?\n"
            "- Do I need a visa?\n"
            "- Can I book a hotel?\n"
            "- Make a 3 day itinerary"
        )

    def fallback_message(self):
        return (
            "Sorry, I did not understand that clearly. Try asking about places, food, transport, accommodation, "
            "weather, festivals, visa, booking, districts, culture, safety or student living."
        )

    def tourism_response(self, row):
        return (
            f"{row['place']} ({row['district']})\n"
            f"Type: {row['type']}\n"
            f"Best for: {row['best_for']}\n"
            f"Description: {row['description']}\n"
            f"Tip: {row['tip']}"
        )

    def knowledge_response(self, row):
        response = row["response"]
        if row.get("warning", "no").lower() == "yes":
            response = response + self.safety_warning()
        return response

    def district_response(self, row):
        return (
            f"{row['district']} District is in the {row['province']} Province.\n"
            f"Main city/town: {row['main_city']}\n"
            f"Travel note: {row['travel_note']}"
        )

    def province_response(self, row):
        return (
            f"{row['province']} Province\n"
            f"Main city: {row['main_city']}\n"
            f"Known for: {row['known_for']}\n"
            f"Travel note: {row['travel_note']}"
        )

    def route_response(self, row):
        return (
            f"Route: {row['start']} to {row['end']}\n"
            f"Suggested transport: {row['transport']}\n"
            f"Approximate time: {row['time']}\n"
            f"Estimated cost level: {row['cost_level']}\n"
            f"Tip: {row['tip']}" + self.safety_warning()
        )

    def weather_response(self, row):
        return (
            f"Weather / season information for {row['region']}\n"
            f"Best months: {row['best_months']}\n"
            f"Rainy period: {row['rainy_period']}\n"
            f"General climate: {row['climate_note']}" + self.safety_warning()
        )

    def festival_response(self, row):
        return (
            f"Festival: {row['festival']}\n"
            f"Usual period: {row['usual_period']}\n"
            f"Where: {row['location']}\n"
            f"Why it matters: {row['description']}"
        )

    def visa_response(self, row):
        return (
            f"Visa topic: {row['topic']}\n"
            f"General information: {row['information']}\n"
            f"Reminder: {row['note']}" + self.safety_warning()
        )

    def booking_response(self, row):
        return (
            f"Booking support: {row['service']}\n"
            f"What I can do: {row['simulation_response']}\n"
            f"Important: I cannot make real bookings or payments. Please use official booking websites to confirm details." + self.safety_warning()
        )

    def map_response(self, row):
        return (
            f"Map/location information for {row['place']}\n"
            f"Approximate coordinates: {row['latitude']}, {row['longitude']}\n"
            f"Static location note: {row['location_note']}\n"
            "This chatbot does not use live maps API."
        )
