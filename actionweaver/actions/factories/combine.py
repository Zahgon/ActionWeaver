import collections
from typing import List

from actionweaver.actions import Action
from actionweaver.actions.factories.function import action
from actionweaver.utils.pydantic_utils import create_pydantic_model_from_func


def combine(
    acts: List[Action], name: str = None, description: str = None, reducer=None
) -> Action:
    # TODO: make action has a default of None, so the mode can choose to use it or not
    pass
