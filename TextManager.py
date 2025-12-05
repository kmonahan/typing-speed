class TextManager:
    def __init__(self):
        with open("sample-text.txt") as sample_text:
            sample_contents = sample_text.read()
            self.sample_words = [word for word in sample_contents.split(' ') if len(word) >= 3]
        self.current_word = self.sample_words[0]

    def check_word(self, entered_word):
        return entered_word == self.current_word

    def advance_word(self):
        self.sample_words = self.sample_words[1:]
        self.current_word = self.sample_words[0]
        return self.current_word
