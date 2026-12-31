List comprehension in Python 
is a concise, 
single-line syntax for creating a new list from an existing iterable (like a list, string, or range).

Example : 
[expression for item in iterable if condition]

• Basic: [expression for item in iterable]

• Filter (if): [expression for item in iterable if condition]

• Multiple Filters (AND): [expression for item in iterable if cond1 if cond2]

• Conditional (if-else): [true_expr if condition else false_expr for item in iterable]

• Chained (if-elif-else): [expr1 if cond1 else expr2 if cond2 else expr3 for item in iterable]

if cond1:
    code1
elif cond2:
    code2
elif cond3:
    code3
else code4

code1 if cond1 else code2 if cond2 else cond3 if cond3 else code4
