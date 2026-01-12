import tkinter as tk

class MyApp:
    def __init__(self, root):
        # Create a frame to contain the label and button
        frame = tk.Frame(root)
        frame.grid(row=0, column=0, sticky="w")

        # Label inside the frame
        database_label = tk.Label(frame, text="Browse to Database:")
        database_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        # Spacer inside the frame for spacing
        spacer = tk.Label(frame, text="")
        spacer.grid(row=1, column=0, pady=1)  # Adjust pady for spacing

        # Button inside the frame
        browse_database_button = tk.Button(frame, text="Browse", command=self.browse_database)
        browse_database_button.grid(row=2, column=0, padx=5, pady=5, sticky="w")

    def browse_database(self):
        pass

root = tk.Tk()
app = MyApp(root)
root.geometry("400x200")  # Example size, adjust as needed
root.mainloop()
