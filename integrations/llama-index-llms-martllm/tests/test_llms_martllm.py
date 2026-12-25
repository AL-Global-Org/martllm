import os

import pytest
from llama_index.core.base.llms.base import BaseLLM
from llama_index.llms.martllm import MartLLM


def test_llm_class():
    assert BaseLLM.__name__ in [b.__name__ for b in MartLLM.__mro__]


def test_initialization(monkeypatch):
    monkeypatch.delenv("MARTLLM_API_BASE", raising=False)
    llm = MartLLM(model="z-ai/glm-5.3-flash", api_key="test_key")
    assert llm.model == "z-ai/glm-5.3-flash"
    assert llm.api_key == "test_key"
    assert llm.api_base == "https://api.martllm.com/v1"
    assert llm.metadata.is_chat_model


def test_key_from_env(monkeypatch):
    monkeypatch.setenv("MARTLLM_API_KEY", "env_key")
    assert MartLLM().api_key == "env_key"
    assert MartLLM().model == "deepseek/deepseek-v4.1-flash"


def test_missing_key_raises(monkeypatch):
    monkeypatch.delenv("MARTLLM_API_KEY", raising=False)
    with pytest.raises(ValueError):
        MartLLM()


@pytest.mark.skipif(not os.environ.get("MARTLLM_API_KEY"), reason="MARTLLM_API_KEY not set")
def test_live_complete():
    assert str(MartLLM(max_tokens=16).complete("Reply with the word: ok")).strip()
