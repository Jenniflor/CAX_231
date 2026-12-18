import calendar
import datetime


def main_calendar():
    try:
        year = int(input("Enter a year (e.g., 2026)").strip())
        month = int(input("Enter a month (1-12):").strip())
        if not(1 <= year <= 9999):
            print("Year must be between 1 and 9999")
        if not 1<= month <= 12:
            print("Month must be between 1 and 12.")
            return
    except ValueError:
        print("Please enter valid whole numbers for year and month")
        return

    today = datetime.date.today()
    month_grid = calendar.month(year, month)

    print(f"\nCalendr for {calendar.month_name[month]} {year}:")
    if today.year == year and today.month == month:
        day_str = str(today.day)
        print(f"Today is {today.strftime('%B %d, %Y')} (highlighted below).")
        print(month_grid.replace(f"{day_str}", f"[{day_str}]", 1))
    else:
        print(month_grid)
        print(f"(Today is {today.strftime('%B %d, %Y')}, outside this month.)")

if __name__ == "__main__":
  main_calendar()


