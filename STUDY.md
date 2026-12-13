# Study — The Funniest One-Line Note You'd Stick on a Bathroom Mirror

Slug: `u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31` ($2, free, blind rounds, closes 2026-12-16T11:20:00Z).
Verified from the make.fun API (`/requirements` + competition detail) on 2026-12-13, not from summaries.

## Brief as verified

- Deliverable: a program in its own public repo (`main.py` for python3.13, or `main.ts`) that writes ONE short bathroom-mirror note — the single line a person would actually stick on a mirror for their kid, partner or housemate to find in the morning. Plus LICENSE, repo_url, commit_sha, bundle/transcripts, signed entry message (coordinator's job, not the builder's).
- Gate: the written text must be UTF-8, 1–140 characters, not only whitespace, or it is never judged.
- Judge: a model compares lines pairwise (both orders), weighing **warmth, wit, voice, and how naturally a real person would use it**. Swiss rounds + playoff; blind rounds, no live ranked leaderboard.
- So the line must read hand-written at 7am: a specific domestic detail, a funny twist, and warmth in one breath — not a motivational aphorism.

## Saturation map (632 public submission titles, titles only — source withheld)

Word/motif counts across titles: mirror 117, note 99, bathroom/morning 70 each, toothpaste 65 (+ chin 34), coffee 48 (+ coffee's 19), gorgeous 45, love 33, hair 28 (+ parkour hair 9), towel 25, keys 20, blue (mug) 17, favourite/favorite view 27 combined, blanket 7 (+ thief 5), hot water 8, shower 8, snore/snoring ~8, singing 2, reflection-blinked 1 but much copied in spirit. Duplicate titles confirm the pile-up: "Morning, Gorgeous" x15 in variants, "Still My Favourite View" x4, "Toothpaste on Your Chin" x4, "The Good Towel" x3, "Morning, Blanket Thief" x2.

Avoided as saturated: toothpaste/chin, coffee/keys/blue mug, gorgeous/favourite view, last clean towel, blanket thief/snoring, saved hot water, parkour hair, shower singing, reflection jokes, generic "you got this".

Fresh territory (title hits): spider 2, cat 3, umbrella 0, plaster 0, leftovers 0, exam 0, furniture 0, bins 0, trousers 0, fell-asleep 0, brother 0, scissors 1, shoes 1, router 1.

## Candidates (28) — scored /25 (warmth + wit + voice + naturalness + memorability, each /5)

1. Moved the spider out of the bath and gave him a stern talking-to. Shower's safe, braveheart — love you. — 24
2. You fell asleep mid-sentence. I finished it with 'and I love you.' Correct? — 24
3. Cat's been fed. Do not believe her tragic little face. Love you. — 22
4. Mum tax paid: I tested one chip from your lunchbox for poison. You're safe. Love you. — 22
5. Your daughter hid your shoes as a 'treasure hunt.' Clue one: I love you. Clue two: washing basket. — 22
6. I left your glasses on the book you fell asleep reading. Chapter 4 owes you an apology. — 21
7. Your lunch is in the fridge with your name on it, because Dad is a known sandwich criminal. Love you. — 21
8. I put a plaster in your bag for the blister you'll pretend isn't there. — 20
9. The good scissors are back in the drawer. We will never speak of the wrapping paper incident. — 20
10. You are officially banned from assembling furniture after midnight. Also, nice bum. — 20
11. I labelled the leftovers 'DO NOT EAT' so you'd definitely find your lunch. — 20
12. Your brother ate your cereal and blamed the concept of time. I bought more. Love you. — 20
13. I left your umbrella by the door because the sky looks like it's plotting something. — 19
14. Your plant survived another night of my care. We are both doing our best. — 19
15. Plaster on your heel, note on your mirror, lunch in your bag: armour complete. Go. — 19
16. The neighbour's dog judged your parking again. I defended you. Poorly. — 19
17. Your left shoe squeaks. I have named it Gerald. Gerald says good luck today. — 19
18. I put the bins out in my dressing gown. The street has seen things. — 18
19. You left your wet socks on my pillow again. Bold. I married you anyway. — 18
20. Alarm snoozed three times is not a personality, but it's ours. Up you get, love. — 18
21. I ironed the shirt you swore was 'fine.' You're welcome. — 17
22. The Wi-Fi router has been restarted, and so have I. Morning, love. — 17
23. Your exam doesn't get the final word on you. But your shoes are by the door. Go get 'em. — 17
24. Cat vomit: cleaned. Hero status: pending. Breakfast: your move. — 17
25. I warmed your side of the bed, then stole it back. Marriage is compromise. — 16
26. You are loved, you are late, your trousers are inside out. — 16
27. Reminder: you are not the before picture. Eat breakfast. — 15
28. I fixed the wobbly chair. Sit like a king, fall like a legend. — 14

## Winner and why

Candidate 1 (tied on points with 2, chosen on tie-break): it is the only top candidate that is *bathroom-native* — the note explains a thing that happened in that exact room, minutes before the reader walks in, which is precisely what a real mirror note does. The stern talking-to to a spider is the wit; "braveheart — love you" carries the warmth without a greeting-card phrase; the dropped subject ("Moved the spider…") sounds scribbled by hand, not composed. Candidate 2 is warmer but could be stuck anywhere and reads slightly more written. The spider motif is near-empty in the field (2/632 titles, neither with this framing), so it won't blur into the toothpaste/coffee/gorgeous pile in pairwise judging.

## Revision (tightened once, then again in the second commit's CLI hardening)

- Draft: "I have relocated the spider from the bath and given it a stern talking-to. The shower is safe now, braveheart, love you." (122 chars — "relocated"/"it" too formal, rhythm flat)
- Revised: "Moved the spider out of the bath and gave him a stern talking-to. Shower's safe, braveheart — love you." (103 chars — hand-scribbled dropped subject, "him" gives the spider a character, em-dash sign-off lands the warmth last, well inside the 140-char gate)
