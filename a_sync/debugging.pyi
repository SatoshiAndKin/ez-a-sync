from logging import Logger
from typing import Callable, Final, Literal, NoReturn, ParamSpec, TypeVar

__P = ParamSpec("__P")
__T = TypeVar("__T")

_FIVE_MINUTES: Final[Literal[300]]
logger: Logger

def stuck_coro_debugger(
    fn: Callable[__P, __T],
    logger: Logger = logger,
    interval: int = _FIVE_MINUTES,
) -> Callable[__P, __T]: ...
async def _stuck_debug_task(
    logger: Logger, interval: int, fn: Callable[__P, __T], *args: __P.args, **kwargs: __P.kwargs
) -> NoReturn: ...

__all__ = ["stuck_coro_debugger"]
