# tests/unit/test_base_agent.py
# Unit tests for base agent framework

import pytest
from agents.core import BaseAgent, AgentStatus, AgentRegistry
from typing import Any, Dict


class ConcreteAgent(BaseAgent):
    """Concrete implementation for testing"""
    
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        return {"status": "success", "input": input_data}
    
    def validate_input(self, input_data: Dict[str, Any]) -> bool:
        return isinstance(input_data, dict)


class TestBaseAgent:
    
    def test_agent_initialization(self):
        agent = ConcreteAgent("test_1", "Test Agent", "A test agent")
        assert agent.agent_id == "test_1"
        assert agent.name == "Test Agent"
        assert agent.status == AgentStatus.IDLE
    
    def test_agent_execution(self):
        agent = ConcreteAgent("test_1", "Test Agent")
        result = agent.execute({"test": "data"})
        assert result["status"] == "success"
    
    def test_agent_metadata(self):
        agent = ConcreteAgent("test_1", "Test Agent")
        metadata = agent.get_metadata()
        assert metadata["id"] == "test_1"
        assert metadata["name"] == "Test Agent"
        assert "created_at" in metadata


class TestAgentRegistry:
    
    def test_register_agent(self):
        registry = AgentRegistry()
        agent = ConcreteAgent("test_1", "Test Agent")
        registry.register(agent)
        
        retrieved = registry.get_agent("test_1")
        assert retrieved is not None
        assert retrieved.agent_id == "test_1"
    
    def test_unregister_agent(self):
        registry = AgentRegistry()
        agent = ConcreteAgent("test_1", "Test Agent")
        registry.register(agent)
        registry.unregister("test_1")
        
        retrieved = registry.get_agent("test_1")
        assert retrieved is None
    
    def test_list_agents(self):
        registry = AgentRegistry()
        agent1 = ConcreteAgent("test_1", "Agent 1")
        agent2 = ConcreteAgent("test_2", "Agent 2")
        
        registry.register(agent1)
        registry.register(agent2)
        
        agents = registry.list_agents()
        assert len(agents) == 2


if __name__ == "__main__":
    pytest.main([__file__])
