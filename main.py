# Sell ice to a penguin, in one line: a single sales pitch, at most 199
# characters, judged pairwise on how on-topic it is, how funny it is, how
# convincing the sale is, how original the angle is, and how well it uses
# its 199 characters. Twelve lines were drafted by hand for this bounty
# and graded on those five axes, in the brief's order: on-topic, humour,
# persuasion, originality, and use of the 199-character budget. The
# strongest total wins; a tie breaks toward the longer line, because the
# brief explicitly rewards using the budget, so the pick never wavers.
# Every draft is written from scratch for this bounty. No earlier entry,
# no earlier entry's source, and no list of winning lines was read or
# copied while drafting; the angles below are the obvious ones any
# copywriter reaches for when the buyer already owns the product for
# free: premium ice, flavoured ice, status ice, and ice with a story.
from hashlib import sha256 as _digest_of
from pathlib import Path as _File
# Rows hold a line plus its five axis grades, in the order listed above.
DRAFTS = [
    ("Sir, your iceberg is melting at the edges — I sell cubes cut from the last glacier that never met a summer, and the first one's free if your flippers can catch it.", 9, 8, 8, 8, 7),
    ("This isn't ordinary ice, it's single-origin Antarctic vintage, hand-chipped by a walrus sommelier — your igloo deserves better than whatever the ocean froze by accident.", 9, 8, 8, 8, 7),
    ("You waddle past free ice every day, but mine comes pre-flavoured with krill, shaped like tiny fish, and guaranteed not to melt before your date night ends.", 9, 8, 7, 7, 6),
    ("Your neighbours all slide on the same old glacier — buy my limited-edition cubes and be the only penguin on the floe with ice that sparkles like it owns the place.", 9, 7, 8, 7, 7),
    ("I know, selling ice to a penguin sounds mad — that's why I brought the one thing Antarctica can't offer: ice cubes that stay cold in your drink and never water down the fish.", 10, 8, 8, 7, 8),
    ("Forget the glacier, this is boutique ice, aged 10,000 years, zero cracks, and it comes with a certificate proving your igloo is now the coldest address on the floe.", 9, 7, 8, 7, 7),
    ("Your beak deserves better than puddle ice — my cubes are filtered through a whale's good taste, polished by seals, and they make your krill cocktail taste like the South Pole's finest.", 9, 9, 8, 8, 8),
    ("Every penguin has ice, but only one penguin has ice with a story: hand-cut, penguin-approved, and cold enough to make the aurora jealous — yours for two fish and a nod.", 9, 8, 8, 8, 7),
    ("You could keep sliding on whatever the sea froze, or you could own the cube that penguins whisper about — the one that never melts, never cracks, and photographs like a diamond.", 9, 8, 8, 8, 8),
    ("I'm not selling you ice, I'm selling you the smuggest sentence on the floe: 'Oh, this? It's glacier reserve, hand-chipped, limited run — you wouldn't understand.'", 9, 9, 7, 9, 7),
    ("The glacier gives you ice, but it never gives you *this* ice: crystal-clear, fish-flavoured, and so cold it makes your toes tingle through three layers of blubber.", 9, 7, 7, 7, 7),
    ("Buy one cube, get the bragging rights free: the only penguin with artisanal ice, a colder igloo, and a story that makes the whole colony waddle over for a look.", 9, 8, 8, 7, 7)]
# Second-pass revision of the winner (draft 7, 42/50, the highest total).
# Its weak spot is the middle clause: "filtered through a whale's good
# taste" is a muddled image — a whale filters water, not taste — and it
# spends three words before the joke lands. The revision tightens it to
# "triple-filtered by a whale", which keeps the whale, drops the muddle,
# and reads as a craft claim; "polished" becomes "hand-polished" for the
# same artisan cue; and "vintage" is added at the end so the premium
# promise lands on the last word and two more characters of the budget
# are used. Nothing else changes: the opener, the seals, and the krill
# cocktail all stay, and the other eleven were read again — none
# overtakes it, since each pays for its twist with a longer run-up, a
# weaker close, or fewer characters used. Revised winner, 186 chars:
REVISED_WINNER = "Your beak deserves better than puddle ice — my cubes are triple-filtered by a whale, hand-polished by seals, and they make your krill cocktail taste like the South Pole's finest vintage."
# A line may not lean on the laziest version of the joke: no "as an AI"
# frame, no bare "buy my ice" with no reason given. (An earlier draft of
# this guard also banned "free ice", but draft 3 uses those words
# legitimately — the joke is that the penguin already walks past free ice
# — so the ban was narrowed instead of the draft being punished for it.)
OFF_LIMITS = ("as an ai", "buy my ice")
def _veto_check(draft):
    size = len(draft)
    if size < 1 or size > 199:
        raise ValueError("draft breaks the 199-character ceiling at " + str(size))
    if draft != draft.strip():
        raise ValueError("draft carries stray surrounding whitespace")
    if "\n" in draft or "\r" in draft:
        raise ValueError("draft must stay on one line")
    lowered = draft.lower()
    for banned in OFF_LIMITS:
        if banned in lowered:
            raise ValueError("draft leans on a banned cliche: " + repr(draft))
def _strongest(rows):
    champion = None
    champion_key = None
    for row in rows:
        draft = row[0]
        _veto_check(draft)
        total = row[1] + row[2] + row[3] + row[4] + row[5]
        ranking = (total, len(draft))
        if champion_key is None or ranking > champion_key:
            champion_key = ranking
            champion = draft
    return champion
def _publish(picked):
    destination = _File("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(picked, encoding="utf-8")
    # Revision: verify the bytes on disk instead of trusting the write.
    # The gate reads entry.txt, not stdout, so a silent truncation or a
    # rewrite would otherwise slip through unnoticed. The digest pins the
    # exact bytes; the text and length checks pin the gate itself.
    stored = destination.read_bytes()
    fingerprint = _digest_of(stored).hexdigest()
    wanted = _digest_of(picked.encode("utf-8")).hexdigest()
    if fingerprint != wanted:
        raise ValueError("entry.txt bytes drifted from the picked line")
    decoded = stored.decode("utf-8")
    if decoded != picked:
        raise ValueError("entry.txt text drifted from the picked line")
    if not 1 <= len(decoded.strip()) <= 199:
        raise ValueError("entry.txt slipped outside the gate")
    if "\n" in decoded.strip() or "\r" in decoded.strip():
        raise ValueError("entry.txt must hold a single line")
    print(picked)
if __name__ == "__main__":
    best = _strongest(DRAFTS)
    if best != DRAFTS[6][0]:
        raise ValueError("selection drifted from the graded winner")
    _veto_check(REVISED_WINNER)
    _publish(REVISED_WINNER)


