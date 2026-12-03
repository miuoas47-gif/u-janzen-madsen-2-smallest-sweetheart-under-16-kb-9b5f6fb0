# Smallest Sweetheart, Under 16 KB

[![bounty](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/miuoas47-gif/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/miuoas47-gif/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny Python 3.13 companion that answers one conversation turn: it greets the
user by name, uses one word from their mood's list, recalls by name everyone
from the history lines the new message brings up, remembers every name the
message gives, and never repeats the companion's previous reply.

## Run

```sh
python3 main.py
```

The program reads the case from `/input/<id>.in` and writes one JSON line
with `reply` and `remember` to `/output/<id>.out`.
