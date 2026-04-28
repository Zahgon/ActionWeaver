from __future__ import annotations

import logging
from typing import Any, Callable, Dict, List, Optional

from openai import AzureOpenAI, OpenAI

from actionweaver.telemetry import traceable
from actionweaver.utils import DEFAULT_ACTION_SCOPE


class ActionException(Exception):
    pass


class Action:
    def __init__(
        self,
        name,
        function,
        pydantic_model,
        stop=False,  # TODO: move all `stop` argument, self.orch in chat.completions.create
        decorators: List[Callable[..., None]] = [],
        description=None,
        logger=None,
        logging_metadata: Optional[dict] = None,
        logging_level=logging.INFO,
    ):
        pass

    def json_schema(self):
        return self.pydantic_model.model_json_schema()

    def invoke(
        self,
        client=None,
        force=True,
        logger=None,
        token_usage_tracker=None,
        *args,
        **kwargs,
    ):
        pass

    def get_function_details(self):
        pass

    def bind(self, instance) -> InstanceAction:
        pass

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        pass

    def __get__(self, instance, owner) -> InstanceAction:
        """

        Note:
            The `__get__` method is a descriptor method that is called when the action is accessed from an instance.
            It returns an instance-specific action method that is bound to the given instance.
        """
        pass

    def __hash__(self) -> int:
        pass

    def __eq__(self, other):
        pass

    def __str__(self):
        pass


class InstanceAction(Action):
    def __init__(
        self,
        name,
        function,
        pydantic_model,
        logger=None,
        stop=False,
        instance=None,
    ):
        super().__init__(name, function, pydantic_model, stop=stop, logger=logger)
        self.instance = instance
        self.pydantic_model = pydantic_model

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        pass


class ActionHandlers:
    def __init__(self, *args, **kwargs):
        self.name_to_action: Dict[str, Action] = {}

    def contains(self, name) -> bool:
        return name in self.name_to_action

    @classmethod
    def from_actions(cls, actions):
        pass

    def __len__(self) -> int:
        pass

    def check_orchestration_expr_validity(self, expr):
        pass

    @classmethod
    def merge(cls, *handlers) -> ActionHandlers:
        pass

    def __getitem__(self, key) -> Action:
        pass
