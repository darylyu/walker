"""Tests for the `walker` command."""

import os
import sys

from walker import __version__, main


def test_version_prints_version_and_skips_dirs(tmp_path, monkeypatch, capsys):
    (tmp_path / "child").mkdir()
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["walker", "--version"])

    main.main()

    assert capsys.readouterr().out == f"walker {__version__}\n"


def test_version_after_command_is_passed_to_command(tmp_path, monkeypatch, capsys):
    (tmp_path / "child").mkdir()
    monkeypatch.chdir(tmp_path)
    script = "import sys; print(sys.argv[1:])"
    monkeypatch.setattr(
        sys, "argv", ["walker", sys.executable, "-c", script, "--version"]
    )

    main.main()

    out = capsys.readouterr().out
    assert "walker: in " in out
    assert f"walker {__version__}" not in out


def test_runs_command_in_each_child_dir_sorted(tmp_path, monkeypatch, capsys):
    for name in ["b", "A", "c"]:
        (tmp_path / name).mkdir()
    (tmp_path / "a_file.txt").write_text("not a dir")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        sys, "argv", ["walker", sys.executable, "-c", "import os; print(os.getcwd())"]
    )

    main.main()

    out = capsys.readouterr().out
    headers = [line for line in out.splitlines() if line.startswith("walker: in ")]
    assert headers == [f"walker: in {tmp_path}/{name}" for name in ["A", "b", "c"]]


def test_returns_to_base_dir(tmp_path, monkeypatch):
    (tmp_path / "child").mkdir()
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["walker", sys.executable, "-c", "pass"])

    main.main()

    assert os.getcwd() == str(tmp_path)


def test_failed_command_prints_error_and_continues(tmp_path, monkeypatch, capsys):
    for name in ["one", "two"]:
        (tmp_path / name).mkdir()
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        sys, "argv", ["walker", sys.executable, "-c", "raise SystemExit(1)"]
    )

    main.main()

    out = capsys.readouterr().out
    assert out.count("ERROR in ") == 2
