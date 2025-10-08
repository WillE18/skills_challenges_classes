import pytest
from lib.to_do import *

def test_title_and_description():
    todo = ToDo()
    todo.add('Bike', 'Take bike to the bike repair shop')
    assert todo.list[0]['title'] == 'Bike'
    assert todo.list[0]['description'] == 'Take bike to the bike repair shop'

def test_empty_title_and_description():
    todo = ToDo()
    with pytest.raises(Exception) as error:
        todo.add('', '')
    error_message = str(error.value)
    assert error_message == 'Item must have title and description'

def test_empty_title_but_description():
    todo = ToDo()
    with pytest.raises(Exception) as error:
        todo.add('', 'Take bike to the bike repair shop')
    error_message = str(error.value)
    assert error_message == 'Item must have title and description'

def test_title_but_empty_description():
    todo = ToDo()
    with pytest.raises(Exception) as error:
        todo.add('Bike', '')
    error_message = str(error.value)
    assert error_message == 'Item must have title and description'

def test_view_all_items_empty():
    todo = ToDo()
    with pytest.raises(Exception) as error:
        todo.view_all()
    error_message = str(error.value)
    assert error_message == 'No items in To Do List'

def test_view_all_items():
    todo = ToDo()
    todo.add('Bike', 'Take bike to the bike repair shop')
    todo.add('Phone Cable', 'Buy a new phone charger')
    result = [{'description': 'Take bike to the bike repair shop', 'title': 'Bike'}, {'description': 'Buy a new phone charger', 'title': 'Phone Cable'}]
    assert todo.view_all() == result

def test_complete_valid_item():
    todo = ToDo()
    todo.add('Bike', 'Take bike to the bike repair shop')
    todo.add('Phone Cable', 'Buy a new phone charger')
    todo.completed('Bike')
    assert todo.view_all() == [{'description': 'Buy a new phone charger', 'title': 'Phone Cable'}]

def test_complete_invalid_item():
    todo = ToDo()
    with pytest.raises(Exception) as error:
        todo.completed('Book')
    error_message = str(error.value)
    assert error_message == 'No to do item with title Book'