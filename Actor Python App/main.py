import FreeSimpleGUI as sg
import dataFunctions
import actorIntakeForm

sg.set_options(font=('Helvetica', 10), background_color='#778BEB')

table_headings = [
    "First name", "Last name", "Date of birth", "Height", "Weight", "Is still active?"
]
table_data = dataFunctions.convert_actors_to_table_data()

def press_add_actor_button(actors_window):
    was_save_successful = actorIntakeForm.display_intake_form()
    if was_save_successful:
        table_data = dataFunctions.convert_actors_to_table_data()
        actors_window["ACTORS_TABLE"].update(values=table_data)      

actors_window_layout = [
    [sg.Text("All Actor Data"), sg.Button("Add new actor")],
    [sg.Table(headings=table_headings, values=table_data, key="ACTORS_TABLE")]    
]

actors_window = sg.Window("Actors List", actors_window_layout)

while True:
    event, values = actors_window.read()
    if event == sg.WIN_CLOSED:
        break
    elif event == "Add new actor":
        press_add_actor_button(actors_window)
actors_window.close()

