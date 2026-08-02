import pytest
from unittest.mock import patch, MagicMock
from orchestrator.memory import SharedMemory
from orchestrator.core import Orchestrator, Agent

def test_shared_memory():
    mem = SharedMemory(":memory:")
    mem.add_message("AgentA", "assistant", "Hello")
    messages = mem.get_messages()
    assert len(messages) == 1
    assert messages[0]["agent_name"] == "AgentA"
    assert messages[0]["content"] == "Hello"
    
    mem.set_state("score", 100)
    assert mem.get_state("score") == 100

@patch("orchestrator.core.litellm.completion")
def test_agent_step(mock_completion):
    mock_resp = MagicMock()
    mock_resp.choices = [MagicMock()]
    mock_resp.choices[0].message.content = "I am ready."
    mock_completion.return_value = mock_resp
    
    mem = SharedMemory(":memory:")
    agent = Agent("Worker", "You do work.", mem)
    
    reply = agent.step("Do this task.")
    assert reply == "I am ready."
    
    # Check that memory recorded it
    messages = mem.get_messages()
    assert len(messages) == 2 # 1 from user (task), 1 from agent (reply)
    assert messages[0]["agent_name"] == "Worker"
    assert messages[1]["agent_name"] == "User"
