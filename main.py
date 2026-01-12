import datetime

# Define your list of tasks/events with dates
tasks = [
    {"task": "Team meeting", "date": "2023-03-06"},
    {"task": "Sales report", "date": "2023-03-10"},
    {"task": "Clean the house", "date": "2023-03-12"},
    {"task": "Pay bills", "date": "2023-03-15"},
    {"task": "Grocery shopping", "date": "2023-03-17"},
    {"task": "Review finances", "date": "2023-03-20"}
]

# Initialize empty dictionary to store tasks by week
tasks_by_week = {}

# Loop through each task in the list
for task in tasks:
    # Parse the date of the task
    date = datetime.datetime.strptime(task["date"], "%Y-%m-%d")

    # Calculate the week number of the task
    week_number = date.isocalendar()[1]

    # Add the task to the corresponding week in the dictionary
    if week_number not in tasks_by_week:
        tasks_by_week[week_number] = []
    tasks_by_week[week_number].append(task)

# Print the tasks categorized by week
for week_number, tasks_in_week in tasks_by_week.items():
    print(f"### Week {week_number}:")
    for task in tasks_in_week:
        print(f"{task['date']}: {task['task']}")
    print()

    df['date'] = pd.to_datetime(df['date'])
    print(df['date'])
    # df.set_index('date', inplace=True)
    tasks_by_year_month_week = {}

    # Loop through each task in the list
    for date in df['date']:
        # Parse the date of the task
        # print(task)
        # date = datetime.datetime.strptime(task, "%Y-%m-%d")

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
    # weekly_data = df.resample('W').mean()
    # print(weekly_data)
    # print(file_content)