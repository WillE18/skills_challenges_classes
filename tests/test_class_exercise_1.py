
import pytest 
from lib.class_exercise_1 import *

def test_empty_diary_entry():
    with pytest.raises(Exception) as error:
        entry = DiaryEntry('', '')
    error_message = str(error.value)
    assert error_message == 'Diary entry must have title and contents.'

def test_empty_diary_entry_with_title():
    with pytest.raises(Exception) as error:
        entry = DiaryEntry('Day One', '')
    error_message = str(error.value)
    assert error_message == 'Diary entry must have title and contents.'

def test_empty_diary_entry_with_contents():
    with pytest.raises(Exception) as error:
        entry = DiaryEntry('', 'Today I walked the dog.')
    error_message = str(error.value)
    assert error_message == 'Diary entry must have title and contents.'

def test_diary_entry_format():
    entry = DiaryEntry('Day One', 'Today I walked the dog.')
    assert entry.format() == 'Day One: Today I walked the dog.'

def test_diary_entry_word_count_excluding_title():
    entry = DiaryEntry('23/5/2022', 'I walked along the beach today.')
    assert entry.count_words() == 6

def test_diary_entry_word_count_including_title():
    entry = DiaryEntry('23/5/2022', 'I walked along the beach today.')
    assert entry.count_words(include_title=True) == 7

def test_diary_entry_reading_time_short_sentence():
    entry = DiaryEntry('9/12/2004', 'Just three words')
    assert entry.reading_time(2) == 2

def test_diary_entry_reading_time_mid_sentence():
    content = """
    omg i can't believe it, today is new years day. how are we in 2025
    already, it feels like just yesterday it was new years 2024. I
    hope this year is better, I want to push on and further my career
    this year. Sorry for rambling, goodbye for now diary.
    """
    entry = DiaryEntry('1/1/2025', content)
    assert entry.reading_time(100) == 1

def test_diary_entry_reading_time_long_sentence():
    content = ' '.join(['word' for i in range(0, 1000)])
    entry = DiaryEntry('Thursday', content)
    assert entry.reading_time(200) == 5

def test_reading_chunk():
    content = ' '.join(['word' for i in range(0, 1000)])
    entry = DiaryEntry('The Day', content)
    assert entry.reading_chunk(200, 1) == ' '.join(['word' for i in range(0, 200)])

def test_reading_chunk_continues():
    content = """
    one two three four five six seven eight nine ten eleven
    twelve thirteen fourteen fifteen sixteen seventeen eighteen 
    nineteen twenty twentyone twentytwo twentythree twentyfour
    twentyfive twentysix twentyseven twentyeight twentynine thirty
    """
    entry = DiaryEntry('The Day', content)
    first_expectation = 'one two three four five six seven eight nine ten'
    assert entry.reading_chunk(10, 1) == first_expectation
    second_expectation = 'eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'
    assert entry.reading_chunk(10, 1) == second_expectation

def test_reading_chunk_restarts():
    content = """
    one two three four five six seven eight nine ten eleven
    twelve thirteen fourteen fifteen sixteen seventeen eighteen 
    nineteen twenty twentyone twentytwo twentythree twentyfour
    twentyfive twentysix twentyseven twentyeight twentynine thirty
    """
    entry = DiaryEntry('The Day', content)
    first_expectation = 'one two three four five six seven eight nine ten'
    assert entry.reading_chunk(10, 1) == first_expectation
    second_expectation = 'eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'
    assert entry.reading_chunk(10, 1) == second_expectation
    third_expectation = 'twentyone twentytwo twentythree twentyfour twentyfive twentysix twentyseven twentyeight twentynine thirty'
    assert entry.reading_chunk(10, 1) == third_expectation
    fourth_expectation = first_expectation
    assert entry.reading_chunk(10, 1) == fourth_expectation