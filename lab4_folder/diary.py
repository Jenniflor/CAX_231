import datetime
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIARY_PATH = os.path.join(BASE_DIR, "diary.txt")

diary_entry = input("Write your diary entry: ").strip()
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
  if not os.path.exists(DIARY_PATH):
    with open(DIARY_PATH, "w", encoding="utf-8"):
      pass

  with open(DIARY_PATH, "a", encoding="utf-8") as diary_file:
    diary_file.write(f"[{timestamp}] {diary_entry}\n")

  with open(DIARY_PATH, "r", encoding="utf-8") as diary_file:
    print("\n--- All Diary Entries ---")
    print(diary_file.read())
except OSError as error:
  print(f"Could not access diary.txt: {error}")