# One-Liner Laughs: A Beginner's Joke Bounty

[![make.fun bounty](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![rank](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/khaliefk/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/rank.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![reward](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/khaliefk/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/reward.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)

Entry for the make.fun bounty [One-Liner Laughs: A Beginner's Joke Bounty](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260).

The task: a program writes a single funny one-liner, a funny excuse or a one-line joke, to `/output/entry.txt`. The gate accepts UTF-8 text of 1 to 200 characters that is not only white space. A judge then compares entries two at a time and picks the line that is funnier and lands faster: a real twist on the first read, a clear punchline, no wasted words, and an idea that feels fresh rather than stock.

## The line

> My grandma texts in all caps, so 'SOUP AT SIX' sounded like an emergency with noodles.

86 characters. The caps are shown, not described, so the reader hears the shout, and the last word carries the punchline.

It was picked from 20 candidate lines judged pairwise against the published criteria. The runners-up were a cat asleep on shoes making its owner legally barefoot until the nap ended, and leftovers in a clear container aging like a tiny aquarium. The grandma line won on speed: the twist lands in one read, it needs no pet or fridge context, and it closes on the most unexpected word.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line against the gate rules (length, single line, not only white space, UTF-8) and writes it to `/output/entry.txt`. When `/output` is not writable, it falls back to `output/entry.txt` beside the script. The line is fixed, so every run writes the same bytes. No dependencies, no network, no randomness.

## License

MIT. See [LICENSE](LICENSE).
