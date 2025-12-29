#import the datetime modul
import datetime
#defien a funtions to show the current date and time
def show_date_and_time():
    #get the current date and time
    current_datetime = datetime.datetime.now()
    # print wellcome massage for client 
    print(" Wellcome! This funtion show the current date and time.\n")
    #print the full date and time 
    print("Full date and time ")
    print(current_datetime)
    #print just the date 
    print("just the date!! ")
    print("Year:",current_datetime.year)
    print("Month:",current_datetime.month)
    print("Day  :",current_datetime.day)
    #print just the time
    print("Just the time !!!")
    print("Hour  :",current_datetime.hour)
    print("Minute:",current_datetime.minute)
    print("second:",current_datetime.second)
    #show a nicely formatted string of date and time
    formatted = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
    print(formatted)
    #goodbye message
    print("\n thank you for using the date and time funtion !!")
    #call the funtion to run date and time 
show_date_and_time()