import datetime

print("Hello! I am your Voice Assistant.")

command = input("Enter command (time/date/hello): ").lower()

if command == "time":
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print("Current Time:", current_time)

elif command == "date":
    current_date = datetime.datetime.now().strftime("%d-%m-%Y")
    print("Current Date:", current_date)

elif command == "hello":
    print("Hello! Nice to meet you.")

else:
    print("Sorry, command not recognized.")