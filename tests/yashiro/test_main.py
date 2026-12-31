from __future__ import annotations

import runpy
from typing import TYPE_CHECKING
from unittest import mock

from yashiro import __main__

if TYPE_CHECKING:
    from collections.abc import Callable
    from pathlib import Path

    import pytest


@mock.patch(
    "yashiro.__main__.parse_args",
    new=mock.MagicMock(
        return_value=mock.MagicMock(
            template="/path/to/template", mapping="/path/to/mapping", strict=True
        )
    ),
)
@mock.patch("yashiro.__main__.Command")
def test_clone(mock_command: mock.MagicMock) -> None:
    __main__.main()
    assert mock_command.call_count == 1
    calls = [mock.call("/path/to/template", "/path/to/mapping", strict=True)]
    assert mock_command.call_args_list == calls


def test_module_renders_template(
    data_path: Callable[[str], Path], capsys: pytest.CaptureFixture[str]
) -> None:
    template = data_path("test.template")
    mapping = data_path("test.toml")
    with mock.patch("sys.argv", ["yashiro", str(template), "-m", str(mapping)]):
        runpy.run_path(__main__.__file__, run_name="__main__")

    assert capsys.readouterr().out == "Three cards:\n1. False\n2. 42\n3. missing\n"
