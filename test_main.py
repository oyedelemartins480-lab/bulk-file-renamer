import pytest
from rename import plan


def test_plan_and_collision(tmp_path):
    (tmp_path / "IMG_1.txt").touch()
    (tmp_path / "IMG_2.txt").touch()
    assert [b.name for _, b in plan(tmp_path, "IMG_", "x-")] == ["x-1.txt", "x-2.txt"]
    with pytest.raises(ValueError):
        plan(tmp_path, r"\d", "")
