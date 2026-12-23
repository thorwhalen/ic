"""A project-local command (.tu/registry.json) can be run, shown and completed,
as it is listed."""

import sys

from tu.cli import main
from tu.completion import get_completion_candidates
from tu.models import RegisteredCommand
from tu.registry import save_registry
from tu.resolve import resolve_command


def _project(tmp_path, monkeypatch, temp_registry):
    monkeypatch.setattr("tu.registry.get_registry_path", lambda: temp_registry)
    monkeypatch.setattr("tu.cli.check_completion_hint", lambda: None)
    monkeypatch.setattr("tu.api.add_history_entry", lambda entry: None)
    project = tmp_path / "proj"
    (project / ".tu").mkdir(parents=True)
    say = f'"{sys.executable}" -c "print(42)"'
    local = RegisteredCommand(name="local:say", type="shell", target=say, aliases=["ls42"])
    save_registry({"local:say": local}, project / ".tu" / "registry.json")
    monkeypatch.chdir(project)


def test_a_project_command_resolves_by_name_and_alias(tmp_path, monkeypatch, temp_registry):
    _project(tmp_path, monkeypatch, temp_registry)
    assert resolve_command("local:say")[0].name == "local:say"
    assert resolve_command("ls42")[0].name == "local:say"


def test_a_project_command_runs_shows_and_completes(tmp_path, monkeypatch, temp_registry, capfd):
    _project(tmp_path, monkeypatch, temp_registry)
    assert main(["local:say"]) == 0
    assert "42" in capfd.readouterr().out
    assert main(["--show", "local:say"]) == 0
    assert "local:say" in capfd.readouterr().out
    assert "local:say" in get_completion_candidates("local")
