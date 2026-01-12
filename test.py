import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
import tkinter.messagebox as messagebox
from pymongo import MongoClient
import glob
import pyodbc
import pandas as pd
import datetime
client = MongoClient('mongodb://localhost:27017/')

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Portfolio Analysis")
        self.geometry("1000x700")
        database_frame = tk.Frame(self)
        database_frame.grid(row=0, column=0, padx=50, pady=10, sticky="nsew")
        database_label = tk.Label(database_frame,text="Browse to Database:")
        database_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")  # Increase bottom padding

        browse_database_button = tk.Button(database_frame,text="Browse", bg="darkblue",    # Background color
    fg="white",        # Text color
    width=20,          # Width in character units
    height=2 , command=self.browse_database)
        browse_database_button.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        benchmark_frame = tk.Frame(self)
        benchmark_frame.grid(row=0, column=1, padx=50, pady=10, sticky="nsew")

        benchmark_label = tk.Label(benchmark_frame,text="Browse to Index:")
        benchmark_label.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        browse_benchmark_button = tk.Button(benchmark_frame, text="Browse", bg="darkblue",    # Background color
    fg="white",        # Text color
    width=20,          # Width in character units
    height=2 ,
                                            command=self.browse_benchmark)
        browse_benchmark_button.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        # Data Selection
        data_frame = tk.LabelFrame(self, text="Data Types")
        data_frame.grid(row=1, column=0, padx=50, pady=10, sticky="nsew")


        """data_types_label = tk.Label(data_frame, text="Data Types")
        data_types_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")"""

        self.close_var = tk.BooleanVar(value=False)
        close_checkbox = tk.Checkbutton(data_frame, text="Close", variable=self.close_var)
        close_checkbox.grid(row=2, column=0, padx=5, pady=5, sticky="w")

        self.avg_price_var = tk.BooleanVar(value=False)
        avg_price_checkbox = tk.Checkbutton(data_frame, text="AveragePrice", variable=self.avg_price_var)
        avg_price_checkbox.grid(row=3, column=0, padx=5, pady=5, sticky="w")

        self.close_x_vol_var = tk.BooleanVar(value=False)
        close_x_vol_checkbox = tk.Checkbutton(data_frame, text="Close(x)Volume", variable=self.close_x_vol_var)
        close_x_vol_checkbox.grid(row=4, column=0, padx=5, pady=5, sticky="w")

        # Benchmark Index

        # Risk Free Rate
        riskfree_frame = tk.Frame(self)
        riskfree_frame.grid(row=0, column=2, padx=50, pady=10, sticky="nsew")

        riskfree_label = tk.Label(riskfree_frame, text="Enter Rate e.g., 3.4%")
        riskfree_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.riskfree_rate_entry = tk.Entry(riskfree_frame)
        self.riskfree_rate_entry.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        # Timeframes
        timeframe_frame = tk.LabelFrame(self, text="Timeframes")
        timeframe_frame.grid(row=1, column=1, padx=50, pady=10, sticky="nsew")

        self.daily_var = tk.BooleanVar(value=False)
        daily_checkbox = tk.Checkbutton(timeframe_frame, text="Daily", variable=self.daily_var)
        daily_checkbox.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.weekly_var = tk.BooleanVar(value=False)
        weekly_checkbox = tk.Checkbutton(timeframe_frame, text="Weekly", variable=self.weekly_var)
        weekly_checkbox.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.biweekly_var = tk.BooleanVar(value=False)
        biweekly_checkbox = tk.Checkbutton(timeframe_frame, text="Biweekly", variable=self.biweekly_var)
        biweekly_checkbox.grid(row=2, column=0, padx=5, pady=5, sticky="w")

        self.monthly_var = tk.BooleanVar(value=False)
        monthly_checkbox = tk.Checkbutton(timeframe_frame, text="Monthly", variable=self.monthly_var)
        monthly_checkbox.grid(row=3, column=0, padx=5, pady=5, sticky="w")

        self.quarterly_var = tk.BooleanVar(value=False)
        quarterly_checkbox = tk.Checkbutton(timeframe_frame, text="Quarterly", variable=self.quarterly_var)
        quarterly_checkbox.grid(row=4, column=0, padx=5, pady=5, sticky="w")

        self.semiannual_var = tk.BooleanVar(value=False)
        semiannual_checkbox = tk.Checkbutton(timeframe_frame, text="Semiannual", variable=self.semiannual_var)
        semiannual_checkbox.grid(row=5, column=0, padx=5, pady=5, sticky="w")

        # Returns
        returns_frame = tk.LabelFrame(self, text="Returns")
        returns_frame.grid(row=1, column=2, padx=50, pady=10, sticky="nsew")

        self.returns_var = tk.BooleanVar(value=False)
        returns_checkbox = tk.Checkbutton(returns_frame, text="Returns", variable=self.returns_var)
        returns_checkbox.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.log_returns_var = tk.BooleanVar(value=False)
        log_returns_checkbox = tk.Checkbutton(returns_frame, text="Log Returns", variable=self.log_returns_var)
        log_returns_checkbox.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        # Algorithms
        algorithms_frame = tk.LabelFrame(self, text="Algorithms")
        algorithms_frame.grid(row=2, column=2, padx=50, pady=10, sticky="nsew")

        self.algor1 = tk.BooleanVar(value=False)
        daily_checkbox = tk.Checkbutton(algorithms_frame, text="Algorithm 1", variable=self.daily_var)
        daily_checkbox.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.algor2 = tk.BooleanVar(value=False)
        weekly_checkbox = tk.Checkbutton(algorithms_frame, text="Algorithm 2", variable=self.weekly_var)
        weekly_checkbox.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.biweekly_var = tk.BooleanVar(value=False)
        biweekly_checkbox = tk.Checkbutton(algorithms_frame, text="Algorithm 3", variable=self.biweekly_var)
        biweekly_checkbox.grid(row=2, column=0, padx=5, pady=5, sticky="w")

        self.monthly_var = tk.BooleanVar(value=False)
        monthly_checkbox = tk.Checkbutton(algorithms_frame, text="Algorithm 4", variable=self.monthly_var)
        monthly_checkbox.grid(row=3, column=0, padx=5, pady=5, sticky="w")
        # Add a button or a combobox to select algorithms here

        # Report Format
        report_frame = tk.LabelFrame(self, text="Report Format")
        report_frame.grid(row=3, column=0, columnspan=3, padx=50, pady=10, sticky="nsew")

        self.excel_report_var = tk.BooleanVar(value=False)
        excel_report_checkbox = tk.Checkbutton(report_frame, text="Excel Report", variable=self.excel_report_var)
        excel_report_checkbox.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.html_report_var = tk.BooleanVar(value=False)
        html_report_checkbox = tk.Checkbutton(report_frame, text="HTML Report", variable=self.html_report_var)
        html_report_checkbox.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        browse_report_button = tk.Button(report_frame, text="Browse Report Location", command=self.browse_report)
        browse_report_button.grid(row=2, column=0, padx=5, pady=5, sticky="w")

        # Progress Bar
        self.progress_bar = ttk.Progressbar(self, orient="horizontal", length=300, mode="determinate")
        self.progress_bar.grid(row=4, column=0, columnspan=3, padx=50, pady=5, sticky="ew")

        # Start/Run Button
        start_button = tk.Button(self, text="Start/Run Scan", command=self.start_scan)
        start_button.grid(row=5, column=0, columnspan=3, padx=50, pady=5, sticky="ew")

    def browse_database(self):
        server = r'HSU\SQLEX'
        database = 'movingstock'
        #username = 'hsu zarni Maung'
        driver_name = 'SQL SERVER'
        #password = ''
        connection_string = f"""DRIVER={{{driver_name}}};
        SERVER={server};DATABASE={database};Trust_Connection=yes;"""
        conn = pyodbc.connect(connection_string)
        print(conn)
        cursor = conn.cursor()
        folder_path = filedialog.askdirectory()
        for file_path in glob.glob(folder_path + "/*.txt"):
            """with open(file_path, 'r') as file:
                file_content = file.read()
                print(f"File: {file_path}\nContent: {file_content}\n")"""
            df = pd.read_csv(file_path, delimiter=',', header=None,
                                 names=['symbol', 'date', 'value', 'open', 'high', 'low', 'close', 'volume'])
            print(file_path)
            for index, df_row in df.iterrows():
                print(df_row)
                cursor.execute("INSERT INTO dbo.stock (Symbol, Date, Value, [Open], High, Low, [Close]) VALUES (?, ?, ?, ?, ?, ?, ?)",
                               ( df_row['symbol'], pd.to_datetime(df_row['date']), float(df_row['value']), float(df_row['open']), float(df_row['high']), float(df_row['low']), float(df_row['close'])))
                conn.commit()
        cursor.close()
        conn.close()
        """ file_path = filedialog.askopenfilename(
            initialdir="/", title="Select Database File", filetypes=(("CSV files", "*.csv"), ("all files", "*.*"))
        )
        if file_path:
            print("Database File:", file_path)"""

    def browse_benchmark(self):
        file_path = filedialog.askopenfilename(
            initialdir="/", title="Select Benchmark File", filetypes=(("CSV files", "*.csv"), ("all files", "*.*"))
        )
        if file_path:
            print("Benchmark File:", file_path)

    def browse_report(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=(("Excel files", "*.xlsx"), ("all files", "*.*"))
        )
        if file_path:
            print("Report Location:", file_path)

    def start_scan(self):
        # Check if all necessary information is provided
        if not self.riskfree_rate_entry.get():
            messagebox.showerror("Error", "Please enter the Risk Free Rate.")
            return

        # Get selected options
        selected_data_types = [
            "Close" if self.close_var.get() else "",
            "AveragePrice" if self.avg_price_var.get() else "",
            "Close(x)Volume" if self.close_x_vol_var.get() else "",
        ]
        selected_data_types = [dt for dt in selected_data_types if dt]

        selected_timeframes = [
            "Daily" if self.daily_var.get() else "",
            "Weekly" if self.weekly_var.get() else "",
            "Biweekly" if self.biweekly_var.get() else "",
            "Monthly" if self.monthly_var.get() else "",
            "Quarterly" if self.quarterly_var.get() else "",
            "Semiannual" if self.semiannual_var.get() else "",
        ]
        selected_timeframes = [tf for tf in selected_timeframes if tf]

        selected_returns = [
            "Returns" if self.returns_var.get() else "",
            "Log Returns" if self.log_returns_var.get() else "",
        ]
        selected_returns = [ret for ret in selected_returns if ret]

        selected_report_format = "Excel Report" if self.excel_report_var.get() else "HTML Report"

        # Perform your analysis here using the selected options

        print("Selected Data Types:", selected_data_types)
        print("Selected Timeframes:", selected_timeframes)
        print("Selected Returns:", selected_returns)
        print("Selected Report Format:", selected_report_format)

        # Simulate progress
        for i in range(101):
            self.progress_bar["value"] = i
            self.update_idletasks()
            #time.sleep(0.01)

        messagebox.showinfo("Analysis Complete", "Portfolio analysis completed successfully!")

if __name__ == "__main__":
    app = App()
    app.mainloop()