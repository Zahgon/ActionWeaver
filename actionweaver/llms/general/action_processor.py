from typing import Any, Callable, Dict, Optional, Union

ExtractorType = Callable[[str], Dict[str, Any]]


class ActionProcessor:
    def __init__(
        self,
        tools: Optional[Dict[str, Any]] = None,
        custom_extractor: Optional[ExtractorType] = None,
    ) -> None:
        self.tools = tools or {}
        self.dict = {tool.name: tool for tool in tools}
        self.custom_extractor = custom_extractor

    def extract_function(self, text: str) -> Union[Dict[str, Any], None]:
        pass

    def respond(self, text: str):
        pass
