'''
Input: List → Tuples (Rows)
Output: 
1. Total rows / [rws]
2. Unique rows [rws - total_d]
3. Duplicate occurances [dp_rws]
4. Unique duplicate pattern []
'''
r = [
    ("Rahul", "20", "Ranchi"),
    ("Priya", "21", "Delhi"),
    ("Aman", "19", "Kolkata"),
    ("Rahul", "20", "Ranchi"),
    ("Sneha", "22", "Mumbai"),
    ("Priya", "21", "Delhi"),
    ("Karan", "20", "Pune"),
    ("Rahul", "20", "Ranchi"),
    ("Sneha", "22", "Mumbai"),
    ("Rohan", "23", "Bangalore"),
    ("Karan", "20", "Pune"),
    ("Aman", "19", "Kolkata"),
    ("Meera", "21", "Chennai"),
     ]


def detect_duplicates(rows):
    dp_rws = 0
    d_freq = dict()
    d_unique = set()
    rws = len(rows)
    for i in rows:
        if i in d_freq:
            d_freq[i]+=1
            dp_rws+=1
            d_unique.add(i)
        else:
            d_freq[i] = 1
    print("----DATA HEALTH----")
    print("TOTAL ROWS: ",rws)
    print("UNIQUE ROWS: ",rws-dp_rws)
    print("DUPLICATE OCCURANCES: ",dp_rws)
    print("UNIQUE DUPLICATE PATTERN: ",len(d_unique))

detect_duplicates(r)