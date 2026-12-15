import random

EXCUSES = [
    "worked on my machine",
    "cosmic ray flipped bit",
    "cache still warming",
    "dns being dns",
]
print("EXCUSES:", len(EXCUSES), "| TODAY:", random.choice(EXCUSES))
