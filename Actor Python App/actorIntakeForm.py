import FreeSimpleGUI as sg
import dataFunctions

sg.set_options(font=('Helvetica', 10), background_color='#778BEB')

def read_input_values(values):
    first_name = values["FIRST_NAME"]
    last_name = values["LAST_NAME"]
    date_of_birth = values["DATE_OF_BIRTH"]
    height = values["HEIGHT"]
    weight = values["WEIGHT"]
    is_still_active = values["IS_STILL_ACTIVE"]
    could_create_actor = dataFunctions.try_to_create_actor(first_name, last_name, date_of_birth, height, weight, is_still_active)
    return could_create_actor

def create_layout():
    return [
        [sg.Text("First name"), sg.Input(key="FIRST_NAME")],
        [sg.Text("Last name"), sg.Input(key="LAST_NAME")],
        [sg.Text("Date of birth"), sg.Input(key="DATE_OF_BIRTH"), sg.CalendarButton("Select date", format='%Y/%m/%d')],
        [sg.Text("Height"), sg.Input(key="HEIGHT")],
        [sg.Text("Weight"), sg.Input(key="WEIGHT")],
        [sg.Text("Is still active?"), sg.Checkbox("Yes", key="IS_STILL_ACTIVE")],
        [sg.Cancel(), sg.Button("Save")]
    ]

def display_intake_form():
    actor_intake_layout = create_layout()
    actor_intake_window = sg.Window("New Actor Form", actor_intake_layout)
    was_save_successful = False

    while True:
        event, values = actor_intake_window.read()
        if event == sg.WIN_CLOSED or event == "Cancel":
            break
        elif event == "Save":
            was_save_successful = read_input_values(values)
            if was_save_successful:
                print("Actor saved")
                break
            else:
                print("Could not save actor, invalid input(s)")
    actor_intake_window.close()
    return was_save_successful
