"""Regression tests for target discovery and picking the latest run."""

import pytest

from tools import common


def test_missing_mirrors_dir_is_an_error(tmp_path):
    config = common.Config({"targets": {"mirrors_dir": str(tmp_path / "none")}})
    with pytest.raises(common.HarnessError, match="mirrors dir not found"):
        common.discover_targets(config)


def test_unset_mirrors_dir_uses_extra_targets_only(tmp_path):
    extra = {"name": "x", "path": str(tmp_path)}
    config = common.Config({"targets": {"extra_targets": [extra]}})
    assert [t["name"] for t in common.discover_targets(config)] == ["x"]


def test_latest_run_is_the_newest_not_the_last_name(tmp_path):
    store = common.RunStore(tmp_path)
    for run_id, created in (("z-old", "2026-01-01"), ("a-new", "2026-12-01")):
        run = common.new_run(run_id, [], [])
        run["created_at"] = f"{created}T00:00:00+00:00"
        store.save(run)
    assert store.latest_run_id() == "a-new"
