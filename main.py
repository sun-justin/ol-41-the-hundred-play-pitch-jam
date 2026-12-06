import os

ENTRY = """Name: The Hundredth Door
Hook: The house has one hallway and a hundred doors, and every door you open erases the room behind you.
Core loop: In thirty seconds you search a shifting room for its hidden key while the furniture slides, the floor tilts, and a clock on the wall counts your escape down to zero.
Why replay: Each run deals twelve rooms from a deck of two hundred, the house rebuilds the exact room that killed you first with one new trap, and your own ghost replays your last death in the next run, warning you or baiting you into the same mistake."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
