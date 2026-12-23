"""Running a command: what follows its name is passed on untouched, and --subshell
runs it in the given directory."""

import os
import sys

from tu.cli import main


def _registry(monkeypatch, temp_registry):
    monkeypatch.setattr("tu.registry.get_registry_path", lambda: temp_registry)
    monkeypatch.setattr("tu.cli.check_completion_hint", lambda: None)
    monkeypatch.setattr("tu.api.add_history_entry", lambda entry: None)


def test_flags_after_the_command_name_go_to_the_command(temp_registry, monkeypatch, capfd):
    _registry(monkeypatch, temp_registry)
    main(["--register", "--name", "data:export", "--type", "shell", "echo"])
    exit_code = main(["data:export", "--format", "json", "--output", "data.json"])
    assert exit_code == 0
    assert "--format json --output data.json" in capfd.readouterr().out


def test_tu_flags_before_the_command_name_are_still_tus(temp_registry, monkeypatch, capfd):
    _registry(monkeypatch, temp_registry)
    main(["--register", "--name", "greet", "--type", "shell", "echo"])
    assert main(["--dry-run", "greet", "--loud"]) == 0
    out = capfd.readouterr().out
    assert "DRY RUN" in out and "--loud" in out


def test_register_flags_after_the_target_still_register(temp_registry, monkeypatch, capsys):
    _registry(monkeypatch, temp_registry)
    assert main(["--register", "--name", "t2", "echo x", "--tags", "late"]) == 0
    main(["--show", "t2"])
    assert "late" in capsys.readouterr().out


def test_subshell_runs_the_command_in_the_directory(temp_registry, monkeypatch, capfd, tmp_path):
    _registry(monkeypatch, temp_registry)
    print_cwd = f'"{sys.executable}" -c "import os; print(os.getcwd())"'
    main(["--register", "--name", "here", "--type", "shell", print_cwd])
    before = os.getcwd()
    assert main(["--subshell", str(tmp_path), "here"]) == 0
    assert os.path.samefile(capfd.readouterr().out.strip().splitlines()[-1], tmp_path)
    assert os.getcwd() == before


def test_subshell_with_a_missing_directory_is_an_error(temp_registry, monkeypatch, capsys, tmp_path):
    _registry(monkeypatch, temp_registry)
    main(["--register", "--name", "here", "--type", "shell", "pwd"])
    assert main(["--subshell", str(tmp_path / "nope"), "here"]) == 1
    assert "nope" in capsys.readouterr().err
