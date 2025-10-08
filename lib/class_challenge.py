class GrammarStats:
    def __init__(self):
        self.total_checks = 0
        self.total_correct_checks = 0

    def check(self, text):
        if text.strip() == '':
            raise Exception('Sentence cannot be empty.')
        isValid = text[0].isupper() and text[-1] in '.?!'
        self.total_checks += 1
        if isValid:
            self.total_correct_checks += 1
        return isValid
        

    def percentage_good(self):
        if self.total_checks == 0:
            raise Exception('No sentences checked.')
        return round(self.total_correct_checks/self.total_checks*100)
