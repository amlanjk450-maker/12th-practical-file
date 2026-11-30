# CBSE Class 12 Computer Science (Python - Code 083)
## Practical File: 25 Prescribed Syllabus Programs
**Arranged from Complex to Easy**

This repository contains the complete practical file for CBSE Class 12 Computer Science (Python), strictly following the NCERT / CBSE curriculum (Subject Code 083).

---

## Index of Practical Programs

| No. | Complexity | Category | Question Summary |
|:---:|:---:|:---|:---|
| 1 | High | Binary Files | Update student marks using `seek()` and `tell()`. |
| 2 | High | Binary Files | Delete a student record using a temporary file. |
| 3 | High | MySQL | Fetch and display filtered records using `fetchall()`. |
| 4 | High | MySQL | Parameterized batch insert using `executemany()`. |
| 5 | High | MySQL | Connect to MySQL database and create table `STUDENT`. |
| 6 | High | Data Structures | Full Stack operations (`push`, `pop`, `peek`, `display`) using a list. |
| 7 | High | Data Structures | Push numbers divisible by 5 to stack and pop until underflow. |
| 8 | Medium-High | Binary Files | Search and count records with Marks $\ge 75$ (`pickle.load`). |
| 9 | Medium-High | Binary Files | Search student by Roll Number in `student.dat`. |
| 10 | Medium | CSV Files | Search for a user by UserID in `user.csv` (skip header). |
| 11 | Medium | CSV Files | Filter and display items with Price > 1000 from `item.csv`. |
| 12 | Medium | CSV Files | Write records into `user.csv` using `csv.writer()`. |
| 13 | Medium | CSV Files | Read all records from `user.csv` using `csv.reader()`. |
| 14 | Medium | Binary Files | Read records from `student.dat` with `EOFError` handling. |
| 15 | Medium | Binary Files | Write student records into `student.dat` using `pickle.dump()`. |
| 16 | Medium | Text Files | Copy lines from `source.txt` to `target.txt` excluding starting letter 'A'. |
| 17 | Medium | Text Files | Count vowels, consonants, uppercase, lowercase, and digits. |
| 18 | Medium-Low | Text Files | Count lines ending with a vowel character. |
| 19 | Medium-Low | Text Files | Display lines starting with 'T' or 't' and display count. |
| 20 | Medium-Low | Text Files | Display words with character length less than 4. |
| 21 | Low | Text Files | Count total words and occurrences of the word "the". |
| 22 | Low | Text Files | Read a text file and print content line by line with line numbers. |
| 23 | Low | Functions | Check whether a number is prime using square root limit. |
| 24 | Low | Functions | Generate Fibonacci series up to $n$ terms. |
| 25 | Easiest | Functions | Calculate the factorial of a given number. |

---

## Questions & Solutions (Complex to Easy)

### Level 1: Complex

#### Program 1: Binary File Update using `seek()` and `tell()`
**Question:** Write a function `update_marks(rno, new_marks)` to update the marks of a given student in `student.dat` using `seek()` and `tell()`.

```python
import pickle

def update_marks(rno, new_marks):
    f = open("student.dat", "rb+")
    found = False
    while True:
        try:
            pos = f.tell()
            rec = pickle.load(f)
            if rec[0] == rno:
                rec[2] = new_marks
                f.seek(pos)
                pickle.dump(rec, f)
                found = True
                print("Marks updated successfully.")
                break
        except EOFError:
            break
    f.close()
    if not found:
        print("Record not found.")

# Driver Code
update_marks(2, 95.0)
```

---

#### Program 2: Delete Record from Binary File using Temporary File
**Question:** Write a function `delete_student(rno)` to delete a student record by Roll Number from `student.dat` using a temporary file.

```python
import pickle, os

def delete_student(rno):
    f1 = open("student.dat", "rb")
    f2 = open("temp.dat", "wb")
    deleted = False
    while True:
        try:
            rec = pickle.load(f1)
            if rec[0] == rno:
                deleted = True
            else:
                pickle.dump(rec, f2)
        except EOFError:
            break
    f1.close()
    f2.close()
    os.remove("student.dat")
    os.rename("temp.dat", "student.dat")
    if deleted:
        print("Record deleted successfully.")
    else:
        print("Record not found.")

# Driver Code
delete_student(3)
```

---

#### Program 3: Python-MySQL Query & Fetch
**Question:** Write a Python program to fetch and display records of students from the `STUDENT` table whose `Marks > 80` using `cursor.fetchall()`.

```python
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="schooldb"
)
cur = con.cursor()

query = "SELECT * FROM STUDENT WHERE Marks > 80"
cur.execute(query)

records = cur.fetchall()
print("RollNo\tName\tMarks")
print("-" * 25)
for row in records:
    print(f"{row[0]}\t{row[1]}\t{row[2]}")

con.close()
```

---

#### Program 4: Python-MySQL Parameterized Batch Insert
**Question:** Write a Python program to insert records into the `STUDENT` table in MySQL database using `cursor.executemany()`.

```python
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="schooldb"
)
cur = con.cursor()

query = "INSERT INTO STUDENT (RollNo, Name, Marks) VALUES (%s, %s, %s)"
records = [
    (1, "Aman", 88.5),
    (2, "Divya", 92.0),
    (3, "Karan", 74.0)
]

cur.executemany(query, records)
con.commit()
print(cur.rowcount, "record(s) inserted successfully.")
con.close()
```

---

#### Program 5: Python-MySQL Connect & Create Table
**Question:** Write a Python script to connect to a MySQL database and create a table `STUDENT (RollNo INT PRIMARY KEY, Name VARCHAR(30), Marks FLOAT)`.

```python
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="schooldb"
)
cur = con.cursor()

query = """
CREATE TABLE IF NOT EXISTS STUDENT (
    RollNo INT PRIMARY KEY,
    Name VARCHAR(30),
    Marks FLOAT
)
"""
cur.execute(query)
print("Table STUDENT created successfully.")
con.close()
```

---

#### Program 6: Stack Implementation using List (No Classes)
**Question:** Write a program to implement Stack operations (`push`, `pop`, `peek`, `display`) on a list using user-defined functions (strictly without using classes).

```python
def is_empty(stk):
    return len(stk) == 0

def push_element(stk, item):
    stk.append(item)
    print("Pushed:", item)

def pop_element(stk):
    if is_empty(stk):
        print("Stack Underflow! Stack is empty.")
        return None
    return stk.pop()

def peek_element(stk):
    if is_empty(stk):
        print("Stack is empty.")
        return None
    return stk[-1]

def display_stack(stk):
    if is_empty(stk):
        print("Stack is empty.")
        return
    print("Stack elements (Top to Bottom):")
    for i in range(len(stk) - 1, -1, -1):
        print(stk[i])

# Driver Code
my_stack = []
push_element(my_stack, 10)
push_element(my_stack, 20)
push_element(my_stack, 30)
display_stack(my_stack)
print("Peek:", peek_element(my_stack))
print("Popped:", pop_element(my_stack))
display_stack(my_stack)
```

---

#### Program 7: Conditional Stack Operations & Underflow
**Question:** Write functions `push_div_5(numbers, stk)` to push only numbers divisible by 5 from a given list into a stack, and `pop_all(stk)` to pop and display all elements until the stack is empty.

```python
def push_div_5(numbers, stk):
    for num in numbers:
        if num % 5 == 0:
            stk.append(num)

def pop_all(stk):
    print("Popping elements:")
    while len(stk) > 0:
        print("Popped:", stk.pop())
    print("Stack Underflow!")

# Driver Code
stk = []
nums = [12, 15, 22, 25, 30, 41, 50]
push_div_5(nums, stk)
print("Stack after push:", stk)
pop_all(stk)
```

---

### Level 2: Medium-High

#### Program 8: Binary File Filter by Condition
**Question:** Write a function `count_distinction()` to count and display details of students who scored Marks $\ge 75$ from `student.dat`.

```python
import pickle

def count_distinction():
    f = open("student.dat", "rb")
    count = 0
    print("Students with Marks >= 75:")
    while True:
        try:
            rec = pickle.load(f)
            if rec[2] >= 75:
                print(f"Roll: {rec[0]}, Name: {rec[1]}, Marks: {rec[2]}")
                count += 1
        except EOFError:
            break
    f.close()
    print("Total Distinction Count:", count)

# Driver Code
count_distinction()
```

---

#### Program 9: Search Record by Key in Binary File
**Question:** Write a function `search_student(rno)` to search for a student's record by Roll Number in `student.dat`.

```python
import pickle

def search_student(rno):
    f = open("student.dat", "rb")
    found = False
    while True:
        try:
            rec = pickle.load(f)
            if rec[0] == rno:
                print("Record Found:", rec)
                found = True
                break
        except EOFError:
            break
    f.close()
    if not found:
        print("Record not found.")

# Driver Code
roll = int(input("Enter Roll No to search: "))
search_student(roll)
```

---

### Level 3: Medium

#### Program 10: Search in CSV File (with Header Skip)
**Question:** Write a function `search_user(uid)` to search for a user in `user.csv` and display their details.

```python
import csv

def search_user(uid):
    f = open("user.csv", "r")
    reader = csv.reader(f)
    next(reader)  # Skip header
    found = False
    for row in reader:
        if row[0] == str(uid):
            print(f"User Found -> ID: {row[0]}, Name: {row[1]}, Pass: {row[2]}")
            found = True
            break
    f.close()
    if not found:
        print("User ID not found.")

# Driver Code
search_user(101)
```

---

#### Program 11: Numeric Filtering from CSV File
**Question:** Write a program to read `item.csv` `[ItemID, ItemName, Price]` and display all items having `Price > 1000`.

```python
import csv

def display_expensive_items(min_price=1000):
    f = open("item.csv", "r")
    reader = csv.reader(f)
    next(reader)
    print("Items with Price >", min_price)
    for row in reader:
        if float(row[2]) > min_price:
            print(f"ID: {row[0]}, Name: {row[1]}, Price: {row[2]}")
    f.close()

# Driver Code
display_expensive_items(1000)
```

---

#### Program 12: Create and Write into CSV File
**Question:** Write a function `create_user_csv()` to write user records `[UserID, Username, Password]` into `user.csv` using `csv.writer()`.

```python
import csv

def create_user_csv():
    f = open("user.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["UserID", "Username", "Password"])
    ans = 'y'
    while ans.lower() == 'y':
        uid = input("Enter User ID: ")
        uname = input("Enter Username: ")
        pwd = input("Enter Password: ")
        writer.writerow([uid, uname, pwd])
        ans = input("Add more users? (y/n): ")
    f.close()
    print("user.csv created successfully.")

# Driver Code
create_user_csv()
```

---

#### Program 13: Read Records from CSV File
**Question:** Write a function `read_user_csv()` to read and display all user records from `user.csv` using `csv.reader()`.

```python
import csv

def read_user_csv():
    f = open("user.csv", "r")
    reader = csv.reader(f)
    for row in reader:
        print(row)
    f.close()

# Driver Code
read_user_csv()
```

---

#### Program 14: Binary File Reading with `EOFError`
**Question:** Write a function `read_student()` to read and display all records from `student.dat` using `pickle.load()` with `EOFError` handling.

```python
import pickle

def read_student():
    f = open("student.dat", "rb")
    print(f"{'Roll No':<10}{'Name':<15}{'Marks':<10}")
    print("-" * 35)
    while True:
        try:
            rec = pickle.load(f)
            print(f"{rec[0]:<10}{rec[1]:<15}{rec[2]:<10}")
        except EOFError:
            break
    f.close()

# Driver Code
read_student()
```

---

#### Program 15: Binary File Writing with `pickle.dump()`
**Question:** Write a function `write_student()` to input student records `[RollNo, Name, Marks]` and write them to a binary file `student.dat` using `pickle.dump()`.

```python
import pickle

def write_student():
    f = open("student.dat", "wb")
    ans = 'y'
    while ans.lower() == 'y':
        rno = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        rec = [rno, name, marks]
        pickle.dump(rec, f)
        ans = input("Add more records? (y/n): ")
    f.close()
    print("Records saved to student.dat.")

# Driver Code
write_student()
```

---

#### Program 16: Copy Lines Between Files Excluding Starting Character
**Question:** Write a function `copy_lines(src, target)` to copy all lines from `source.txt` to `target.txt` that do NOT begin with the letter `'A'` or `'a'`.

```python
def copy_lines(src_file, target_file):
    f1 = open(src_file, "r")
    f2 = open(target_file, "w")
    for line in f1:
        if line.strip() and line.strip()[0] not in ['A', 'a']:
            f2.write(line)
    f1.close()
    f2.close()
    print("Lines copied successfully.")

# Driver Code
copy_lines("source.txt", "target.txt")
```

---

#### Program 17: Multi-category Character Counter in Text File
**Question:** Write a function `count_types(filename)` to count and display the total number of uppercase letters, lowercase letters, vowels, consonants, and digits in a text file.

```python
def count_types(filename):
    vowels = "aeiouAEIOU"
    u = l = v = c = d = 0
    f = open(filename, "r")
    text = f.read()
    for ch in text:
        if ch.isupper(): u += 1
        elif ch.islower(): l += 1
        if ch.isdigit(): d += 1
        if ch.isalpha():
            if ch in vowels: v += 1
            else: c += 1
    f.close()
    print("Uppercase Letters:", u)
    print("Lowercase Letters:", l)
    print("Vowels:", v)
    print("Consonants:", c)
    print("Digits:", d)

# Driver Code
count_types("notes.txt")
```

---

### Level 4: Medium-Low

#### Program 18: Count Lines Ending with a Vowel
**Question:** Write a function `count_ending_vowel(filename)` to read a text file and count all lines ending with a vowel character.

```python
def count_ending_vowel(filename):
    vowels = "aeiouAEIOU"
    count = 0
    f = open(filename, "r")
    for line in f:
        clean = line.strip()
        if clean and clean[-1] in vowels:
            count += 1
    f.close()
    print("Lines ending with a vowel:", count)

# Driver Code
count_ending_vowel("notes.txt")
```

---

#### Program 19: Display Lines Starting with Specified Letter
**Question:** Write a function `display_lines_t(filename)` to read `notes.txt` and display only lines that begin with the letter `'T'` or `'t'`, and count them.

```python
def display_lines_t(filename):
    f = open(filename, "r")
    count = 0
    for line in f:
        if line.strip() and line.strip()[0] in ['T', 't']:
            print(line.strip())
            count += 1
    f.close()
    print("Total lines starting with T/t:", count)

# Driver Code
display_lines_t("notes.txt")
```

---

#### Program 20: Filter Words by Length
**Question:** Write a function `display_short_words(filename)` to read a text file and print all words that have fewer than 4 characters.

```python
def display_short_words(filename):
    f = open(filename, "r")
    words = f.read().split()
    print("Words with length < 4:")
    for w in words:
        clean_word = w.strip(".,!?;:\"'")
        if len(clean_word) < 4:
            print(clean_word, end=" ")
    print()
    f.close()

# Driver Code
display_short_words("notes.txt")
```

---

### Level 5: Easy

#### Program 21: Count Words and Specific Substrings
**Question:** Write a function to count the total number of words and occurrences of the word `"the"` in a text file.

```python
def count_words(filename):
    f = open(filename, "r")
    text = f.read()
    words = text.split()
    total_words = len(words)
    the_count = 0
    for w in words:
        if w.lower() == "the":
            the_count += 1
    f.close()
    print("Total words:", total_words)
    print("Frequency of 'the':", the_count)

# Driver Code
count_words("notes.txt")
```

---

#### Program 22: Line-by-Line File Reading with Counter
**Question:** Write a program to read a text file `notes.txt` and display its content line by line along with line numbers.

```python
def read_with_line_numbers(filename):
    f = open(filename, "r")
    line_no = 1
    for line in f:
        print("Line", line_no, ":", line.strip())
        line_no += 1
    f.close()

# Driver Code
read_with_line_numbers("notes.txt")
```

---

#### Program 23: Prime Number Check
**Question:** Write a user-defined function `is_prime(n)` that accepts an integer and checks whether it is a prime number or not.

```python
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Driver Code
num = int(input("Enter a number: "))
if is_prime(num):
    print(num, "is a Prime Number.")
else:
    print(num, "is not a Prime Number.")
```

---

#### Program 24: Fibonacci Series Generator
**Question:** Write a user-defined function `fibonacci(n)` to generate and display the Fibonacci series up to $n$ terms.

```python
def fibonacci(n):
    a = 0
    b = 1
    print("Fibonacci Series:")
    for _ in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c
    print()

# Driver Code
terms = int(input("Enter number of terms: "))
fibonacci(terms)
```

---

#### Program 25: Factorial of a Number
**Question:** Write a Python program using a user-defined function `factorial(n)` to calculate and return the factorial of a given number.

```python
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

# Driver Code
num = int(input("Enter a number: "))
print("Factorial is:", factorial(num))
```
