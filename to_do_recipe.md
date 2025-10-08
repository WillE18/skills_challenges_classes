# To Do List Class Design Recipe

## 1. Describe the Problem

```
As a user
So that I can keep track of my tasks
I want a program that I can add todo tasks to and see a list of them.

As a user
So that I can focus on tasks to complete
I want to mark tasks as complete and have them disappear from the list.
```

## 2. Design the Class Interface

```python
class ToDo:
    # User-facing properties:
    #   list: list

    def __init__(self):
        pass

    def add(self, to_do_title, to_do_description):
        # Parameters:
        #   to_do_title: string representing the title of the to do item
        #   to_do_description: string representing the description of the item
        # Returns:
        #   None
        # Side-effects
        #   Saves the to_do to the list as a dict

    def view_all(self):
        # Parameters:
        #   None
        # Returns:
        #   A list of all the to do items
        # Side-effects
        #   None

    def completed(self, to_do_title):
        # Parameters:
        #   to_do_title: string representing the title of the to do item
        # Returns:
        #   Nothing
        # Side-effects:
        #   Removes to do item from the list to mark as completed
```

## 3. Create Examples as Tests

``` python

"""
Given a title and description
Adds the to do item to the list
"""
todo = ToDo()
todo.add('Bike', 'Take bike to the bike repair shop') # => [{'title':'Bike', 'description':Take bike to the bike repair shop'}]

"""
Given an empty title and description
Raises an exception
"""

todo = ToDo()
todo.add('', '') # => Exception('Item must have title and description')

"""
Given no title but a description
Raises an exception
"""

todo = ToDo()
todo.add('', 'Take bike to the bike repair shop') # => Exception('Item must have title and description')

"""
Given a title but no description
Raises an exception
"""

todo = ToDo()
todo.add('Bike', '') # => Exception('Item must have title and description')

"""
Viewing all to_do_items when none have been added
Raises an exception
"""

todo = ToDo()
todo.view_all() # => Exception('No items in To Do List')

"""
Viewing all to_do_items after adding
Displays todo items
"""

todo = ToDo()
todo.add('Bike', 'Take bike to the bike repair shop')
todo.add('Phone Cable', 'Buy a new phone charger')
todo.view_all() # => 'Bike: Take bike to the bike repair shop
                #     Phone Cable: Buy a new phone charger'

"""
Given a valid title to complete a to do item
Removed to do item from list
"""

todo = ToDo()
todo.add('Bike', 'Take bike to the bike repair shop')
todo.add('Phone Cable', 'Buy a new phone charger')
todo.completed('Bike')
todo.view_all() # => 'Phone Cable: Buy a new phone charger'

"""
Given an invalid title to complete a to do item
Raises an exception
"""

todo = ToDo()
todo.completed('Book') # => Exception('No to do item with title Book')

```

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
