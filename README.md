<p align="center"><img src="assets/banner.svg" alt="passgen-cli" width="100%"></p>

[![CI](https://github.com/oyedelemartins480-lab/passgen-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/oyedelemartins480-lab/passgen-cli/actions/workflows/ci.yml) ![Python 3.10+](https://img.shields.io/badge/Python%203.10%2B-5eead4?style=flat&labelColor=0e131b) ![zero dependencies](https://img.shields.io/badge/zero%20dependencies-5eead4?style=flat&labelColor=0e131b) [![MIT](https://img.shields.io/badge/licence-MIT-8b98a9?style=flat)](LICENSE)

Passwords you can trust and passphrases you can actually remember, without pasting anything into a website.

```console
$ passgen
4=8WBA2u3#Ge@Y&=_wDO

$ passgen --words -v
outward-stinky-upheld-unworn-carried-uselessly
78 bits. About 3,503 years to guess at a trillion tries a second.

$ passgen -l 12 --readable --no-symbols -n 3
WD5fg5EXLW77
VxxAMh5GREpk
KBSEJXiFz3xR
```

<sub>Those are printed in a public README, so please don't use them.</sub>

## Install

```bash
pip install git+https://github.com/oyedelemartins480-lab/passgen-cli
```

## Options

| Flag | Meaning |
| --- | --- |
| `-l 24` | Password length (default 20, minimum 8) |
| `-w`, `-w 7` | Passphrase instead, 6 words unless you say otherwise |
| `-s " "` | Separator between words |
| `-n 5` | Print several |
| `--readable` | No `0/O/o`, `1/l/I` or pipe, for things you read out loud |
| `--no-symbols` | For sites that reject them |
| `-v` | Show the strength |

Only the password goes to stdout. Strength goes to stderr, so `passgen -v | pbcopy` copies just the password.

## Why a passphrase

A password is as strong as the number of possibilities an attacker has to try. Six words picked at random from a list of 7,776 gives 7776⁶, about 2⁷⁷ combinations. That is about as strong as 12 random characters, and you can picture it.

The words must be picked by the computer. A phrase you make up, or a quote, is far easier to guess.

## Two decisions in the code

**`secrets`, not `random`.** Python's `random` module is predictable: see enough of its output and you can work out the rest. `secrets` asks the operating system for randomness meant for cryptography.

**Redraw instead of patching.** Sites demand "one digit, one symbol", and the common trick is to force one of each in and shuffle. That makes some passwords more likely than others. This generator throws away any password that misses a group and draws a whole new one, so every valid password is equally likely. The strength figure counts only the valid ones, and a test checks the formula against brute force.

## Credits

The word list is the [EFF large wordlist](https://www.eff.org/dice) by the Electronic Frontier Foundation, under [CC BY 3.0 US](https://creativecommons.org/licenses/by/3.0/us/).

## Licence

MIT. See [LICENSE](LICENSE).

---

Built by [Martins Oyedele](https://wmars.live) in Lagos, Nigeria.
