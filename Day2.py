-------------------------------------------------------------
students = ["Harsh", "Aman", "Riya", "Harsh"]
print("Student List:", students)
print("First Student :", students[0])
print("Last Student:", students[-1])
students[1] = "Rahul"
print("Updated List: ", students)
print("Total Students:", len(students))
print("Duplicate Name :", students[0], students[3])

Output - 
Student List: ['Harsh', 'Aman', 'Riya', 'Harsh']
First Student : Harsh
Last Student: Harsh
Updated List: ['Harsh', 'Rahul', 'Riya', 'Harsh']
Total Students: 4
Duplicate Name : Harsh Harsh
---------------------------------------------------------------
students = ["Harsh", "Rahul", "Riya"]
for i in range(len(students)):
    print(students[i])

Output - 
Harsh
Rahul
Riya
----------------------------------------------------------------
numbers = [1, 2, 3, 4]
[print(x * 2) for x in numbers]

Output - 
2
4
6
8
-----------------------------------------------------------------
marks = [78, 45, 90, 60, 55]
marks.sort()
print(marks)

Output - [45, 55, 60, 78, 90]
------------------------------------------------------------------
numbers = [10, 20, 30, 40]
new_numbers = numbers.copy()
print("Original List:", numbers)
print("Copied List:", new_numbers)

Output - 
Original List: [10, 20, 30, 40]
Copied List: [10, 20, 30, 40]
-------------------------------------------------------------------
list1 = ["abc", "def", "ghi"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)

Output - ['abc', 'def', 'ghi', 1, 2, 3]
--------------------------------------------------------------------
fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)

Output - ['apple', 'banana', 'mango']
--------------------------------------------------------------------
numbers = [10, 20, 10, 30]
print(numbers.count(10))

Output - 2
---------------------------------------------------------------------
list1 = [1, 2]
list2 = [3, 4]
list1.extend(list2)
print(list1)

Output - [1, 2, 3, 4]
----------------------------------------------------------------------
fruits = ["apple", "mango"]
fruits.insert(1, "banana")
print(fruits)

Output - ['apple', 'banana', 'mango']
-----------------------------------------------------------------------
numbers = [1, 2, 3, 4]
numbers.reverse()
print(numbers)

Output  - 4, 3, 2, 1]
-----------------------------------------------------------------------
data = ("Harsh", 21, 85.5, True)
print(data)

Output - ('Harsh', 21, 85.5, True)
------------------------------------------------------------------------
names = ("Rahul", "Bunny", "Ravi")
print(names[-1])
print(names[-2])

Output - 
Ravi
Bunny
-------------------------------------------------------------------------
fruit = ("apple", "banana")
x = list(fruit)
x.append("mango")
fruit = tuple(x)
print(fruit)

Output - ('apple', 'banana', 'mango')
--------------------------------------------------------------------------
students = ("Harsh", "Rahul", "Riya")
(s1, s2, s3) = students
print(s1)
print(s2)
print(s3)

Output - 
Harsh
Rahul
Riya
---------------------------------------------------------------------------
fruits = ("apple", "banana", "mango")
for i in range(len(fruits)):
    print(fruits[i])

Output - 
apple
banana
mango
---------------------------------------------------------------------------
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

Output - ('a', 'b', 'c', 1, 2, 3)
--------------------------------------------------------------------------
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))

Output - 3
--------------------------------------------------------------------------
students = ("Harsh", "Rahul", "Riya")
print(students.index("Riya"))

Output - 2
