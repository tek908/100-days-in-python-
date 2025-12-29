thislist = ["apple", "orange", "banana", "kiwi"]

# Remove all occurrences of "kiwi" safely
thislist = [x for x in thislist if x != "kiwi"]
# Print the modified list


print(thislist)
