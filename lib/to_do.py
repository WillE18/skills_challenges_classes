class ToDo:
    def __init__(self):
        self.list = []
    def add(self, title, description):
        if title.strip() == '' or description.strip() == '':
            raise Exception('Item must have title and description')
        self.list.append({
            'title': title,
            'description': description
        })
    def view_all(self):
        if len(self.list) < 1:
            raise Exception('No items in To Do List')
        return self.list
    def completed(self, title):
        if title not in [item['title'] for item in self.list]:
            raise Exception('No to do item with title Book')
        self.list = [item for item in self.list if item['title'] != title]