import sys
import sysconfig
import typing

import fastmcp
import pytest
from modern_di import Container

from modern_di_fastmcp import setup_di
from tests.dependencies import FINALIZED, Dependencies


@pytest.fixture(autouse=True)
def _clear_finalized() -> typing.Iterator[None]:
    FINALIZED.clear()
    yield
    FINALIZED.clear()


@pytest.fixture
def container() -> Container:
    return Container(groups=[Dependencies])


@pytest.fixture
def mcp(container: Container) -> fastmcp.FastMCP:
    server = fastmcp.FastMCP("test")
    setup_di(server, container)
    return server


@pytest.fixture(scope="session", autouse=True)
def _check_gil_after_tests() -> typing.Iterator[None]:
    yield
    assert (
        sys.version_info < (3, 13) or not sysconfig.get_config_var("Py_GIL_DISABLED") or not sys._is_gil_enabled()  # noqa: SLF001
    ), "GIL was enabled during the test session"
