# Set
# 1.Write a Python program to find the maximum and minimum values in a set.
numbers = {12, 45, 3, 22, 67, 1, 89}

print("Set:", numbers)
print("Maximum value:", max(numbers))
print("Minimum value:", min(numbers))
# 2.Write a Python program to check if a given value is present in a set or not.
my_set = {1, 2, 3, 4, 5}
value = 3

if value in my_set:
    print(f"{value} is present in the set.")
else:
    print(f"{value} is not present in the set.")

# 3.Write a Python program to check if two given sets have no elements in common.
set1 = {1, 2, 3}
set2 = {4, 5, 6}

if set1.isdisjoint(set2):
    print("The sets have no elements in common.")
else:
    print("The sets have common elements.")
# 4.Write a Python program to find all the unique words and count the frequency of occurrence from a given list of strings. Use Python set data type.
words_list = ["apple", "banana", "apple", "orange", "banana", "apple"]

unique_words = set(words_list)
print("Unique words:", unique_words)

# Count frequency
frequency = {word: words_list.count(word) for word in unique_words}
print("Word frequency:", frequency)
# 5.Given two sets of numbers, write a Python program to find the missing numbers in the second set as compared to the first and vice versa. Use the Python set.
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

missing_in_set2 = set1 - set2
missing_in_set1 = set2 - set1

print("Numbers in set1 but not in set2:", missing_in_set2)
print("Numbers in set2 but not in set1:", missing_in_set1)
# Dictionary
employees = {
    101: {"name": "Alice", "department": "HR", "salary": 50000},
    102: {"name": "Bob", "department": "IT", "salary": 60000},
    103: {"name": "Charlie", "department": "HR", "salary": 52000},
    104: {"name": "David", "department": "Finance", "salary": 55000},
    105: {"name": "Eve", "department": "IT", "salary": 62000}
}
dept_employees = {}

for emp_id, emp_info in employees.items():
    dept = emp_info["department"]
    if dept not in dept_employees:
        dept_employees[dept] = []
    dept_employees[dept].append({"name": emp_info["name"], "salary": emp_info["salary"]})

print("Employees grouped by department:")
for dept, emp_list in dept_employees.items():
    print(dept, ":", emp_list)