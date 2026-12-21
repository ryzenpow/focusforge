## -- Import --
from datetime import datetime
import json

def start_activity(task, tag):                      ## 1. builds the dict, no saving yet
    return {
        "task": task,
        "tag": tag,
        "start": datetime.now().isoformat(),        ## text, so JSON can save it
        "end": None,                                ## None = not finished yet
    }

def stop_activity(activity):
    activity["end"] = datetime.now().isoformat()
    return activity

FILE = "activities.json"                       ## one place for the file name

def save_activity(activity):
    try:
        with open(FILE) as f:
            activities = json.load(f)          ## list of dicts
    except FileNotFoundError:                  ## first run: no file yet
        activities = []
    activities.append(activity)                ## ❶ add the new dict at the end
    with open(FILE, "w") as f:
        json.dump(activities, f, indent=2)     ## indent=2 = easy to read

def list_activities():
    try:
        with open(FILE) as f:
            activities = json.load(f)
    except FileNotFoundError:
        print("nothing saved yet")
        return                                    ## leave the function early
    for item in activities:
        start = datetime.fromisoformat(item["start"])
        end = datetime.fromisoformat(item["end"])
        minutes = (end - start).total_seconds() / 60
        print(item["task"], item["tag"], round(minutes, 1))

def main():
    current = None                                ## ❶ nothing running yet
    while True:
        command = input("start / stop / list / quit: ")
        if command == "start":
            if current is not None:               ## something already runs
                print("already running:", current["task"])
            else:
                task = input("task: ")
                tag = input("tag: ")
                current = start_activity(task, tag)
                print("started", task)
        elif command == "stop":
            if current is None:                   ## nothing to stop
                print("nothing running")
            else:
                current = stop_activity(current)
                save_activity(current)
                print("saved", current["task"])
                current = None                    ## back to "nothing running"
        elif command == "list":
            list_activities()
        elif command == "quit":
            break
        else:
            print("unknown command")

main()