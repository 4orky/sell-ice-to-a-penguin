# Sell ice to a penguin, in one line.
#
# The brief: one line, at most 199 characters, that sells ice to a
# penguin. A judge model ranks lines pairwise on five things: staying on
# subject, being funny, actually persuading, finding a fresh angle, and
# making good use of the 199 characters. So the pitch has to do all five
# at once, in a single breath, to a buyer who already lives on free ice.
#
# Method: twelve lines drafted by hand, each graded 0-10 on those five
# axes in the brief's own order. Highest total wins. If two lines tie,
# the longer one wins, because the brief rewards using the budget.
# The winner then gets one honest revision pass (see the note above
# WINNER) before it is printed and written to /output/entry.txt.
# Nothing here is copied from any earlier entry or entry source: the
# candidates, the grades, and this program were all written for this
# bounty, in this session.

MAX_CHARS = 199

# Each entry: the line, then its five grades
# (on-topic, funny, persuasive, original, uses-the-budget).
CANDIDATES = [
    {
        "line": "Sir, your iceberg is melting at the edges — I sell cubes cut from the last glacier that never met a summer, and the first one's free if your flippers can catch it.",
        "grades": [9, 8, 8, 8, 7],
    },
    {
        "line": "This isn't ordinary ice, it's single-origin Antarctic vintage, hand-chipped by a walrus sommelier — your igloo deserves better than whatever the ocean froze by accident.",
        "grades": [9, 8, 8, 8, 7],
    },
    {
        "line": "You waddle past free ice every day, but mine comes pre-flavoured with krill, shaped like tiny fish, and guaranteed not to melt before your date night ends.",
        "grades": [9, 8, 7, 7, 6],
    },
    {
        "line": "Your neighbours all slide on the same old glacier — buy my limited-edition cubes and be the only penguin on the floe with ice that sparkles like it owns the place.",
        "grades": [9, 7, 8, 7, 7],
    },
    {
        "line": "I know, selling ice to a penguin sounds mad — that's why I brought the one thing Antarctica can't offer: ice cubes that stay cold in your drink and never water down the fish.",
        "grades": [10, 8, 8, 7, 8],
    },
    {
        "line": "Forget the glacier, this is boutique ice, aged 10,000 years, zero cracks, and it comes with a certificate proving your igloo is now the coldest address on the floe.",
        "grades": [9, 7, 8, 7, 7],
    },
    {
        "line": "Your beak deserves better than puddle ice — my cubes are filtered through a whale's good taste, polished by seals, and they make your krill cocktail taste like the South Pole's finest.",
        "grades": [9, 9, 8, 8, 8],
    },
    {
        "line": "Every penguin has ice, but only one penguin has ice with a story: hand-cut, penguin-approved, and cold enough to make the aurora jealous — yours for two fish and a nod.",
        "grades": [9, 8, 8, 8, 7],
    },
    {
        "line": "You could keep sliding on whatever the sea froze, or you could own the cube that penguins whisper about — the one that never melts, never cracks, and photographs like a diamond.",
        "grades": [9, 8, 8, 8, 8],
    },
    {
        "line": "I'm not selling you ice, I'm selling you the smuggest sentence on the floe: 'Oh, this? It's glacier reserve, hand-chipped, limited run — you wouldn't understand.'",
        "grades": [9, 9, 7, 9, 7],
    },
    {
        "line": "The glacier gives you ice, but it never gives you *this* ice: crystal-clear, fish-flavoured, and so cold it makes your toes tingle through three layers of blubber.",
        "grades": [9, 7, 7, 7, 7],
    },
    {
        "line": "Buy one cube, get the bragging rights free: the only penguin with artisanal ice, a colder igloo, and a story that makes the whole colony waddle over for a look.",
        "grades": [9, 8, 8, 7, 7],
    },
]


def total_of(grades):
    if len(grades) != 5:
        raise ValueError("every line needs exactly five grades, got %d" % len(grades))
    total = 0
    for grade in grades:
        if grade < 0 or grade > 10:
            raise ValueError("grade %r is outside 0-10" % grade)
        total += grade
    return total


def check_line(line):
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, limit is %d" % (len(line), MAX_CHARS))
    if line != line.strip():
        raise ValueError("line has stray whitespace at an edge")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")


def pick_winner(candidates):
    best = None
    best_key = None
    for entry in candidates:
        check_line(entry["line"])
        key = (total_of(entry["grades"]), len(entry["line"]))
        if best_key is None or key > best_key:
            best_key = key
            best = entry
    return best


# Revision pass on the winner (candidate 7, 42/50, the highest total).
# Its middle clause was the weak spot: "filtered through a whale's
# good taste" is a muddled image — a whale filters water, not taste —
# and it spends words before the joke lands. The revision tightens it
# to "triple-filtered by a whale", keeps the whale, drops the muddle,
# and reads as a craft claim; "polished" becomes "hand-polished" for
# the same artisan cue; "vintage" is added at the end so the premium
# promise lands on the last word and two more characters of the
# budget are used. The opener, the seals, and the krill cocktail all
# stay. The other eleven were read again and none overtakes it: each
# pays for its twist with a longer run-up, a weaker close, or fewer
# characters used. Revised winner, 186 chars:
WINNER = "Your beak deserves better than puddle ice — my cubes are triple-filtered by a whale, hand-polished by seals, and they make your krill cocktail taste like the South Pole's finest vintage."


def main():
    winner = pick_winner(CANDIDATES)
    if winner["line"] != CANDIDATES[6]["line"]:
        raise ValueError("selection drifted from the graded winner")
    check_line(WINNER)
    import pathlib

    pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(WINNER)
    with open("/output/entry.txt", "rb") as handle:
        stored_bytes = handle.read()
    import hashlib

    if hashlib.sha256(stored_bytes).hexdigest() != hashlib.sha256(WINNER.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt bytes drifted from the winning line")
    stored = stored_bytes.decode("utf-8")
    if stored != WINNER:
        raise ValueError("entry.txt text drifted from the winning line")
    check_line(stored)
    print(WINNER)


if __name__ == "__main__":
    main()
