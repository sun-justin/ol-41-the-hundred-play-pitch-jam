# SPDX-License-Identifier: MIT
import os

ENTRY = """Name: Five Thieves, One Vault
Hook: Five thieves rob the same vault on the same night, and you play a different one each run — everything the last thief broke, stole, or tripped stays broken, stolen, or tripped.
Core loop: In thirty seconds you choose your thief, dodge the guard's patrol, and grab one thing: the pickpocket slips past unseen, the bruiser smashes straight through, and the guard remembers both.
Why replay: The vault is the same room with a new history every run — your earlier thieves' mistakes become the next run's alarms, shortcuts, and alibis, and only a crew that never repeats a mistake cracks all five safes."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
