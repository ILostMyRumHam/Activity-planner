from datetime import time

def current_time_to_time_object(input_time: str) -> object:
    '''Input is the current time as a string formatted as HH:MM
    Return a time object from the datetime library
    '''
    try:
        splitter = input_time.split(":")
    except AttributeError:
        print("Incorrect time format")
        return
    time_out = time(hour=int(splitter[0]), minute=int(splitter[1]))
    return time_out

def validate_input_time(time_input):
    '''Some input validation. Incomplete'''
    try:
        colon_index = time_input.index(":")
    except ValueError:
        print("Incorrect time format")
        return
    check_hours = int(time_input[0:colon_index]) if time_input[0:colon_index].isdigit() else 0
    check_minutes = int(time_input[colon_index+1:]) if time_input[colon_index+1:].isdigit() else 0
    hours = check_hours if check_hours < 24 and check_hours >= 0 else 23
    minutes = check_minutes if check_minutes < 60 and check_minutes >= 0 else 59
    starting_time = time_input if time_input == "{hour:02d}:{minute:02d}".format(hour=hours, minute=minutes) else "00:00"
    return starting_time

def validate_input_amount(amount_input):
    '''Some input number validation.'''
    running = True
    while(running):
        if amount_input.isdigit():
            running = False
            return int(amount_input)
        else:
            amount_input = input("Try again: ")