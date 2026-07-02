import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.agent import Agent


def test_agent_initial_stance():
    agent = Agent(name="Test Agent", persona="A test persona.")
    assert agent.stance == 0.5


def test_agent_custom_stance():
    agent = Agent(name="Test Agent", persona="A test persona.", stance=0.2)
    assert agent.stance == 0.2


def test_stance_increases_with_flexible_language():
    agent = Agent(name="Test Agent", persona="A test persona.")
    agent._update_stance("I am willing to compromise and explore alternatives.")
    assert agent.stance > 0.5


def test_stance_decreases_with_rigid_language():
    agent = Agent(name="Test Agent", persona="A test persona.")
    agent._update_stance("I must insist this is non-negotiable and I cannot compromise.")
    assert agent.stance < 0.5


def test_stance_stays_within_bounds():
    agent = Agent(name="Test Agent", persona="A test persona.", stance=0.95)
    for _ in range(10):
        agent._update_stance("willing flexible explore compromise understand")
    assert agent.stance <= 1.0


def test_update_reputation_stores_value():
    agent = Agent(name="Test Agent", persona="A test persona.")
    agent.update_reputation("Other Agent", 0.7)
    assert agent.reputation["Other Agent"] == 0.7


def test_memory_starts_empty():
    agent = Agent(name="Test Agent", persona="A test persona.")
    assert agent.short_term_memory == []