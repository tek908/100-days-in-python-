#how to run py with cmd
#save file as .py
#go to cmd 
#navigate to directory w/ your file : cd C\Users\codingbasic\Desktop
#invoke python interpreter + script:python day39.py

import requests  # Import the requests module

url = "https://www.youtube.com/post1"  # API endpoint

response = requests.get(url)  # Send GET request

if response.status_code == 200:  # Check if request was successful
    data = response.json()  # Convert response to JSON
    print(data[0])  # Print the first item
else:
    print("Error:", response.status_code)  # Show error code if failed
