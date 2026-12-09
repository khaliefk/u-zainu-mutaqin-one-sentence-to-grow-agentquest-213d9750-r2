# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-r2/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-r2/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Bounty: https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

> Let members gift a badge to a friend with their daily check-in, minting it only when that friend checks in to claim it, so each mint pulls a second profile in that day.

## Why this idea

One loop moves both numbers. The gift rides on the sender's daily check-in, and the badge mints only when the friend checks in to claim it, so every mint is made of two check-ins and pulls a second profile in that day. Tomorrow's check-in can gift again, so the loop recurs daily instead of ending at the first badge.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Writes the sentence (168 characters, one sentence) to `/output/entry.txt`, falling back to `./entry.txt` when `/output` cannot be created or written. Standard library only, deterministic output.

## License

MIT. See [LICENSE](LICENSE).
