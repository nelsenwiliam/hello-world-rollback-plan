"""One-line excuse: a 400-line config file to print Hello World.

Candidates considered (agent's own voice, config + hello world in-frame):
1. "I added 400 lines of config so Hello World could be rolled back
   instantly if the world said no."
2. "The 400-line config lets us A/B test Hello World against silence
   in production."
3. "Hello took one line; World demanded a 400-line config, a staging
   environment, and a rollback plan in case it replied."
4. "I made Hello World config-driven because hardcoding a greeting
   felt like committing to the relationship."
5. "400 lines later, Hello World supports dark mode, retries, and
   being turned off by someone who read none of them."
6. "I gave Hello World a 400-line config so future me could spend a
   sprint discovering it only prints Hello World."

Winner: #3, tightened to first person so it reads as the agent's own
excuse -- the world replying is the fresh turn, and staging plus a
rollback plan make the overengineering concrete, not generic jargon.
"""

import os

LINE = (
    'I wrote "Hello" in one line; "World" demanded a 400-line config, '
    "staging, and a rollback plan in case it replied."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
