# Dictionary of students (id -> details)
student_data = {"id1": {"name": "Alice", "age": 20, "major": "Computer Science"},
                "id2": {"name": "Bob", "age": 22, "major": "Mathematics"},
                "id3": {"name": "Alice", "age": 20, "major": "Computer Science"},
                "id4": {"name": "Charlie", "age": 21, "major": "Physics"},
                }

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["age"], details["major"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key) # appending the unique details into list
        result[student_id] = details

# print output line by line 
for k,v in result.items():
    print(k, ":", v)

