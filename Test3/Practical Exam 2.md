# Practical Exam 2

**Module:** Scripting for Cybersecurity
**Duration:** 120 minutes
**Total:** 100 marks

---

## Instructions

1. Create a new folder named "Test2" in your GitHub repository.
2. Write one Python file for each question. Run each file and paste its output as comments at the end of that file. Your functions must be tested with the examples below the question.
3. Commit and push all python files to the "Test2" folder.
4. Partial marks are given for each question, so attempt everything. A function that crashes scores 0 for that question, so run your file often.
5. Open every file with `with` and `encoding="utf-8"`.
6. You may use your own lab notes and github repository. Other websites, AI tools and communication with others are not allowed.

---

## Files provided

| File            | Contents                                                            |
| --------------- | ------------------------------------------------------------------- |
| `blocklist.txt` | Blocked IP addresses, with comment lines and blank lines            |
| `staff.csv`     | Staff records with the header `id,name,email,department,last_login` |

---

## Section A:  (60 marks)

### Q1. `double_all(numbers)` (10 marks)

Return a new **list** in which every number in `numbers` is multiplied by 2. The original list must not be changed. 

```python
double_all([1, 2, 3])      # [2, 4, 6]
double_all([-5, 0, 10])    # [-10, 0, 20]
double_all([])             # []
```

### Q2. `unique_sorted(items)` (10 marks)

Return a new **list** that holds the items of `items` sorted in ascending order, with each value appearing only once.

```python
unique_sorted([3, 1, 3, 2, 1])      # [1, 2, 3]
unique_sorted(["b", "a", "b"])      # ['a', 'b']
unique_sorted([])                   # []
```

### Q3. `is_palindrome(text)` (10 marks)

Return `True` if `text` reads the same forwards and backwards, ignoring upper/lower case and spaces. Otherwise return `False`.

```python
is_palindrome("Level")              # True
is_palindrome("Never odd or even")  # True
is_palindrome("python")             # False
is_palindrome("")                   # True
```

### Q4. `invert_dict(d)` (10 marks)

Return a new **dict** in which the keys and values of `d` are swapped. You can assume that all the values are different.

```python
invert_dict({'a': 1, 'b': 2})                    # {1: 'a', 2: 'b'}
invert_dict({'admin': 'S001', 'guest': 'S002'})  # {'S001': 'admin', 'S002': 'guest'}
invert_dict({})                                  # {}
```

### Q5. `count_words(text)` (10 marks)

Return a **dict** that maps each word in `text` to the number of times it appears. Convert the text to lower case first, and split it on whitespace.

```python
count_words("The cat and the hat")
# {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}

count_words("")
# {}
```

### Q6. `two_sum(nums, target)` (10 marks)

You are given a list of integers `nums` and an integer `target`. Return a **list** of the indices (positions) of the two numbers that add up to `target`.

- You may assume that each input has **exactly one** solution.
- You may not use the same element twice.
- You can return the two indices in any order.

```python
two_sum([2, 7, 11, 15], 9)   # [0, 1]    because nums[0] + nums[1] = 2 + 7 = 9
two_sum([3, 2, 4], 6)        # [1, 2]    because 2 + 4 = 6; index 0 cannot be used twice
two_sum([3, 3], 6)           # [0, 1]
```

---

## Section B: (20 marks)

### Q7. `read_blocklist(path)` (10 marks)

Read the file and return a **set** of the IP addresses in it.

- Remove spaces and the newline from both ends of each line.
- Skip blank lines and lines starting with `#`.

```python
read_blocklist("blocklist.txt")
# {'203.0.113.45', '198.51.100.7', '185.220.101.4', '192.0.2.99'}
```

### Q8. `department_counts(path)` (10 marks)

Read the staff CSV file using the `csv` module, and return a **dict** that maps each department to the number of staff in it.

```python
department_counts("staff.csv")
# {'IT': 3, 'Finance': 2, 'HR': 1, 'Security': 2}
```

---

## Section C: regular expressions (20 marks)

Use the `re` module in both questions in this section.

### Q9. `find_ips(text)` (10 marks)

Return a **list** of every IPv4 address in `text`, in the order they appear. An IPv4 address is four groups of 1 to 3 digits separated by dots. You do not need to check that each number is at most 255.

```python
find_ips("Blocked 203.0.113.45 and 10.0.0.5, allowed 192.168.1.10.")
# ['203.0.113.45', '10.0.0.5', '192.168.1.10']

find_ips("no addresses here")
# []
```

### Q10. `to_iso_date(text)` (10 marks)

If the **whole** string is a date in the form `dd/mm/yyyy`, return it as `yyyy-mm-dd`. Otherwise return `None`. Use regex groups to pick out the day, month and year.

```python
to_iso_date("03/11/2026")   # '2026-11-03'
to_iso_date("2026-11-02")   # None
to_iso_date("3/11/2026")    # None
```
