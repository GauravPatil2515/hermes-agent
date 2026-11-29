"""Behaviour contract for the compression section of `hermes config show`."""
import pytest

from hermes_cli.config_show import _show_compression_section


@pytest.mark.parametrize(
    "compression",
    [
        {},
        {"tail_mode": "lean", "target_ratio": 0.35},
        {"tail_mode": "unrecognized", "target_ratio": 0.35},
    ],
)
def test_lean_mode_does_not_advertise_the_ignored_target_ratio(compression, capsys):
    _show_compression_section({"compression": compression})
    out = capsys.readouterr().out
    assert "Tail mode:    lean (target_ratio ignored)" in out
    assert "Target ratio:" not in out


def test_legacy_mode_still_shows_the_active_target_ratio(capsys):
    _show_compression_section({"compression": {"tail_mode": "legacy", "target_ratio": 0.35}})
    out = capsys.readouterr().out
    assert "Tail mode:    legacy" in out
    assert "Target ratio: 35% of threshold preserved" in out
