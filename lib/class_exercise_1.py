class DiaryEntry:
    def __init__(self, title, contents):
        if title == '' or contents == '':
            raise Exception('Diary entry must have title and contents.')
        self.title = title
        self.contents = contents
        self._chunk_start_position = 0
    def format(self):   
        return f"{self.title}: {self.contents}"

    def count_words(self):
        return len(self.contents.split())

    def reading_time(self, wpm):
        word_count = self.count_words()
        return word_count/wpm

    def reading_chunk(self, wpm, minutes):
        # Parameters
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   string: a chunk of the contents that the user could read in the
        #           given number of minutes
        #
        # If called again, `reading_chunk` should return the next chunk,
        # skipping what has already been read, until the contents is fully read.
        # The next call after that should restart from the beginning.
        reading_time = self.reading_time(wpm)
        chunk_multiplier = minutes/reading_time
        chunk_size = int(chunk_multiplier*self.count_words())
        result = ' '.join(self.contents.split()[self._chunk_start_position:self._chunk_start_position+chunk_size])
        self._chunk_start_position += chunk_size
        if self._chunk_start_position >= self.count_words():
            self._chunk_start_position = 0
        return result