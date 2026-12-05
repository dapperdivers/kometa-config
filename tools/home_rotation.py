#!/usr/bin/env python3
"""Draw the home-screen theme rotation and write it into config.yml.

Each genre row ("Heist Movies", "Comedy Shows") is pinned to the home screen for
two-week runs at random points in the year. A library shows SLOTS rows at a time.
The slots change on different days, so one or two rows swap per day and the
screen never changes all at once. See CALENDAR.md.

Usage: python3 tools/home_rotation.py     (rewrites the marked blocks in config.yml)
To get a new pattern, change SEED and run it again.
"""
import datetime
import pathlib
import random
import re

SEED = 2027
BLOCK_DAYS = 14
YEAR = 2027  # any non-leap year; only the month and day are used

LIBRARIES = {
    "Movies": {"slots": 20, "gap_days": 42, "genres": [
    "Absurdism", "Action", "Adventure", "Alien", "Alternate History", "Animation", "Animatronic",
    "Anti-Hero", "Apocalypse", "Artificial Intelligence", "Assassin", "Betrayal", "Biopic",
    "Blaxploitation", "Boxing", "Bug", "Cannibal", "Caper", "Chick Flick", "Comedy",
    "Coming of Age", "Con Artist", "Conspiracy", "Cop", "Costume Drama", "Courtroom", "Crime",
    "Cyberpunk", "Dark Comedy", "Dark Fantasy", "Demonic", "Detective", "Disaster", "Documentary",
    "Dragon", "Drama", "Dystopian", "Epic", "Espionage", "Experimental", "Exploitation",
    "Fairy Tale", "Family", "Fantasy", "Found Footage", "Fugitive", "Futuristic", "Gangster",
    "Ghost", "Gothic", "Grindhouse", "Heartbreak", "Heist", "Historical Event", "History",
    "Horror", "Hostage", "Hustle", "LGBTQ+", "Medical", "Medieval", "Melodrama", "Military",
    "Mind-Bend", "Mockumentary", "Monster", "Music", "Mystery", "Mythology", "Naval", "Ninja",
    "Occult", "Outlaw", "Pandemic", "Paranormal", "Parody", "Period Drama", "Petrolhead",
    "Philosophy", "Politics", "Post-Apocalyptic", "Prehistoric", "Prison", "Psychedelic",
    "Psychological", "Religion", "Remake", "Revenge", "Robot", "Romance", "Romantic Comedy",
    "Romantic Drama", "Samurai", "Satire", "Science Fiction", "Serial Killer", "Slasher", "Space",
    "Space Opera", "Splatter", "Steampunk", "Stoner Comedy", "Stop-Motion", "Superhero",
    "Supernatural", "Surrealism", "Survival", "Swashbuckler", "Sword & Sandal", "Sword & Sorcery",
    "TV Movie", "Thriller", "Time Travel", "Treasure Hunt", "Urban Fantasy", "Utopia", "Vampire",
    "Video Game", "War", "Werewolf", "Western", "Whodunit", "Wizardry & Witchcraft", "World War",
    "Zombie",
    ]},
    "TV Shows": {"slots": 5, "gap_days": 21, "genres": [
    "Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary", "Drama", "Family",
    "Fantasy", "Kids", "Mystery", "News", "Politics", "Reality", "Science Fiction", "Talk Show",
    "War", "Western",
    ]},
}


def draw(genres, slots, gap, rng):
    """Return {genre: [(start_day, end_day)]}; days count from 0 and may pass 364 (wraps)."""
    blocks = 365 // BLOCK_DAYS
    cells = []
    for slot in range(slots):
        offset = slot * BLOCK_DAYS // slots
        for k in range(blocks):
            start = offset + BLOCK_DAYS * k
            end = start + BLOCK_DAYS - 1 if k < blocks - 1 else 364 + offset
            cells.append((start, end))
    cells.sort()
    runs = {g: [] for g in genres}
    for start, end in cells:
        def free(g, wrap_gap):
            if runs[g] and start - runs[g][-1][1] <= gap:
                return False  # too soon after its last run
            return not runs[g] or runs[g][0][0] + 365 - end > wrap_gap  # and before next year's first

        # Near the year end the full gap to next January's run can't always be kept; then
        # only require that the two runs don't touch.
        ok = [g for g in genres if free(g, gap)] or [g for g in genres if free(g, 0)]
        if not ok:
            raise SystemExit("no genre is free; lower gap_days or slots")
        least = min(len(runs[g]) for g in ok)
        runs[rng.choice([g for g in ok if len(runs[g]) == least])].append((start, end))
    return runs


def mmdd(day):
    return (datetime.date(YEAR, 1, 1) + datetime.timedelta(days=day % 365)).strftime("%m/%d")


def block(library, spec, rng, indent):
    runs = draw(spec["genres"], spec["slots"], spec["gap_days"], rng)
    for day in range(365):
        shown = sum(1 for r in runs.values() for s, e in r if s <= day <= e or s <= day + 365 <= e)
        assert shown == spec["slots"], (library, day, shown)
    lines = []
    for n, genre in enumerate(spec["genres"]):
        value = "range(" + "|".join(f"{mmdd(s)}-{mmdd(e)}" for s, e in runs[genre]) + ")"
        lines.append(f"{indent}visible_home_{genre}: &rot_{library[0].lower()}{n} {value}")
        lines.append(f"{indent}visible_shared_{genre}: *rot_{library[0].lower()}{n}")
    return "\n".join(lines)


def main():
    path = pathlib.Path(__file__).resolve().parent.parent / "config.yml"
    text = path.read_text()
    rng = random.Random(SEED)
    for library, spec in LIBRARIES.items():
        pattern = re.compile(
            rf"(?P<head>(?P<indent>[ ]*)# BEGIN theme rotation: {library} [^\n]*\n).*?(?P<tail>[ ]*# END theme rotation: {library}\n)",
            re.S,
        )
        match = pattern.search(text)
        if not match:
            raise SystemExit(f"markers for {library} not found in config.yml")
        body = block(library, spec, rng, match["indent"])
        text = text[: match.start()] + match["head"] + body + "\n" + match["tail"] + text[match.end() :]
    path.write_text(text)


if __name__ == "__main__":
    main()
