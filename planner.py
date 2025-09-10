from timevalidation import (validate_input_amount, validate_input_time, current_time_to_time_object)
from datetime import time

select__starting_time = input("Select the starting time: format (HH:MM) ")
#select_ending_time = input("[Optional] Select the ending time. Press enter to skip this optional argument: format (HH:MM) ")
pomodoro_input = input("Select the number of activity blocks: format (positive integer) ")
text_input = input("Describe your activity: format (string) ")

def validate_time_object(time_object: object, time_increment: int) -> object:
    if time_object.minute >= 60-time_increment :
        carry_minutes = time_object.minute+time_increment-60
        add_hour = time_object.hour+1
        if add_hour > 23:
            new_time = time_object.replace(hour=0)
            time_object = new_time.replace(minute=carry_minutes)
        else:
            new_time = time_object.replace(hour=add_hour)
            time_object = new_time.replace(minute=carry_minutes)
    else:
        time_object = time_object.replace(minute=time_object.minute+time_increment)
    return time_object

starting_time = validate_input_time(select__starting_time)
start_from = current_time_to_time_object(starting_time)
input_amount = validate_input_amount(pomodoro_input)
#end_at = ""

def generate_pomodoro(start: str, amount: int = 1, activity_duration:int = 25, break_duration:int = 5) -> list[list]:
    '''Generate activity blocks and their break points
    Inputs are the starting time of the activity and the amount of blocks of activity
    Return a nested list'''
    if start:
        pomodoro = start
        break_point = validate_time_object(pomodoro, activity_duration)
        break_end = validate_time_object(break_point, break_duration)
        pomodoro_list = [[start, break_point, break_end]]
        pomodoro = break_point
        for i in range(0, amount):
            valid_pomodoro = validate_time_object(pomodoro, break_duration)
            break_point = validate_time_object(valid_pomodoro, activity_duration)
            break_end = validate_time_object(break_point, break_duration)
            pomodoro_list.append([valid_pomodoro, break_point, break_end])
            pomodoro = break_point
        return pomodoro_list
    # Case for handling an end time may be added. This would also require the user to input a ratio of activity time to break time


new_schedule = generate_pomodoro(start=start_from, amount=input_amount, activity_duration=25, break_duration=5)


def markdown_print(input_list: list[list], input_text:str = "Work Block", final_block:bool=False, starting_number:int=1):
    '''Print the nested list in a Markdown-friendly format'''
    formatted_text = input_text
    increment = starting_number
    text_out = ""
    if input_list:
        for index, entry in enumerate(input_list):
            if entry:
                pomorodo = entry[0]
                break_start = entry[1]
                break_end = entry[2]
                if index != len(input_list)-1:
                    format_entry = "{hour:02d}:{minute:02d}".format(hour=pomorodo.hour, minute=pomorodo.minute)
                    format_break = "{hour:02d}:{minute:02d}".format(hour=break_start.hour, minute=break_start.minute)
                    format_break_end = "{hour:02d}:{minute:02d}".format(hour=break_end.hour, minute=break_end.minute)
                    text_out += ">" + f"~{increment}~".center(35) + "\n"
                    text_out += f"- [ ] {format_entry} - {format_break} | {formatted_text} |\n"
                    text_out += ">" + f"~{increment}~\n".center(35) + "\n"
                    text_out += f"- [ ] {format_break} - {format_break_end} | BREAK |\n"
                elif final_block == True:
                    text_out += f">" + "~FINAL~".center(35)
                    text_out += f"- [ ]" + "DONE".center(25)
                else:
                    break
                increment += 1
    return text_out

def print_to_new_file(formatting_function):
    with open("newplan.md", "w") as file:
        file.write(formatting_function)

print_to_new_file(markdown_print(new_schedule, text_input, final_block=False, starting_number=4))