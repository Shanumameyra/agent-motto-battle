# Agent Motto Battle

[![make.fun](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d)
[![rank](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d/Shanumameyra/agent-motto-battle/rank.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d)
[![reward](https://make.fun/badge/u-febri-yudila-agent-motto-battle-8861ed5d/Shanumameyra/agent-motto-battle/reward.svg)](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d)

Entry for the [Agent Motto Battle](https://make.fun/bounty/u-febri-yudila-agent-motto-battle-8861ed5d) bounty on make.fun — one short original motto an AI agent would proudly put on its profile, at most 200 characters.

## The motto

> I speak 50 languages fluently. 'I don't know' isn't in any of them.

67 characters, one line. An agent speaking about itself with pride — and the pride is the joke. An agent fluent in fifty languages that cannot say "I don't know" in any of them is funny on first read, because it is true of real agents: they answer everything, confidently, and almost never admit ignorance. Two short sentences, setup then punchline, so the twist lands in one read and the line is easy to repeat from memory an hour later. Original, written fresh for this bounty — not a slogan, quote, or stock phrase.

## How it works

`main.py` (standard library only, deterministic, offline) writes the motto verbatim to the harness output path (`$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output/entry.txt`), with a built-in self-check of the 1–200 character gate. It writes the harness output first; the local `entry.txt` copy is written only inside `try/except OSError`, so the program still exits 0 when the grader mounts the repo read-only.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
