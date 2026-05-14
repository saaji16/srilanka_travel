import csv
import os
from text_processor import TextProcessor


class KnowledgeBase:
    """Loads and searches all local CSV data files. No external APIs are used."""

    def __init__(self):
        self.processor = TextProcessor()
        self.data_dir = "data"
        self.tourism_data = self.load_csv("tourism_data.csv")
        self.knowledge = self.load_csv("sri_lanka_knowledge.csv")
        self.districts = self.load_csv("districts.csv")
        self.provinces = self.load_csv("provinces.csv")
        self.routes = self.load_csv("road_routes.csv")
        self.festivals = self.load_csv("festivals.csv")
        self.weather = self.load_csv("weather.csv")
        self.visa_info = self.load_csv("visa_info.csv")
        self.booking_data = self.load_csv("booking_data.csv")
        self.map_coordinates = self.load_csv("map_coordinates.csv")

    def load_csv(self, filename):
        path = os.path.join(self.data_dir, filename)
        rows = []
        try:
            with open(path, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    rows.append(row)
        except FileNotFoundError:
            print("Missing data file:", path)
        return rows

    def search_rows(self, rows, field, value):
        results = []
        for row in rows:
            if field in row and self.processor.clean_text(row[field]) == self.processor.clean_text(value):
                results.append(row)
        return results

    def search_by_keywords(self, rows, user_input, keyword_field="keywords"):
        text = self.processor.clean_text(user_input)
        words = self.processor.tokenize(text)
        best_row = None
        best_score = 0

        for row in rows:
            if keyword_field not in row:
                continue
            score = 0
            keyword_list = row[keyword_field].split("|")
            for keyword in keyword_list:
                keyword = self.processor.clean_text(keyword)
                if keyword in text or keyword in words:
                    score = score + 1
            if score > best_score:
                best_score = score
                best_row = row

        return best_row

    def search_by_category(self, category):
        results = []
        for item in self.knowledge:
            if item["category"].lower() == category.lower():
                results.append(item)
        return results

    def find_tourism_place(self, user_input):
        text = self.processor.clean_text(user_input)
        for place in self.tourism_data:
            if self.processor.clean_text(place["place"]) in text:
                return place
        return self.search_by_keywords(self.tourism_data, user_input)

    def find_district(self, user_input):
        text = self.processor.clean_text(user_input)
        for district in self.districts:
            if self.processor.clean_text(district["district"]) in text:
                return district
        return None

    def find_province(self, user_input):
        text = self.processor.clean_text(user_input)
        for province in self.provinces:
            if self.processor.clean_text(province["province"]) in text:
                return province
        return None

    def find_route(self, user_input):
        text = self.processor.clean_text(user_input)
        for route in self.routes:
            start = self.processor.clean_text(route["start"])
            end = self.processor.clean_text(route["end"])
            if start in text and end in text:
                return route
        return self.search_by_keywords(self.routes, user_input)

    def find_weather(self, user_input):
        return self.search_by_keywords(self.weather, user_input)

    def find_festival(self, user_input):
        return self.search_by_keywords(self.festivals, user_input)

    def find_booking(self, user_input):
        return self.search_by_keywords(self.booking_data, user_input)

    def find_visa(self, user_input):
        return self.search_by_keywords(self.visa_info, user_input)

    def find_map(self, user_input):
        text = self.processor.clean_text(user_input)
        for item in self.map_coordinates:
            if self.processor.clean_text(item["place"]) in text:
                return item
        return self.search_by_keywords(self.map_coordinates, user_input)
