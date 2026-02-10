class Patient:
    def __init__(self, name,gender,amount_to_pay):
        self.name = name
        self.gender = gender
        self.amount_to_pay = amount_to_pay
class Inpatient(Patient):
    def __init__(self, name, gender, amount_to_pay,days_admitted):
        super().__init__(name, gender, amount_to_pay)
        self.days_admitted = days_admitted
Patient1 = Patient('Alex', 'Male', 2000)
Inpatient1 = Inpatient('Esther', 'Female', 2000, 2)

class Guests:
    def __init__(self, name, gender, room_type, bill_amount):
        self.name = name
        self.gender = gender
        self.room_type = room_type
        self.bill_amount = bill_amount
class RegularGuest:
    def __init__(self, name, gender, room_type, bill_amount, days_stayed):
        super().__init__(name, gender, room_type, bill_amount)
        self.days_stayed = days_stayed
class CorporateGuest:
    def __init__(self, name, gender, room_type, bill_amount, days_payed):
         super().__init__(name, gender, room_type,bill_amount)
         self.days_stayed = days_payed
class LongStayGuest:
    def __init__(self, name, gender, room_type, bill_amount, days_payed):
        super().__init__(name, gender, room_type, bill_amount)
        self.days_payed = days_payed