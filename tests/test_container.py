"""Waydroid's container config: what setup changes in it, and knowing when Waydroid wrote it anew.
Under a temporary root."""

import pytest

from recess.android import container

WAYDROIDS = "lxc.arch = x86_64\n\nlxc.no_new_privs = 1\n\nlxc.init.cmd = /init\n"


@pytest.fixture
def config(tmp_path):
    path = tmp_path / container.CONFIG
    path.parent.mkdir(parents=True)
    path.write_text(WAYDROIDS)
    return path


def settings(path):
    return [line for line in path.read_text().splitlines() if line and not line.startswith("#")]


def test_install_turns_no_new_privs_off_and_changes_no_other_setting(config, tmp_path):
    container.install(tmp_path)
    assert settings(config) == [
        "lxc.arch = x86_64",
        "lxc.no_new_privs = 0",
        "lxc.init.cmd = /init",
    ]
    assert config.stat().st_mode & 0o777 == 0o644
    assert list(config.parent.iterdir()) == [config]


def test_install_twice_then_remove_gives_waydroids_config_back(config, tmp_path):
    container.install(tmp_path)
    once = config.read_text()
    container.install(tmp_path)
    assert config.read_text() == once
    container.remove(tmp_path)
    assert config.read_text() == WAYDROIDS


def test_set_up_until_waydroid_writes_the_config_anew(config, tmp_path):
    assert not container.is_set_up(tmp_path)
    container.install(tmp_path)
    assert container.is_set_up(tmp_path)
    config.write_text(WAYDROIDS)
    assert not container.is_set_up(tmp_path)


def test_not_set_up_after_remove(config, tmp_path):
    container.install(tmp_path)
    container.remove(tmp_path)
    assert not container.is_set_up(tmp_path)


@pytest.mark.parametrize("text", ["lxc.no_new_privs = 0\n", "lxc.arch = x86_64\n"])
def test_a_config_with_it_off_already_only_gets_the_mark(config, tmp_path, text):
    config.write_text(text)
    container.install(tmp_path)
    assert container.is_set_up(tmp_path)
    assert settings(config) == text.splitlines()
    container.remove(tmp_path)
    assert config.read_text() == text


def test_no_config_is_no_error(tmp_path):
    container.install(tmp_path)
    container.remove(tmp_path)
    assert not container.is_set_up(tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_a_config_that_cant_be_read_is_no_reason_to_warn(config, tmp_path, monkeypatch):
    def refuse(path):
        raise PermissionError

    monkeypatch.setattr(container, "_read", refuse)
    assert container.is_set_up(tmp_path)
