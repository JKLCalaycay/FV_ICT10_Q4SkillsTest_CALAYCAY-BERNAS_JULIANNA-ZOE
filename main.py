from pyscript import display, document # type: ignore
import numpy as np
import matplotlib.pyplot as plt


absence_data = np.array([0, 0, 0, 0, 0])
days_labels = np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])

# This def generates the graph
def generate_graph():
    # This code will clear previous output to avoid any duplicates
    document.getElementById('output').innerHTML = ""
    
    # This code displays the line graph based on what the user has inputted. 
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(days_labels, absence_data, marker='o', linestyle='-', color='#F7A5A5', )
    
    # Format
    ax.set_title("Weekly Attendance")
    ax.set_ylabel("Number of Absences")
    ax.grid(True, linestyle='--', alpha=1)
    
    display(fig, target='output')


def update_attendance(e):
    # This gets the values from the HTML elements
    day_index = int(document.getElementById('day-select').value)
    count_raw = document.getElementById('absence-count').value

    # Ensures that the user inputs a number
    if count_raw.isdigit():
        count = int(count_raw)
        
        absence_data[day_index] = count
        
        generate_graph()
    else:
        # This message will appear to avoid any errors
        print("Please enter a valid number of absences.")

generate_graph()

