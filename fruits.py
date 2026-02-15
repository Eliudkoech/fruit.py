# 1. Define the list
fruits = ["apple", "banana", "cherry"]

# 2. Add a new fruit to the list
fruits.append("orange")
# insert 'mango' at index 1
fruits.insert(0, "mango")  
print(fruits)


# 3. Sort them alphabetically
# fruits.sort()
fruits.pop(3)
# 4. Loop through and print
print("--- My Fruit List ---")
for fruit in fruits:
    if fruit == "banana":
        print(f"-> I found the {fruit}!")
    else:
        print(f"-> This is a {fruit}")
# 5. Output the total number of fruits        
total_fruits = len(fruits)

print(f"I have {total_fruits} fruits in my basket.")
# fruits.pop(3)
# append()	Add element at end
# insert()	Add element at specific index
# pop()	Remove element by index (default last)
# remove()	Remove element by value
# sort()	Sort elements ascending/descending