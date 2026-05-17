# Agent Orchestration
# Coordinates execution of multiple agents

from typing import Dict, List, Any, Optional
from agents.core import BaseAgent, AgentRegistry


class ExecutionPlan:
    """Defines execution flow for agents"""
    
    def __init__(self, plan_id: str):
        self.plan_id = plan_id
        self.steps: List[Dict[str, Any]] = []
        self.dependencies: Dict[str, List[str]] = {}
    
    def add_step(self, agent_id: str, input_spec: Dict[str, Any], 
                 depends_on: Optional[List[str]] = None) -> None:
        """Add execution step"""
        self.steps.append({
            "agent_id": agent_id,
            "input": input_spec,
        })
        if depends_on:
            self.dependencies[agent_id] = depends_on
    
    def get_steps(self) -> List[Dict[str, Any]]:
        """Get execution steps"""
        return self.steps


class AgentOrchestrator:
    """Orchestrates execution of multiple agents"""
    
    def __init__(self, registry: AgentRegistry):
        self.registry = registry
        self.execution_history: List[Dict[str, Any]] = []
    
    def execute_plan(self, plan: ExecutionPlan) -> Dict[str, Any]:
        """Execute an execution plan"""
        results = {}
        
        for step in plan.get_steps():
            agent_id = step["agent_id"]
            agent = self.registry.get_agent(agent_id)
            
            if not agent:
                raise ValueError(f"Agent {agent_id} not found in registry")
            
            # Execute agent
            try:
                result = agent.execute(step["input"])
                results[agent_id] = result
            except Exception as e:
                results[agent_id] = {"error": str(e)}
        
        self.execution_history.append({
            "plan_id": plan.plan_id,
            "results": results,
        })
        
        return results
    
    def get_execution_history(self) -> List[Dict[str, Any]]:
        """Get execution history"""
        return self.execution_history
