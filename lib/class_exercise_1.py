import math

class DiaryEntry:
    def __init__(self, title, contents):
        if title == '' or contents == '':
            raise Exception('Diary entry must have title and contents.')
        self.title = title
        self.contents = contents
        self._chunk_start_position = 0
    def format(self):   
        return f"{self.title}: {self.contents}"

    def count_words(self, include_title=False):
        if include_title:
            return len(self.format().split())
        return len(self.contents.split())

    def reading_time(self, wpm):
        word_count = self.count_words()
        return math.ceil(word_count/wpm)

    def reading_chunk(self, wpm, minutes):
        reading_time = self.reading_time(wpm)
        chunk_multiplier = minutes/reading_time
        chunk_size = int(chunk_multiplier*self.count_words())
        result = ' '.join(self.contents.split()[self._chunk_start_position:self._chunk_start_position+chunk_size])
        self._chunk_start_position += chunk_size
        if self._chunk_start_position >= self.count_words():
            self._chunk_start_position = 0
        return result