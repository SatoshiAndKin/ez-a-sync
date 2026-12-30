from typing import Generic

from typing_extensions import Concatenate

from a_sync import TaskMapping
from a_sync._typing import AnyFn, AnyIterable, I, ModifierKwargs, P, T
from a_sync.a_sync import decorator
from a_sync.a_sync.function import ASyncFunction, _ModifiedMixin
from a_sync.a_sync.modifiers.manager import ModifierManager
from a_sync.functools import cached_property_unsafe, update_wrapper

class ASyncDescriptor(_ModifiedMixin, Generic[I, P, T]):
    __wrapped__: AnyFn[Concatenate[I, P], T]
    modifiers: ModifierManager
    field_name: str
    def __init__(
        self,
        _fget: AnyFn[Concatenate[I, P], T],
        field_name: str | None = None,
        **modifiers: ModifierKwargs
    ) -> None: ...
    def __set_name__(self, owner, name) -> None: ...
    def map(
        self, *instances: AnyIterable[I], **bound_method_kwargs: object
    ) -> TaskMapping[I, T]: ...
    all: ASyncFunction[Concatenate[AnyIterable[I], P], bool]
    any: ASyncFunction[Concatenate[AnyIterable[I], P], bool]
    min: ASyncFunction[Concatenate[AnyIterable[I], P], T]
    max: ASyncFunction[Concatenate[AnyIterable[I], P], T]
    sum: ASyncFunction[Concatenate[AnyIterable[I], P], T]
    def __init_subclass__(cls) -> None: ...
