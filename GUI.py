import tkinter as tk
from tkinter import filedialog
import pandas as pd
import datetime
def new_file():
    print("New file created")

def open_file():
    filepath = filedialog.askopenfilename(initialdir="/", title="Select file",
                                          filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
    if not filepath:
        return
    with open(filepath, "r") as file:
        file_content = file.read()
        df = pd.read_csv(filepath, delimiter=',', header=None, names=['symbol','date', 'value','open','high','low','close','volume'])
        df['date'] = pd.to_datetime(df['date'])
        print(df['date'])
        #df.set_index('date', inplace=True)
        tasks_by_year_month_week = {}

        # Loop through each task in the list
        for date in df['date']:
            # Parse the date of the task
            #print(task)
            #date = datetime.datetime.strptime(task, "%Y-%m-%d")

            # Calculate the week number of the task
            week_number = date.isocalendar()[1]
            year = date.year
            month = date.month
            # Add the task to the corresponding week in the dictionary
            if year not in tasks_by_year_month_week:
                tasks_by_year_month_week[year] = {}
            if month not in tasks_by_year_month_week[year]:
                tasks_by_year_month_week[year][month] = {}
            if week_number not in tasks_by_year_month_week[year][month]:
                tasks_by_year_month_week[year][month][week_number] = []
            tasks_by_year_month_week[year][month][week_number].append(date)

        for year, months in tasks_by_year_month_week.items():
            print(f"### {year}:")
            for month, weeks in months.items():
                print(f"#### Month {month}:")
                for week_number, tasks_in_week in weeks.items():
                    print(f"##### Week {week_number}:")
                    for task in tasks_in_week:
                        print(f"{task}")
                    print()
                print()
            print()
        #weekly_data = df.resample('W').mean()
        #print(weekly_data)
        #print(file_content)

def save_file():
    print("File saved")

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Menu Bar Example")

# Create the menu bar
menubar = tk.Menu(root)

# Create the "File" menu
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)

# Add the "File" menu to the menu bar
menubar.add_cascade(label="File", menu=file_menu)

# Create the "Help" menu
help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="About")

# Add the "Help" menu to the menu bar
menubar.add_cascade(label="Help", menu=help_menu)

# Set the menu bar for the root window
root.config(menu=menubar)

root.mainloop()