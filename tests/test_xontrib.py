def test_it_loads(load_xontrib):
    load_xontrib("pm")


def test_pm_shows_current_executables(load_xontrib, xonsh_session, tmp_path):
    first = tmp_path / "first env"
    second = tmp_path / "second env"
    for directory in (first, second):
        directory.mkdir()
        for name in ("brew", "pip"):
            executable = directory / name
            executable.touch(mode=0o755)

    xonsh_session.env["PATH"] = [str(first)]
    load_xontrib("pm")
    assert "brew-install" in xonsh_session.aliases
    for directory in (first, second):
        xonsh_session.env["PATH"] = [str(directory)]
        output = xonsh_session.subproc_captured_stdout(["pm"])
        assert output.splitlines() == [
            f"brew  {directory / 'brew'}",
            f"pip   {directory / 'pip'}",
        ]

    xonsh_session.env["PATH"] = [str(tmp_path)]
    assert not xonsh_session.subproc_captured_stdout(["pm"]).strip()
