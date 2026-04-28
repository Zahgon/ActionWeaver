from typing import List

from actionweaver.actions import Action
from actionweaver.actions.factories.function import action
from actionweaver.utils.pydantic_utils import create_pydantic_model_from_func


def repeat(
    act: Action, name: str = None, description: str = None, reducer=None
) -> Action:
    pass
