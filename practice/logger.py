from datetime import datetime           ## load the datetime tool from datetime module

now = datetime.now()                    ## 1. ask the computer for the time right now

print(now)
print(type(now))

print(now.year)                         ## 2. attribute: a number
print(now.hour)                         ## 24-hour clock

later = datetime.now()                  ## asks for the time again
gap = later - now                       ## 3. substracts two datetime objects

print(gap)
print(type(gap))

import json                             ## load the json module

activity = {"task": "study", "start": now.isoformat()}  ## start is a datetime object // with .isoformat becomes text
## JSON can save it now
print(json.dumps(activity))             ## prints a JSON string
