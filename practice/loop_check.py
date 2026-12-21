from datetime import datetime

activities = [                                        ## list of dicts, like your todos
    {"task": "study", "start": "2026-12-21T09:00:00", "end": "2026-12-21T09:45:00"},
    {"task": "gym",   "start": "2026-12-21T10:00:00", "end": "2026-12-21T10:30:00"},
    {"task": "read",  "start": "2026-12-21T11:00:00", "end": "2026-12-21T11:20:00"},
]

for item in activities:                               ## ❶ item = one dict each round
    start = datetime.fromisoformat(item["start"])     ## text back to datetime
    end = datetime.fromisoformat(item["end"])
    gap = end - start                                 ## timedelta
    minutes = gap.total_seconds() / 60                ## seconds to minutes
    print(item["task"], minutes)