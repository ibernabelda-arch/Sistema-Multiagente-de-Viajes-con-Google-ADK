from travel_assistant.agent import root_agent


def test_root_agent_name():
    assert root_agent.name == "travel_coordinator_agent"