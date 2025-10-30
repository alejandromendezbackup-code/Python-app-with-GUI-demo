from datetime import datetime

class Actor:

    def __init__(self, first_name, last_name, date_of_birth, height, weight, is_still_active):
        self.first_name = first_name
        self.last_name = last_name
        self.date_of_birth = date_of_birth
        self.height = height
        self.weight = weight
        self.is_still_active = is_still_active
    def convert_values_to_strings(self):
        date_of_birth = datetime.strftime(self.date_of_birth, '%Y/%m/%d') #YYYY/MM/DD
        height = str(self.height)
        weight = str(self.weight)
        is_still_active = str(self.is_still_active)

        return [self.first_name, self.last_name, date_of_birth, height, weight, is_still_active]