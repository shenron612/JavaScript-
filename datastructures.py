# lists
fruits = ['apple', 'banana', 'mango']
print(fruits)
print(fruits[2])
# tuples
cars = ( 'Toyota', 'Audi', 'BMW')
print(cars)
print(cars[0])
# sets
employees = {'Joshua', 'Sammy', 'Kevin'}
print(employees)
if 'Sammy' in employees:
    print("Sammy")
if 'Kevin' in employees:
    print("Kevin")
if 'Elisha' in employees:
    print("Elisha")
else:
    print("Elisha not present")
# dictionary
patient = {
    'Name': 'Esther',
    'Age':21,
    'Gender': 'Female'
}
print(patient)
if 'Name' in patient:
    print(patient['Name'])