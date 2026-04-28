from typing import Union

from openai import AzureOpenAI, OpenAI

from actionweaver.llms.azure.chat_loop import create_chat_loop as create_chat_loop_azure
from actionweaver.llms.openai.tools.chat_loop import create_chat_loop


class ActionWeaverLLMClientWrapper:
    def __init__(self, client: Union[OpenAI, AzureOpenAI]):

        pass

    def create(self, *args, **kwargs):
        pass


def wrap(client: Union[OpenAI, AzureOpenAI]):
    pass
