import math
import string

import pytest

from passgen import core
from passgen.cli import main


def test_every_pool_is_present():
    for _ in range(300):
        pw = core.password(8)
        for pool in (string.ascii_lowercase, string.ascii_uppercase, string.digits, core.SYMBOLS):
            assert set(pw) & set(pool)


def test_readable_drops_lookalikes_and_symbols_can_go():
    text = "".join(core.password(40, symbols=False, readable=True) for _ in range(100))
    assert not set(text) & core.LOOKALIKES
    assert text.isalnum()


def test_characters_are_roughly_uniform():
    text = "".join(core.password(50, symbols=False) for _ in range(2000))
    expected = len(text) / 62
    for c in string.ascii_letters + string.digits:
        assert abs(text.count(c) - expected) < 6 * math.sqrt(expected)


def test_entropy_matches_brute_force(monkeypatch):
    monkeypatch.setattr(core, "_pools", lambda *_: ["ab", "c"])
    from itertools import product
    valid = sum(1 for p in product("abc", repeat=4) if "c" in p and set(p) & {"a", "b"})
    assert core.entropy_password(4) == pytest.approx(math.log2(valid))


def test_word_list_is_intact():
    assert len(core.words()) == len(set(core.words())) == 7776
    assert core.entropy_passphrase(6) == pytest.approx(77.5, abs=0.1)


def test_weak_requests_are_refused(capsys):
    for args in (["-l", "5"], ["-w", "2"]):
        with pytest.raises(SystemExit):
            main(args)


def test_only_the_password_goes_to_stdout(capsys):
    main(["-w", "5", "-v"])
    out, err = capsys.readouterr()
    assert out.count("\n") == 1 and "bits" in err


def test_crack_time_units():
    assert core.crack_time(40) == "1 seconds"
    assert "years" in core.crack_time(90)


@pytest.mark.parametrize("count", ["0", "-3"])
def test_count_must_be_positive(count):
    with pytest.raises(SystemExit):
        main(["-n", count])
