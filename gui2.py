from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import tkinter as tk

# Function to open a file dialog
def browse_file():
    global filename
    filename = filedialog.askopenfilename(
        initialdir="/",
        title="Select a File",
        filetypes=(("all files", "*.*"), ("text files", "*.txt"))
    )
    file_path_label.config(text=filename)

# Function to open a file dialog for report location
def browse_report_location():
    global report_filename
    report_filename = filedialog.askopenfilename(
        initialdir="/",
        title="Select a Report Location",
        filetypes=(("all files", "*.*"), ("text files", "*.txt"))
    )
    report_location_label.config(text=report_filename)

# Create the main window
window = tk.Tk()
window.title("Portfolio Analyzer")
window.geometry("800x600")

# Create a frame for the top section
top_frame = Frame(window)
top_frame.pack(pady=20)

# Create labels for the top section
browse_database_label = Label(top_frame, text="Browse to Database:", font=("Arial", 12))
browse_database_label.pack(side=LEFT)

browse_database_button = Button(top_frame, text="Browse", command=browse_file)
browse_database_button.pack(side=LEFT, padx=10)

benchmark_index_label = Label(top_frame, text="Benchmark Index:", font=("Arial", 12))
benchmark_index_label.pack(side=LEFT, padx=20)

benchmark_index_button = Button(top_frame, text="Browse", command=browse_file)
benchmark_index_button.pack(side=LEFT, padx=10)

# Create a frame for the left section
left_frame = Frame(window)
left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=20, pady=20)

# Create labels for the left section
data_types_label = Label(left_frame, text="Data Types", font=("Arial", 12, "bold"))
data_types_label.pack(pady=10)

close_checkbox = Checkbutton(left_frame, text="Close")
close_checkbox.pack()

average_price_checkbox = Checkbutton(left_frame, text="AveragePrice")
average_price_checkbox.pack()

close_volume_checkbox = Checkbutton(left_frame, text="Close(x)Volume")
close_volume_checkbox.pack()

# Create a frame for the center section
center_frame = Frame(window)
center_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=20, pady=20)

# Create labels for the center section
timeframes_label = Label(center_frame, text="Timeframes", font=("Arial", 12, "bold"))
timeframes_label.pack(pady=10)

daily_checkbox = Checkbutton(center_frame, text="Daily")
daily_checkbox.pack()

weekly_checkbox = Checkbutton(center_frame, text="Weekly")
weekly_checkbox.pack()

biweekly_checkbox = Checkbutton(center_frame, text="Biweekly")
biweekly_checkbox.pack()

monthly_checkbox = Checkbutton(center_frame, text="Monthly")
monthly_checkbox.pack()

quarterly_checkbox = Checkbutton(center_frame, text="Quarterly")
quarterly_checkbox.pack()

semiannual_checkbox = Checkbutton(center_frame, text="Semiannual")
semiannual_checkbox.pack()

# Create a frame for the right section
right_frame = Frame(window)
right_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=20, pady=20)

# Create labels for the right section
risk_free_rate_label = Label(right_frame, text="RiskFreeRate:", font=("Arial", 12, "bold"))
risk_free_rate_label.pack(pady=10)

risk_free_rate_entry = Entry(right_frame)
risk_free_rate_entry.pack()

returns_label = Label(right_frame, text="Returns", font=("Arial", 12, "bold"))
returns_label.pack(pady=10)

returns_checkbox = Checkbutton(right_frame, text="Returns")
returns_checkbox.pack()

log_returns_checkbox = Checkbutton(right_frame, text="Log Returns")
log_returns_checkbox.pack()

# Create a frame for the bottom section
bottom_frame = Frame(window)
bottom_frame.pack(pady=20)

# Create labels for the bottom section
report_format_label = Label(bottom_frame, text="Report Format", font=("Arial", 12, "bold"))
report_format_label.pack(pady=10)

excel_report_checkbox = Checkbutton(bottom_frame, text="Excel Report")
excel_report_checkbox.pack()

html_report_checkbox = Checkbutton(bottom_frame, text="HTML Report")
html_report_checkbox.pack()

browse_report_location_button = Button(bottom_frame, text="Browse Report Location", command=browse_report_location)
browse_report_location_button.pack(pady=10)

file_path_label = Label(bottom_frame, text="")
file_path_label.pack()

report_location_label = Label(bottom_frame, text="")
report_location_label.pack()

# Create a frame for the algorithms section


# Create a button to start the analysis
start_button = Button(window, text="Start/Run Scan", width=20, command=lambda: print("Start Analysis!"))
start_button.pack(pady=20)

# Run the main loop
window.mainloop()