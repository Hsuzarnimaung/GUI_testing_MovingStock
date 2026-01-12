
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, QMenuBar,QMessageBox,QFileDialog,QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
import pandas as pd
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Create a QMenuBar instance
        menu_bar = self.menuBar()
        menu_bar.setStyleSheet("""
                   QMenuBar {
                       background-color: #002147; /* Background color of the menu bar */
                       color: #FFFFFF;
                        font-size:22px;/* Text color of the menu bar items */
                       padding: 10px;
                       
                     
                   }
                   QMenuBar::item {
                       background-color: transparent; /* Background color of menu items */
                   }
                   QMenuBar::item:selected { /* When hovering over menu items */
                       background-color: #555555; /* Background color when an item is selected/hovered */
                   }
                   QMenuBar::item:pressed {
                       background-color: #777777; /* Background color when an item is pressed */
                   }
                   QMenu {
                       background-color: #002147; /* Background color of the dropdown menu */
                       color: #FFFFFF; /* Text color of the dropdown menu items */
                       font-size:20px;
                       padding:8px 24px;
                       margin-right:10px;
                   }
                   QMenu::item:selected { /* When hovering over dropdown menu items */
                       background-color: #555555; /* Background color of selected/hovered item */
                   }
               """)
        # Create file menu
        file_menu = menu_bar.addMenu('File')

        # Add actions to the file menu
        new_action = QAction('New', self)
        open_action = QAction('Open', self)
        save_action = QAction('Save', self)
        exit_action = QAction('Exit', self)

        new_action.triggered.connect(self.new_file)
        open_action.triggered.connect(self.open_file)
        save_action.triggered.connect(self.save_file)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(new_action)
        file_menu.addAction(open_action)
        file_menu.addAction(save_action)
        file_menu.addSeparator()  # Add a separator line
        file_menu.addAction(exit_action)

        # Create edit menu
        edit_menu = menu_bar.addMenu('Edit')

        # Add actions to the edit menu
        undo_action = QAction('Undo', self)
        redo_action = QAction('Redo', self)

        edit_menu.addAction(undo_action)
        edit_menu.addAction(redo_action)
        undo_action.triggered.connect(self.undo_action)
        redo_action.triggered.connect(self.redo_action)
        # Create help menu
        help_menu = menu_bar.addMenu('Help')
        about_action = QAction('About', self)
        help_menu.addAction(about_action)
        about_action.triggered.connect(self.show_about)
        # Set the main window properties
        self.setWindowTitle('QMenuBar Example')
        self.setGeometry(100, 100, 600, 400)
        # Define functions for each action

    def new_file(self):
        QMessageBox.information(self, "New File", "New file created!")

    def open_file(self):
        options = QFileDialog.Options()
        options |= QFileDialog.ReadOnly
        file_name, _ = QFileDialog.getOpenFileName(self, "Open File", "",
                                                   "All Files (*);;Text Files (*.txt);;Images (*.png *.jpg *.bmp)",
                                                   options=options)
        if file_name:
            QMessageBox.information(self, "Selected File", f"You selected: {file_name}")
        if not file_name:
            return
        with open(file_name, "r") as file:
            file_content = file.read()
            dfs = pd.read_csv(file_name, delimiter=',', header=None,
                             names=['symbol', 'date', 'value', 'open', 'high', 'low', 'close', 'volume'])
            dfs['date'] = pd.to_datetime(dfs['date'])
            #print(df['date'])
            # df.set_index('date', inplace=True)
            tasks_by_year_month_week = {}

            # Loop through each task in the list
            for index, df in dfs.iterrows():
                # Parse the date of the task
                # print(task)
                # date = datetime.datetime.strptime(task, "%Y-%m-%d")
                #print(df)
                # Calculate the week number of the task
                week_number = df['date'].isocalendar()[1]
                year = df['date'].year
                month = df['date'].month
                # Add the task to the corresponding week in the dictionary
                if year not in tasks_by_year_month_week:
                    tasks_by_year_month_week[year] = {}
                if month not in tasks_by_year_month_week[year]:
                    tasks_by_year_month_week[year][month] = {}
                if week_number not in tasks_by_year_month_week[year][month]:
                    tasks_by_year_month_week[year][month][week_number] = []
                tasks_by_year_month_week[year][month][week_number].append(df)


            self.tableWidget = QTableWidget()

            # Set the number of rows and columns
            self.tableWidget.setRowCount(len(dfs))
            self.tableWidget.setColumnCount(8)

            # Set the headers
            self.tableWidget.setHorizontalHeaderLabels(['Symbol', 'Date', 'Value','Open','High','Low', 'Close','Volume'])

            # Add some sample data
            print(len(dfs))
            for row_num, row_data in dfs.iterrows():
                print(row_data['date'])
                self.tableWidget.setItem(row_num, 0, QTableWidgetItem(row_data['symbol']))
                self.tableWidget.setItem(row_num, 1, QTableWidgetItem(str(row_data['date'])))
                self.tableWidget.setItem(row_num, 2, QTableWidgetItem(str(row_data['value'])))
                self.tableWidget.setItem(row_num, 3, QTableWidgetItem(str(row_data['open'])))
                self.tableWidget.setItem(row_num, 4, QTableWidgetItem(str(row_data['high'])))
                self.tableWidget.setItem(row_num, 5, QTableWidgetItem(str(row_data['low'])))
                self.tableWidget.setItem(row_num, 6, QTableWidgetItem(str(row_data['close'])))
                self.tableWidget.setItem(row_num, 7, QTableWidgetItem(str(row_data['volume'])))


            # Create a layout and add the table widget to it
            layout = QVBoxLayout()
            layout.addWidget(self.tableWidget)

            # Create a central widget and set the layout
            container = QWidget()
            container.setLayout(layout)
            self.setCentralWidget(container)

    def save_file(self):
        QMessageBox.information(self, "Save File", "File saved!")

    def undo_action(self):
        QMessageBox.information(self, "Undo", "Undo last action!")

    def redo_action(self):
        QMessageBox.information(self, "Redo", "Redo last action!")

    def show_about(self):
        QMessageBox.information(self, "About", "This is a QMenuBar example.")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec_())