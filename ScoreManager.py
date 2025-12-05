class ScoreManager:
    def __init__(self):
        self.chars_completed = 0

    def add_chars(self, word):
        self.chars_completed += len(word)

    def chars_per_minute(self):
        return self.chars_completed

    def words_per_minute(self):
        return round(self.chars_completed / 5)