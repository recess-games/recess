"""The store's token refresher: off the GUI thread, ahead of time, and patient with failures."""

import itertools
import threading

import pytest
from PySide6.QtCore import QCoreApplication

from recess.core.tokens import SignInRequired
from recess.store.refresh import MARGIN, MAX_SKIPPED, TokenRefresher
from tests.support import wait_for


class FakeTokens:
    def __init__(self):
        self.answer: str | Exception = "one"
        self.calls: list[tuple[float, threading.Thread]] = []

    def access_token(self, force=False, margin=0):
        self.calls.append((margin, threading.current_thread()))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer


@pytest.fixture
def tokens():
    return FakeTokens()


@pytest.fixture
def refreshed():
    return []


@pytest.fixture
def refresher(qapp, tokens, refreshed):
    r = TokenRefresher(tokens, lambda: refreshed.append(threading.current_thread()))
    yield r
    r.stop()


def settle(refresher):
    def idle():
        QCoreApplication.processEvents()
        return not refresher._busy

    assert wait_for(idle)


def check(refresher):
    refresher.check()
    settle(refresher)


def test_asks_early_and_off_the_gui_thread(refresher, tokens, refreshed):
    check(refresher)
    [(margin, thread)] = tokens.calls
    assert margin == MARGIN
    assert thread is not threading.main_thread()
    assert refreshed == [threading.main_thread()]


def test_only_a_new_token_is_news(refresher, tokens, refreshed):
    check(refresher)
    check(refresher)
    assert len(refreshed) == 1
    tokens.answer = "two"
    check(refresher)
    assert len(refreshed) == 2


def test_start_checks_at_once_and_keeps_checking(refresher, tokens):
    refresher.start()
    settle(refresher)
    assert len(tokens.calls) == 1
    assert refresher._timer.isActive()


def test_failures_are_tried_again_less_and_less_often(refresher, tokens, refreshed):
    tokens.answer = OSError("no network")
    asked = []
    for n in range(80):
        before = len(tokens.calls)
        check(refresher)
        if len(tokens.calls) > before:
            asked.append(n)
    gaps = [b - a for a, b in itertools.pairwise(asked)]
    assert gaps[:4] == [2, 4, 8, 16]
    assert max(gaps) == MAX_SKIPPED + 1
    assert refreshed == []


def test_it_recovers(refresher, tokens, refreshed):
    tokens.answer = OSError("no network")
    check(refresher)
    tokens.answer = "two"
    check(refresher)  # skipped
    check(refresher)
    assert len(refreshed) == 1


def test_a_revoked_sign_in_ends_it(refresher, tokens, refreshed):
    tokens.answer = SignInRequired("revoked")
    refresher.start()
    settle(refresher)
    assert not refresher._timer.isActive()
    assert refreshed == []
