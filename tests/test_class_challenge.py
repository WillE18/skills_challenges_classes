import pytest
from lib.class_challenge import *

def test_valid_sentence_check():
    sentence = GrammarStats()
    isValid = sentence.check('This is a valid sentence.')
    assert isValid == True

def test_valid_sentence_check_exclamation():
    sentence = GrammarStats()
    isValid = sentence.check('This is also a valid sentence!')
    assert isValid == True

def test_valid_sentence_check_question():
    sentence = GrammarStats()
    isValid = sentence.check('Is this a valid sentence?')
    assert isValid == True

def test_empty_string():
    sentence = GrammarStats()
    with pytest.raises(Exception) as error:
        sentence.check('')
    error_message = str(error.value)
    assert error_message == 'Sentence cannot be empty.'

def test_half_valid_sentence():
    sentence = GrammarStats()
    isValid = sentence.check('this sentence is half valid.')
    assert isValid == False

def test_alternative_half_valid_sentence():
    sentence = GrammarStats()
    isValid = sentence.check('This sentence is half valid')
    assert isValid == False

def test_invalid_sentence():
    sentence = GrammarStats()
    isValid = sentence.check('this sentence is not at all valid')
    assert isValid == False


def test_percentage_100():
    sentence = GrammarStats()
    sentence.check('This is a valid sentence.')
    sentence.check('This is also a valid sentence.')
    sentence.check('This is too, is a valid sentence.')
    percentage = sentence.percentage_good()
    assert percentage == 100

def test_no_checks():
    sentence = GrammarStats()
    with pytest.raises(Exception) as error:
        sentence.percentage_good()
    error_message = str(error.value)
    assert error_message == 'No sentences checked.'

def test_percentage_random():
    sentence = GrammarStats()
    sentence.check('This is a valid sentence.')
    sentence.check('this is not a valid sentence.')
    sentence.check('This is also not a valid sentence')
    sentence.check('this is not a valid sentence.')
    sentence.check('this is not a valid sentence.')
    sentence.check('This is also not a valid sentence')
    sentence.check('This is also a valid sentence?')
    sentence.check('This is also a valid sentence!')
    percentage = sentence.percentage_good()
    assert percentage == 38