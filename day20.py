my_dict = {"Python": "coding" ,"CPU": "Hardware","Note" : "Oganizing"}
for man, value in my_dict.items():
    man_length = len (man)
    value_length = len(value)
    print(f"{man.upper():<10} | {value.capitalize():<12} | hello length :{man_length} | value length:{value_length}")
for i in range(len(my_dict)):
