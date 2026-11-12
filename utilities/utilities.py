import os

START_SEQ="\033[90m"  # Dark Gray
END_SEQ="\033[0m"  # Reset to default color]"

def log(text):
    if os.getenv("DEBUG") == "True":
        print(f"  {START_SEQ}{text}{END_SEQ}")