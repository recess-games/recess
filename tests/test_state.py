"""Local state file: load, save, the Windows id, and per-account records."""

import json
import multiprocessing
import re
import stat
import time
import uuid

import pytest

from recess.core import credentials, state
from recess.core.state import (
    Account,
    State,
    default_path,
    ensure_account,
    ensure_windows_id,
    load,
    mark_onboarded,
    save,
    set_arm_translation,
)

# .NET Guid.NewGuid().ToString(): lowercase, hyphenated, no braces, version 4, RFC 4122 variant.
DOTNET_GUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}")


@pytest.fixture
def state_path(tmp_path):
    return tmp_path / "data" / "recess" / "state.json"


def test_missing_file_is_fresh_state(state_path):
    assert load(state_path) == State()
    assert load(state_path).windows_id == ""


def test_round_trip(state_path):
    s = State(windows_id="3f2b9c1e-7a4d-4e8b-9f02-5c6d7e8f9a0b")
    save(s, state_path)
    assert load(state_path) == s


def test_file_contents(state_path):
    save(State(windows_id="abc"), state_path)
    assert json.loads(state_path.read_text()) == {
        "windows_id": "abc",
        "accounts": {},
        "arm_translation": None,
        "window_modes": {},
        "idle_stop_minutes": 5,
    }


def test_permissions(state_path):
    save(State(), state_path)
    assert stat.S_IMODE(state_path.stat().st_mode) == 0o600


def test_missing_windows_id_field_is_empty(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text("{}")
    assert load(state_path) == State()


def test_unknown_fields_ignored(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text('{"windows_id": "abc", "future": [1]}')
    assert load(state_path) == State(windows_id="abc")


@pytest.mark.parametrize(
    ("content", "message"),
    [
        ("not json", "not valid JSON"),
        ("[]", "not a JSON object"),
        ('{"windows_id": 5}', "windows_id"),
        ('{"windows_id": null}', "windows_id"),
        ('{"accounts": []}', "accounts"),
        ('{"accounts": null}', "accounts"),
        ('{"accounts": {"a@b.c": "id"}}', "'a@b.c'"),
        ('{"accounts": {"a@b.c": null}}', "'a@b.c'"),
        ('{"accounts": {"a@b.c": {"instance_id": 5}}}', "instance_id.*'a@b.c'"),
        ('{"accounts": {"a@b.c": {"instance_id": null}}}', "instance_id.*'a@b.c'"),
        ('{"accounts": {"a@b.c": {"onboarded": 1}}}', "onboarded.*'a@b.c'"),
        ('{"accounts": {"a@b.c": {"onboarded": "true"}}}', "onboarded.*'a@b.c'"),
        ('{"accounts": {"a@b.c": {"onboarded": null}}}', "onboarded.*'a@b.c'"),
        ('{"arm_translation": 1}', "arm_translation"),
        ('{"arm_translation": "yes"}', "arm_translation"),
    ],
)
def test_corrupt_file_raises(state_path, content, message):
    state_path.parent.mkdir(parents=True)
    state_path.write_text(content)
    with pytest.raises(ValueError, match=message) as exc:
        load(state_path)
    assert str(state_path) in str(exc.value)


def test_default_path_is_in_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    assert default_path() == tmp_path / "recess" / "state.json"
    save(State(windows_id="x"))
    assert load() == State(windows_id="x")


def test_logout_leaves_state_alone(monkeypatch, tmp_path):
    # State belongs to the install: deleting the credentials must not touch it.
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    save(State(windows_id="keep-me"))
    credentials.save(credentials.Credentials(email="a@b.c", refresh_token="r"))
    credentials.delete()
    assert load() == State(windows_id="keep-me")


# --- Windows id --------------------------------------------------------------


def test_windows_id_generated_on_first_use(state_path):
    windows_id = ensure_windows_id(state_path)
    assert DOTNET_GUID.fullmatch(windows_id)
    assert load(state_path).windows_id == windows_id


def test_windows_id_kept(state_path):
    first = ensure_windows_id(state_path)
    assert ensure_windows_id(state_path) == first
    assert load(state_path).windows_id == first


def test_windows_id_existing_value_kept_verbatim(state_path):
    # The installer only checks for missing or empty, never the format.
    save(State(windows_id="not-a-uuid"), state_path)
    assert ensure_windows_id(state_path) == "not-a-uuid"


def test_windows_id_empty_value_replaced(state_path):
    save(State(windows_id=""), state_path)
    windows_id = ensure_windows_id(state_path)
    assert DOTNET_GUID.fullmatch(windows_id)


def test_windows_id_missing_field_replaced(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text('{"future": 1}')
    assert DOTNET_GUID.fullmatch(ensure_windows_id(state_path))


def test_windows_id_ids_are_random(tmp_path):
    ids = {ensure_windows_id(tmp_path / f"s{n}.json") for n in range(5)}
    assert len(ids) == 5


def test_windows_id_corrupt_file_raises_and_is_left_alone(state_path):
    # A corrupt file must not be silently replaced: that would change the install's identity.
    state_path.parent.mkdir(parents=True)
    state_path.write_text("not json")
    with pytest.raises(ValueError, match="not valid JSON"):
        ensure_windows_id(state_path)
    assert state_path.read_text() == "not json"


def test_windows_id_default_path(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    windows_id = ensure_windows_id()
    assert json.loads((tmp_path / "recess" / "state.json").read_text()) == {
        "windows_id": windows_id,
        "accounts": {},
        "arm_translation": None,
        "window_modes": {},
        "idle_stop_minutes": 5,
    }


def test_windows_id_survives_logout(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    first = ensure_windows_id()
    credentials.delete()
    assert ensure_windows_id() == first


def _slow_uuid4():
    # Widens the window between "no id yet" and "saved": without the lock, racers interleave.
    time.sleep(0.05)
    return uuid.uuid4()


def _race(path, barrier, results):
    barrier.wait()
    results.put(ensure_windows_id(path))


def test_windows_id_racing_processes_agree(state_path, monkeypatch):
    # Fresh install, several processes asking at once (store UI + daemon): one id for all.
    monkeypatch.setattr(state, "uuid4", _slow_uuid4)  # inherited by the forked children
    ctx = multiprocessing.get_context("fork")
    racers = 4
    barrier, results = ctx.Barrier(racers), ctx.Queue()
    procs = [ctx.Process(target=_race, args=(state_path, barrier, results)) for _ in range(racers)]
    for proc in procs:
        proc.start()
    ids = [results.get(timeout=10) for _ in procs]
    for proc in procs:
        proc.join(timeout=10)
        assert proc.exitcode == 0

    assert len(set(ids)) == 1
    assert load(state_path).windows_id == ids[0]


def _race_account(path, barrier, results):
    barrier.wait()
    results.put(ensure_account(EMAIL, path).instance_id)


def test_account_racing_processes_agree(state_path, monkeypatch):
    # The store UI and the daemon starting together for a new account: one instance id for both.
    monkeypatch.setattr(state, "uuid4", _slow_uuid4)
    ctx = multiprocessing.get_context("fork")
    racers = 4
    barrier, results = ctx.Barrier(racers), ctx.Queue()
    procs = [
        ctx.Process(target=_race_account, args=(state_path, barrier, results))
        for _ in range(racers)
    ]
    for proc in procs:
        proc.start()
    ids = [results.get(timeout=10) for _ in procs]
    for proc in procs:
        proc.join(timeout=10)
        assert proc.exitcode == 0

    assert len(set(ids)) == 1
    assert load(state_path).accounts[EMAIL].instance_id == ids[0]


# --- Accounts ----------------------------------------------------------------

EMAIL = "me@example.com"


def test_old_file_without_accounts_loads(state_path):
    # state.json from before accounts existed.
    state_path.parent.mkdir(parents=True)
    state_path.write_text('{"windows_id": "abc"}')
    assert load(state_path) == State(windows_id="abc", accounts={})


def test_accounts_round_trip(state_path):
    s = State(windows_id="w", accounts={EMAIL: Account("i1"), "b@x.y": Account("i2")})
    save(s, state_path)
    assert load(state_path) == s


def test_accounts_file_contents(state_path):
    save(State(windows_id="w", accounts={EMAIL: Account(instance_id="i")}), state_path)
    assert json.loads(state_path.read_text()) == {
        "windows_id": "w",
        "accounts": {EMAIL: {"instance_id": "i", "onboarded": False}},
        "arm_translation": None,
        "window_modes": {},
        "idle_stop_minutes": 5,
    }


def test_account_missing_instance_id_is_empty(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text(json.dumps({"accounts": {EMAIL: {}}}))
    assert load(state_path).accounts == {EMAIL: Account()}


def test_account_unknown_fields_ignored(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text(json.dumps({"accounts": {EMAIL: {"instance_id": "i", "future": 1}}}))
    assert load(state_path).accounts == {EMAIL: Account(instance_id="i")}


def test_account_generated_on_first_use(state_path):
    account = ensure_account(EMAIL, state_path)
    assert DOTNET_GUID.fullmatch(account.instance_id)
    assert load(state_path).accounts == {EMAIL: account}


def test_account_kept(state_path):
    first = ensure_account(EMAIL, state_path)
    assert ensure_account(EMAIL, state_path) == first


def test_account_not_rewritten_when_present(state_path):
    ensure_account(EMAIL, state_path)
    before = state_path.stat().st_mtime_ns, state_path.stat().st_ino
    ensure_account(EMAIL, state_path)
    assert (state_path.stat().st_mtime_ns, state_path.stat().st_ino) == before


def test_account_existing_value_kept_verbatim(state_path):
    save(State(accounts={EMAIL: Account(instance_id="not-a-uuid")}), state_path)
    assert ensure_account(EMAIL, state_path).instance_id == "not-a-uuid"


def test_account_empty_instance_id_replaced(state_path):
    save(State(accounts={EMAIL: Account(instance_id="")}), state_path)
    assert DOTNET_GUID.fullmatch(ensure_account(EMAIL, state_path).instance_id)


def test_accounts_get_their_own_ids(state_path):
    a = ensure_account(EMAIL, state_path)
    b = ensure_account("other@example.com", state_path)
    assert a.instance_id != b.instance_id
    assert load(state_path).accounts == {EMAIL: a, "other@example.com": b}


def test_account_email_used_as_is(state_path):
    # Not normalised: the key is exactly what the credentials hold.
    a = ensure_account(EMAIL, state_path)
    b = ensure_account(EMAIL.upper(), state_path)
    assert a.instance_id != b.instance_id


def test_account_keeps_windows_id_and_other_accounts(state_path):
    save(State(windows_id="w", accounts={"b@x.y": Account("keep")}), state_path)
    ensure_account(EMAIL, state_path)
    s = load(state_path)
    assert s.windows_id == "w"
    assert s.accounts["b@x.y"] == Account("keep")


def test_windows_id_keeps_accounts(state_path):
    save(State(accounts={EMAIL: Account("keep")}), state_path)
    ensure_windows_id(state_path)
    assert load(state_path).accounts == {EMAIL: Account("keep")}


def test_account_corrupt_file_raises_and_is_left_alone(state_path):
    state_path.parent.mkdir(parents=True)
    state_path.write_text('{"accounts": []}')
    with pytest.raises(ValueError, match="accounts"):
        ensure_account(EMAIL, state_path)
    assert state_path.read_text() == '{"accounts": []}'


def test_account_survives_logout(monkeypatch, tmp_path):
    # Signing back in with the same account finds the same instance id (and its library).
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    credentials.save(credentials.Credentials(email=EMAIL, refresh_token="r"))
    first = ensure_account(EMAIL)
    credentials.delete()
    assert ensure_account(EMAIL) == first


# --- Onboarding --------------------------------------------------------------


def test_onboarded_defaults_to_false(state_path):
    # Older files, and accounts that never finished onboarding.
    state_path.parent.mkdir(parents=True)
    state_path.write_text(json.dumps({"accounts": {EMAIL: {"instance_id": "i"}}}))
    assert load(state_path).accounts[EMAIL] == Account(instance_id="i", onboarded=False)


def test_onboarded_round_trip(state_path):
    s = State(accounts={EMAIL: Account("i", onboarded=True)})
    save(s, state_path)
    assert load(state_path) == s


@pytest.mark.parametrize(
    ("flags", "count"),
    [([], 0), ([False], 0), ([True], 1), ([True, False, True], 2)],
)
def test_onboarded_accounts_counts_flags(flags, count):
    accounts = {f"a{n}@x.y": Account(f"i{n}", onboarded=f) for n, f in enumerate(flags)}
    assert State(accounts=accounts).onboarded_accounts == count


def test_onboarded_accounts_reads_without_writing(state_path):
    save(State(accounts={EMAIL: Account("i", onboarded=True)}), state_path)
    before = state_path.read_text(), state_path.stat().st_mtime_ns
    assert load(state_path).onboarded_accounts == 1
    assert (state_path.read_text(), state_path.stat().st_mtime_ns) == before


def test_mark_onboarded_persists(state_path):
    ensure_account(EMAIL, state_path)
    mark_onboarded(EMAIL, state_path)
    assert load(state_path).accounts[EMAIL].onboarded is True


def test_mark_onboarded_returns_the_new_state(state_path):
    ensure_account(EMAIL, state_path)
    new = mark_onboarded(EMAIL, state_path)
    assert new == load(state_path)
    assert new.onboarded_accounts == 1


def test_mark_onboarded_keeps_instance_id_and_the_rest(state_path):
    save(
        State(windows_id="w", accounts={EMAIL: Account("mine"), "b@x.y": Account("theirs")}),
        state_path,
    )
    mark_onboarded(EMAIL, state_path)
    assert load(state_path) == State(
        windows_id="w",
        accounts={EMAIL: Account("mine", onboarded=True), "b@x.y": Account("theirs")},
    )


def test_mark_onboarded_twice_changes_nothing(state_path):
    ensure_account(EMAIL, state_path)
    first = mark_onboarded(EMAIL, state_path)
    before = state_path.stat().st_mtime_ns, state_path.stat().st_ino
    assert mark_onboarded(EMAIL, state_path) == first
    assert (state_path.stat().st_mtime_ns, state_path.stat().st_ino) == before


def test_mark_onboarded_counts_each_account(state_path):
    ensure_account(EMAIL, state_path)
    ensure_account("b@x.y", state_path)
    assert mark_onboarded(EMAIL, state_path).onboarded_accounts == 1
    assert mark_onboarded("b@x.y", state_path).onboarded_accounts == 2


def test_ensure_account_keeps_onboarded(state_path):
    # An onboarded account whose id went missing gets a new id but stays onboarded.
    save(State(accounts={EMAIL: Account("", onboarded=True)}), state_path)
    account = ensure_account(EMAIL, state_path)
    assert account.onboarded is True
    assert DOTNET_GUID.fullmatch(account.instance_id)


def test_onboarded_survives_logout(monkeypatch, tmp_path):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    ensure_account(EMAIL)
    mark_onboarded(EMAIL)
    credentials.delete()
    assert ensure_account(EMAIL).onboarded is True


def _race_onboard(path, email, barrier):
    barrier.wait()
    mark_onboarded(email, path)


def test_racing_onboardings_lose_no_account(state_path):
    # Two accounts finishing at once (two store windows): both flags must survive.
    ensure_account(EMAIL, state_path)
    ensure_account("b@x.y", state_path)
    ctx = multiprocessing.get_context("fork")
    barrier = ctx.Barrier(2)
    procs = [
        ctx.Process(target=_race_onboard, args=(state_path, email, barrier))
        for email in (EMAIL, "b@x.y")
    ]
    for proc in procs:
        proc.start()
    for proc in procs:
        proc.join(timeout=10)
        assert proc.exitcode == 0
    assert load(state_path).onboarded_accounts == 2


# --- ARM translation: what Android said last ---------------------------------


def test_arm_translation_is_unknown_at_first(state_path):
    assert load(state_path).arm_translation is None


@pytest.mark.parametrize("supported", [True, False])
def test_arm_translation_is_kept(state_path, supported):
    set_arm_translation(supported, state_path)
    assert load(state_path).arm_translation is supported


def test_arm_translation_keeps_the_rest(state_path):
    windows_id = ensure_windows_id(state_path)
    ensure_account("a@b.c", state_path)
    set_arm_translation(True, state_path)
    s = load(state_path)
    assert s.windows_id == windows_id
    assert "a@b.c" in s.accounts


# --- window modes ------------------------------------------------------------


def test_a_game_without_a_mode_opens_windowed(state_path):
    """The official default."""
    assert state.window_mode("com.mobile.legends", state_path) == state.WINDOWED


def test_a_chosen_mode_is_remembered_per_game(state_path):
    state.set_window_mode("com.mobile.legends", state.FULLSCREEN, state_path)
    assert state.window_mode("com.mobile.legends", state_path) == state.FULLSCREEN
    assert state.window_mode("com.ludo.king", state_path) == state.WINDOWED
    state.set_window_mode("com.mobile.legends", state.WINDOWED, state_path)
    assert state.window_mode("com.mobile.legends", state_path) == state.WINDOWED


def test_window_modes_keep_the_rest(state_path):
    windows_id = ensure_windows_id(state_path)
    state.set_window_mode("com.mobile.legends", state.FULLSCREEN, state_path)
    assert load(state_path).windows_id == windows_id


def test_only_known_modes_are_saved(state_path):
    with pytest.raises(ValueError, match="not a window mode"):
        state.set_window_mode("com.mobile.legends", "maximized", state_path)
    assert not state_path.exists()


@pytest.mark.parametrize("modes", [[], {"com.mobile.legends": "maximized"}, {"x": 1}])
def test_invalid_window_modes_are_corrupt(state_path, modes):
    state_path.parent.mkdir(parents=True)
    state_path.write_text(json.dumps({"window_modes": modes}))
    with pytest.raises(ValueError, match="window_modes"):
        load(state_path)


def test_idle_stop_is_five_minutes_until_changed(state_path):
    assert state.load(state_path).idle_stop_minutes == 5
    state.set_idle_stop(0, state_path)
    assert state.load(state_path).idle_stop_minutes == 0


def test_idle_stop_keeps_the_rest(state_path):
    state.set_window_mode("com.a", state.FULLSCREEN, state_path)
    state.set_idle_stop(2.5, state_path)
    after = state.load(state_path)
    assert (after.idle_stop_minutes, after.window_modes) == (2.5, {"com.a": "fullscreen"})


@pytest.mark.parametrize("minutes", [-1, float("nan"), float("inf")])
def test_an_idle_stop_that_makes_no_sense_isnt_saved(state_path, minutes):
    with pytest.raises(ValueError, match="minutes"):
        state.set_idle_stop(minutes, state_path)
    assert not state_path.exists()


@pytest.mark.parametrize("value", ["5", None, True, -1])
def test_an_invalid_idle_stop_is_corrupt(state_path, value):
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps({"idle_stop_minutes": value}))
    with pytest.raises(ValueError, match="idle_stop_minutes"):
        state.load(state_path)
