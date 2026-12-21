## Drill 03

## write make_label(item)
## takes one to-do dict and RETURNS the label text, not prints

## -- LAYOUT --
## def make_label(item): with your own code inside

def make_label(item):
    title = item["title"]
    if item["done"]:
        return f"[x] {title}"
    else:
        return f"[ ] {title}"

## use these as tests:
print(make_label({"title": "Call mom", "done": True}))
print(make_label({"title": "Buy milk", "done": False}))
print(make_label({"title": "Study Python", "done": False}))
print(make_label({"title": "Get drunk", "done": True}))