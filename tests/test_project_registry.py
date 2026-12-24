"""A project-local command (.tu/registry.json) can be run, shown and completed,
as it is listed."""

import sys

import pytest

from tu import api, repl
from tu.cli import main
from tu.completion import get_completion_candidates
from tu.models import RegisteredCommand
from tu.exceptions import RegistryCorruptedError, UnknownCommandError
from tu.registry import load_registry, save_registry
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


def _global(temp_registry, *names, target=sys.executable):
    commands = {n: RegisteredCommand(name=n, type="shell", target=target) for n in names}
    save_registry(commands, temp_registry)


CHANGES = [
    lambda name: api.unregister_command(name),
    lambda name: api.rename_command(name, "new"),
]


@pytest.mark.parametrize("change", CHANGES)
@pytest.mark.parametrize("names", [(), ("local:say",)])
def test_a_project_command_is_not_unregistered_or_renamed(
    tmp_path, monkeypatch, temp_registry, change, names
):
    _project(tmp_path, monkeypatch, temp_registry)
    _global(temp_registry, *names)
    with pytest.raises(UnknownCommandError, match="outside the project") as refused:
        change("local:say")
    file = tmp_path / "proj" / ".tu" / "registry.json"
    assert str(file) in str(refused.value)
    assert list(load_registry(temp_registry)) == list(names)
    assert list(load_registry(file)) == ["local:say"]


@pytest.mark.parametrize("change", CHANGES)
def test_other_commands_are_changed_from_the_project(tmp_path, monkeypatch, temp_registry, change):
    _project(tmp_path, monkeypatch, temp_registry)
    _global(temp_registry, "x", "local:say")
    change("x")
    assert "x" not in load_registry(temp_registry)
    monkeypatch.chdir(tmp_path)  # outside the project, the global command is the one
    api.unregister_command("local:say")
    assert "local:say" not in load_registry(temp_registry)


def test_the_global_registry_may_be_the_file_of_the_project(tmp_path, monkeypatch, temp_registry):
    _project(tmp_path, monkeypatch, temp_registry)
    file = tmp_path / "proj" / ".tu" / "registry.json"
    monkeypatch.setattr("tu.registry.get_registry_path", lambda: file)
    api.rename_command("local:say", "say")
    api.unregister_command("say")
    assert load_registry(file) == {}


def test_a_hidden_command_is_registered_with_a_warning(tmp_path, monkeypatch, temp_registry, capsys):
    _project(tmp_path, monkeypatch, temp_registry)
    assert main(["--register", "--name", "local:say", "echo"]) == 0
    assert "Warning: Here, 'local:say' runs the project's" in capsys.readouterr().err
    assert main(["--register", "--name", "x", "echo"]) == 0
    assert capsys.readouterr().err == ""
    repl.handle_register(["local:say"])
    assert "local:say" in load_registry(temp_registry)


def test_the_command_that_runs_is_validated(tmp_path, monkeypatch, temp_registry, capsys):
    _project(tmp_path, monkeypatch, temp_registry)
    _global(temp_registry, "local:say", target="no-such-command-here")
    file = tmp_path / "proj" / ".tu" / "registry.json"
    local = RegisteredCommand(name="local:say", type="shell", target=sys.executable)
    save_registry({"local:say": local}, file)
    assert main(["--validate", "local:say"]) == 0
    assert main(["--validate"]) == 0
    repl.handle_validate(["local:say"])
    assert "invalid" not in capsys.readouterr().out
    monkeypatch.chdir(tmp_path)
    assert main(["--validate", "local:say"]) == 1


@pytest.mark.parametrize("text", ["{", '{"version": 2}', "[]"])
def test_the_message_on_a_registry_that_cannot_be_read_names_it(
    tmp_path, monkeypatch, temp_registry, capsys, text
):
    _project(tmp_path, monkeypatch, temp_registry)
    file = tmp_path / "proj" / ".tu" / "registry.json"
    file.write_text(text)
    with pytest.raises(RegistryCorruptedError) as error:
        load_registry(file)
    assert str(error.value).count(str(file)) == 1
    # the global command is registered all the same
    assert main(["--register", "--name", "x", "echo"]) == 0
    assert str(file) in capsys.readouterr().err
    assert "x" in load_registry(temp_registry)


@pytest.mark.parametrize("change", CHANGES)
def test_a_project_registry_that_cannot_be_read_says_what_to_do(
    tmp_path, monkeypatch, temp_registry, change
):
    _project(tmp_path, monkeypatch, temp_registry)
    _global(temp_registry, "x")
    (tmp_path / "proj" / ".tu" / "registry.json").write_text("{")
    with pytest.raises(RegistryCorruptedError, match="outside the project"):
        change("x")
    assert "x" in load_registry(temp_registry)


def test_the_repl_goes_on_after_a_registry_that_cannot_be_read(
    tmp_path, monkeypatch, temp_registry, capsys
):
    _project(tmp_path, monkeypatch, temp_registry)
    (tmp_path / "proj" / ".tu" / "registry.json").write_text("{")
    lines = iter(["validate x", "exit"])
    monkeypatch.setattr("builtins.input", lambda *_: next(lines))
    assert repl.repl() == 0
    printed = capsys.readouterr()
    assert "Error: Registry file is corrupted" in printed.out
    assert "Traceback" not in printed.out + printed.err
