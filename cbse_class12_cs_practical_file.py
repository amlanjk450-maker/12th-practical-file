"""
CBSE CLASS 12 COMPUTER SCIENCE (SUBJECT CODE: 083)
PRACTICAL FILE - 25 PROGRAMS (ORDERED FROM COMPLEX TO EASY)

Order:
Complex (Binary Updates, File Deletion, MySQL, Stack) -> Moderate (CSV, File Search/Filter) -> Easy (Basic Text File & Functions)
"""

import pickle
import os
import csv

# ==============================================================================
# PROGRAM 1 (COMPLEXITY: HIGH)
# Topic: Binary File Handling (Update using seek & tell)
# Question: Write a function update_marks(rno, new_marks) to update the marks
#           of a given student in 'student.dat' using seek() and tell().
# ==============================================================================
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


# ==============================================================================
# PROGRAM 2 (COMPLEXITY: HIGH)
# Topic: Binary File Handling (Delete using Temporary File)
# Question: Write a function delete_student(rno) to delete a student record by
#           Roll Number from 'student.dat' using a temporary file.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 3 (COMPLEXITY: HIGH)
# Topic: Python-MySQL Database Connectivity (Query & Fetch)
# Question: Write a Python program to fetch and display records of students from
#           the 'STUDENT' table whose Marks > 80 using cursor.fetchall().
# ==============================================================================
def fetch_mysql_records():
    code_text = """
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
print("RollNo\\tName\\tMarks")
print("-" * 25)
for row in records:
    print(f"{row[0]}\\t{row[1]}\\t{row[2]}")

con.close()
"""
    print(code_text)


# ==============================================================================
# PROGRAM 4 (COMPLEXITY: HIGH)
# Topic: Python-MySQL Database Connectivity (Insert Multiple Records)
# Question: Write a Python program to insert records into the 'STUDENT' table
#           in MySQL database using cursor.executemany().
# ==============================================================================
def insert_mysql_records():
    code_text = """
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
"""
    print(code_text)


# ==============================================================================
# PROGRAM 5 (COMPLEXITY: HIGH)
# Topic: Python-MySQL Database Connectivity (Connect & Create Table)
# Question: Write a Python script to connect to a MySQL database and create
#           a table 'STUDENT (RollNo INT PRIMARY KEY, Name VARCHAR(30), Marks FLOAT)'.
# ==============================================================================
def create_mysql_table():
    code_text = """
import mysql.connector

# Establishing connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="schooldb"
)
cur = con.cursor()

query = '''
CREATE TABLE IF NOT EXISTS STUDENT (
    RollNo INT PRIMARY KEY,
    Name VARCHAR(30),
    Marks FLOAT
)
'''
cur.execute(query)
print("Table STUDENT created successfully.")
con.close()
"""
    print(code_text)


# ==============================================================================
# PROGRAM 6 (COMPLEXITY: HIGH)
# Topic: Data Structures (Stack using List)
# Question: Write a program to implement Stack operations (push, pop, peek,
#           display) on a list using user-defined functions (without classes).
# ==============================================================================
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


# ==============================================================================
# PROGRAM 7 (COMPLEXITY: HIGH)
# Topic: Data Structures (Conditional Stack Operations)
# Question: Write functions push_div_5(numbers, stk) to push only numbers
#           divisible by 5 from a given list into a stack, and pop_all(stk) to pop
#           and display all elements until the stack is empty.
# ==============================================================================
def push_div_5(numbers, stk):
    for num in numbers:
        if num % 5 == 0:
            stk.append(num)

def pop_all(stk):
    print("Popping elements:")
    while len(stk) > 0:
        print("Popped:", stk.pop())
    print("Stack Underflow!")


# ==============================================================================
# PROGRAM 8 (COMPLEXITY: MEDIUM-HIGH)
# Topic: Binary File Handling (Conditional Search/Filter)
# Question: Write a function count_distinction() to count and display details
#           of students who scored Marks >= 75 from 'student.dat'.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 9 (COMPLEXITY: MEDIUM-HIGH)
# Topic: Binary File Handling (Search by Key)
# Question: Write a function search_student(rno) to search for a student's
#           record by Roll Number in 'student.dat'.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 10 (COMPLEXITY: MEDIUM)
# Topic: CSV File Handling (Search with Header Skip)
# Question: Write a function search_user(uid) to search for a user in 'user.csv'
#           and display their details.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 11 (COMPLEXITY: MEDIUM)
# Topic: CSV File Handling (Filter with Numerical Conversion)
# Question: Write a program to read 'item.csv' [ItemID, ItemName, Price]
#           and display all items having Price > 1000.
# ==============================================================================
def display_expensive_items(min_price=1000):
    f = open("item.csv", "r")
    reader = csv.reader(f)
    next(reader)
    print("Items with Price >", min_price)
    for row in reader:
        if float(row[2]) > min_price:
            print(f"ID: {row[0]}, Name: {row[1]}, Price: {row[2]}")
    f.close()


# ==============================================================================
# PROGRAM 12 (COMPLEXITY: MEDIUM)
# Topic: CSV File Handling (Writing with User Input)
# Question: Write a function create_user_csv() to write user records
#           [UserID, Username, Password] into 'user.csv' using csv.writer().
# ==============================================================================
def create_user_csv(records):
    f = open("user.csv", "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["UserID", "Username", "Password"])
    writer.writerows(records)
    f.close()
    print("user.csv created successfully.")


# ==============================================================================
# PROGRAM 13 (COMPLEXITY: MEDIUM)
# Topic: CSV File Handling (Read and Display)
# Question: Write a function read_user_csv() to read and display all user
#           records from 'user.csv' using csv.reader().
# ==============================================================================
def read_user_csv():
    f = open("user.csv", "r")
    reader = csv.reader(f)
    for row in reader:
        print(row)
    f.close()


# ==============================================================================
# PROGRAM 14 (COMPLEXITY: MEDIUM)
# Topic: Binary File Handling (Read with EOFError Handling)
# Question: Write a function read_student() to read and display all records
#           from 'student.dat' using pickle.load() with EOFError handling.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 15 (COMPLEXITY: MEDIUM)
# Topic: Binary File Handling (Serialization using pickle.dump)
# Question: Write a function write_student() to accept student records
#           [RollNo, Name, Marks] and write them to a binary file 'student.dat'
#           using pickle.dump().
# ==============================================================================
def write_student(records):
    f = open("student.dat", "wb")
    for rec in records:
        pickle.dump(rec, f)
    f.close()
    print("Records saved to student.dat.")


# ==============================================================================
# PROGRAM 16 (COMPLEXITY: MEDIUM)
# Topic: Text File Handling (Simultaneous File Read & Write / Copy Filter)
# Question: Write a function copy_lines(src, target) to copy all lines from
#           'source.txt' to 'target.txt' that do NOT begin with the letter 'A' or 'a'.
# ==============================================================================
def copy_lines(src_file, target_file):
    f1 = open(src_file, "r")
    f2 = open(target_file, "w")
    for line in f1:
        if line.strip() and line.strip()[0] not in ['A', 'a']:
            f2.write(line)
    f1.close()
    f2.close()
    print("Lines copied successfully.")


# ==============================================================================
# PROGRAM 17 (COMPLEXITY: MEDIUM)
# Topic: Text File Handling (Multi-criteria Character Classification)
# Question: Write a function count_types(filename) to count and display the
#           total number of uppercase letters, lowercase letters, vowels,
#           consonants, and digits in a text file.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 18 (COMPLEXITY: MEDIUM-LOW)
# Topic: Text File Handling (Negative String Indexing / Strip)
# Question: Write a function count_ending_vowel(filename) to read a text file
#           and count all lines ending with a vowel character.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 19 (COMPLEXITY: MEDIUM-LOW)
# Topic: Text File Handling (Line-by-Line Filtering with Prefix)
# Question: Write a function display_lines_t(filename) to read 'notes.txt'
#           and display only lines that begin with the letter 'T' or 't', and count them.
# ==============================================================================
def display_lines_t(filename):
    f = open(filename, "r")
    count = 0
    for line in f:
        if line.strip() and line.strip()[0] in ['T', 't']:
            print(line.strip())
            count += 1
    f.close()
    print("Total lines starting with T/t:", count)


# ==============================================================================
# PROGRAM 20 (COMPLEXITY: MEDIUM-LOW)
# Topic: Text File Handling (Punctuation Stripping & Length Check)
# Question: Write a function display_short_words(filename) to read a text file
#           and print all words that have fewer than 4 characters.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 21 (COMPLEXITY: LOW)
# Topic: Text File Handling (Tokenization and Word Count)
# Question: Write a function to count the total number of words and occurrences
#           of the word 'the' in a text file.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 22 (COMPLEXITY: LOW)
# Topic: Text File Handling (Basic Line Reading with Counter)
# Question: Write a program to read a text file 'notes.txt' and display its
#           content line by line along with line numbers.
# ==============================================================================
def read_with_line_numbers(filename):
    f = open(filename, "r")
    line_no = 1
    for line in f:
        print("Line", line_no, ":", line.strip())
        line_no += 1
    f.close()


# ==============================================================================
# PROGRAM 23 (COMPLEXITY: LOW)
# Topic: User-Defined Functions (Prime Number with Square Root Limit)
# Question: Write a user-defined function is_prime(n) that accepts an integer
#           and checks whether it is a prime number or not.
# ==============================================================================
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# ==============================================================================
# PROGRAM 24 (COMPLEXITY: LOW)
# Topic: User-Defined Functions (Fibonacci Sequence Loop)
# Question: Write a user-defined function fibonacci(n) to generate and display
#           the Fibonacci series up to n terms.
# ==============================================================================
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


# ==============================================================================
# PROGRAM 25 (COMPLEXITY: EASIEST)
# Topic: User-Defined Functions (Basic Iteration)
# Question: Write a Python program using a user-defined function factorial(n)
#           to calculate and return the factorial of a given number.
# ==============================================================================
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


# ==============================================================================
# EXECUTION TEST RUNNER (TESTING FROM COMPLEX TO EASY)
# ==============================================================================
if __name__ == "__main__":
    print("Executing all 25 programs rearranged in order (Complex -> Easy):\n")

    # Setup files for testing
    with open("notes.txt", "w") as f:
        f.write("The quick brown fox jumps over the lazy dog.\n")
        f.write("Python is an easy language.\n")
        f.write("This is a CBSE Class 12 file.\n")

    with open("source.txt", "w") as f:
        f.write("Apple is a fruit.\nBanana is yellow.\nAvocado is healthy.\nCherry is red.\n")

    # Initial data for binary file
    write_student([[1, "Rohit", 85.0], [2, "Sneha", 91.5], [3, "Vikas", 68.0]])
    create_user_csv([[101, "admin", "pass123"], [102, "student1", "stud@99"]])

    # Test Run
    print("\n--- 1. Update Marks in Binary File ---")
    update_marks(2, 95.0)

    print("\n--- 2. Delete Record from Binary File ---")
    delete_student(3)

    print("\n--- 3. MySQL Fetch Records Syntax ---")
    fetch_mysql_records()

    print("\n--- 4. MySQL Insert Records Syntax ---")
    insert_mysql_records()

    print("\n--- 5. MySQL Create Table Syntax ---")
    create_mysql_table()

    print("\n--- 6. Stack Implementation ---")
    stk = []
    push_element(stk, 10)
    push_element(stk, 20)
    display_stack(stk)
    print("Peek:", peek_element(stk))
    print("Popped:", pop_element(stk))

    print("\n--- 7. Push Divisible by 5 & Pop All ---")
    s5 = []
    push_div_5([12, 15, 22, 25, 30], s5)
    pop_all(s5)

    print("\n--- 8. Count Distinction in Binary File ---")
    count_distinction()

    print("\n--- 9. Search Student in Binary File ---")
    search_student(2)

    print("\n--- 10. Search User in CSV ---")
    search_user(101)

    print("\n--- 11. Filter Expensive Items from CSV ---")
    f_item = open("item.csv", "w", newline="")
    cw = csv.writer(f_item)
    cw.writerow(["ItemID", "ItemName", "Price"])
    cw.writerows([[1, "Mouse", 450], [2, "Monitor", 6500], [3, "Keyboard", 1200]])
    f_item.close()
    display_expensive_items(1000)

    print("\n--- 12. Create User CSV ---")
    create_user_csv([[103, "teacher", "teach#123"]])

    print("\n--- 13. Read User CSV ---")
    read_user_csv()

    print("\n--- 14. Read Binary File ---")
    read_student()

    print("\n--- 15. Write Binary File ---")
    write_student([[10, "Pooja", 89.0]])

    print("\n--- 16. Copy Lines Excluding 'A' ---")
    copy_lines("source.txt", "target.txt")

    print("\n--- 17. Count Types in Text File ---")
    count_types("notes.txt")

    print("\n--- 18. Count Ending Vowels ---")
    count_ending_vowel("notes.txt")

    print("\n--- 19. Display Lines Starting with T ---")
    display_lines_t("notes.txt")

    print("\n--- 20. Display Short Words ---")
    display_short_words("notes.txt")

    print("\n--- 21. Count Words & 'the' ---")
    count_words("notes.txt")

    print("\n--- 22. Read with Line Numbers ---")
    read_with_line_numbers("notes.txt")

    print("\n--- 23. Prime Check ---")
    print("Is 19 prime?:", is_prime(19))

    print("\n--- 24. Fibonacci Series ---")
    fibonacci(5)

    print("\n--- 25. Factorial ---")
    print("Factorial of 5:", factorial(5))

    print("\nSuccessfully executed all 25 rearranged programs!")
