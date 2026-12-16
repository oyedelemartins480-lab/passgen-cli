"""Generation and entropy. All randomness comes from the operating system."""
from __future__ import annotations

import math
import secrets
import string
from functools import lru_cache
from importlib.resources import files

SYMBOLS = "!@#$%^&*-_=+?"
LOOKALIKES = set("0Oo1lI|")


def _pools(symbols: bool, readable: bool) -> list[str]:
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if symbols:
        pools.append(SYMBOLS)
    return ["".join(c for c in p if not (readable and c in LOOKALIKES)) for p in pools]


def password(length: int = 20, symbols: bool = True, readable: bool = False) -> str:
    """A random password with at least one character from every pool.

    Draws the whole password again until each pool shows up. Forcing one of
    each into fixed places would make some passwords likelier than others.
    """
    pools = _pools(symbols, readable)
    if length < 8:
        raise ValueError("passwords shorter than 8 characters are not worth generating")
    alphabet = "".join(pools)
    while True:
        pw = "".join(secrets.choice(alphabet) for _ in range(length))
        if all(set(pw) & set(pool) for pool in pools):
            return pw


@lru_cache(maxsize=1)
def words() -> tuple[str, ...]:
    return tuple(files("passgen").joinpath("words.txt").read_text(encoding="utf-8").split())


def passphrase(count: int = 6, separator: str = "-") -> str:
    if count < 4:
        raise ValueError("use at least 4 words")
    return separator.join(secrets.choice(words()) for _ in range(count))


def entropy_password(length: int, symbols: bool = True, readable: bool = False) -> float:
    """Bits of entropy, counting only passwords that contain every pool."""
    sizes = [len(p) for p in _pools(symbols, readable)]
    total = sum(sizes)
    valid = 0
    for mask in range(1 << len(sizes)):  # inclusion-exclusion over missing pools
        missing = sum(s for i, s in enumerate(sizes) if mask >> i & 1)
        valid += (-1) ** bin(mask).count("1") * (total - missing) ** length
    return math.log2(valid)


def entropy_passphrase(count: int) -> float:
    return count * math.log2(len(words()))


def crack_time(bits: float, guesses_per_second: float = 1e12) -> str:
    """Average time to guess, for someone with a stolen fast hash and serious hardware."""
    seconds = 2 ** (bits - 1) / guesses_per_second
    for limit, size, unit in ((60, 1, "seconds"), (3600, 60, "minutes"), (86400, 3600, "hours"),
                              (31_557_600, 86400, "days")):
        if seconds < limit:
            return f"{seconds / size:.0f} {unit}"
    years = seconds / 31_557_600
    return f"{years:,.0f} years" if years < 1e6 else f"10^{math.log10(years):.0f} years"
