# Python Challenge 13: Sets and Set Operations

course_a = {"Python", "SQL", "HTML", "CSS"}
course_b = {"SQL", "JavaScript", "CSS", "PHP"}

# Union: All unique subjects
print("All Subjects:", course_a.union(course_b))

# Intersection: Common subjects
print("Common Subjects:", course_a.intersection(course_b))

# Difference: Only Course A
print("Only Course A:", course_a.difference(course_b))

# Difference: Only Course B
print("Only Course B:", course_b.difference(course_a))

# Total unique subjects
print("Total Unique Subjects:", len(course_a.union(course_b)))
