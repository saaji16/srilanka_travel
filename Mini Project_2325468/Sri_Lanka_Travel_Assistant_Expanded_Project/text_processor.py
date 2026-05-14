import re
import string


class TextProcessor:
    """Small helper class for local text processing."""

    def clean_text(self, text):
        text = text.lower()
        text = text.strip()
        text = re.sub(r"\s+", " ", text)
        return text

    def remove_punctuation(self, text):
        clean = ""
        for ch in text:
            if ch not in string.punctuation:
                clean = clean + ch
        return clean

    def tokenize(self, text):
        text = self.clean_text(text)
        text = self.remove_punctuation(text)
        words = text.split()
        return words

    def find_number(self, text):
        match = re.search(r"\d+", text)
        if match:
            return int(match.group())
        return None
