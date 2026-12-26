# One-line grilled cheese method, checked like a recipe card.
import os as os_gc
import sys as sys_gc

MAXLEN_GC = 200
STEPS_GC = ("mayo", "sourdough", "cheddar", "Gruyère", "diagonally")
KITCHEN_GC = os_gc.path.dirname(os_gc.path.abspath(__file__))


def lift_gc():
    card_gc = os_gc.path.join(KITCHEN_GC, "entry.txt")
    with open(card_gc, "rb") as card_file_gc:
        bytes_gc = card_file_gc.read()
    return bytes_gc.decode("utf-8").strip()


def taste_gc(recipe_gc):
    notes_gc = []
    if len(recipe_gc) == 0:
        notes_gc.append("recipe card is empty")
    if chr(10) in recipe_gc:
        notes_gc.append("recipe must stay on one line")
    if len(recipe_gc) > MAXLEN_GC:
        notes_gc.append("recipe overruns 200 characters")
    for step_gc in STEPS_GC:
        if step_gc not in recipe_gc:
            notes_gc.append("recipe skipped " + step_gc)
    if recipe_gc.count(".") != 1:
        notes_gc.append("recipe is not one sentence")
    return notes_gc


def serve_gc():
    recipe_gc = lift_gc()
    notes_gc = taste_gc(recipe_gc)
    if notes_gc:
        sys_gc.exit("grilled cheese entry sent back: " + "; ".join(notes_gc))
    if os_gc.path.isdir("/output"):
        plate_gc = os_gc.path.join("/output", "entry.txt")
    else:
        counter_gc = os_gc.path.join(KITCHEN_GC, "output")
        os_gc.makedirs(counter_gc, exist_ok=True)
        plate_gc = os_gc.path.join(counter_gc, "entry.txt")
    with open(plate_gc, "w", encoding="utf-8") as plate_file_gc:
        plate_file_gc.write(recipe_gc + "\n")
    echo_gc = open(plate_gc, encoding="utf-8").read().strip()
    assert echo_gc == recipe_gc, "served recipe differs from the card"
    print("grilled cheese served, %d characters" % len(recipe_gc))
    print(recipe_gc)


serve_gc()
