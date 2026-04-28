from typing import Callable, List

from actionweaver import Action
from actionweaver.utils.pydantic_utils import create_pydantic_model_from_func


def action_from_tool(
    tool,
    name=None,
    description=None,
    decorators: List[Callable[..., None]] = [],
    stop=False,
):
    pass
