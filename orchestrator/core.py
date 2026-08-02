import litellm
from typing import List, Callable, Dict, Any
from orchestrator.memory import SharedMemory

class Agent:
    def __init__(self, name: str, system_prompt: str, memory: SharedMemory, model: str = "gpt-4o-mini"):
        self.name = name
        self.system_prompt = system_prompt
        self.memory = memory
        self.model = model
        
    def step(self, task: str) -> str:
        """Run a single reasoning step using the shared memory context."""
        # Get past messages from memory to build context
        past_msgs = self.memory.get_messages(limit=50)
        
        messages = [{"role": "system", "content": self.system_prompt}]
        
        for msg in past_msgs:
            # Prefix the agent name to the content so the LLM knows who said what
            messages.append({
                "role": msg["role"], 
                "content": f"[{msg['agent_name']}] {msg['content']}"
            })
            
        # Add the current task
        messages.append({"role": "user", "content": task})
        self.memory.add_message("User", "user", task)
        
        # Call LLM
        response = litellm.completion(
            model=self.model,
            messages=messages
        )
        
        reply = response.choices[0].message.content
        self.memory.add_message(self.name, "assistant", reply)
        return reply

class Orchestrator:
    def __init__(self, memory_path: str = "swarm.db"):
        self.memory = SharedMemory(memory_path)
        self.agents: Dict[str, Agent] = {}
        
    def add_agent(self, name: str, system_prompt: str, model: str = "gpt-4o-mini") -> Agent:
        agent = Agent(name, system_prompt, self.memory, model)
        self.agents[name] = agent
        return agent
        
    def broadcast(self, task: str):
        """Send a task to all agents and let them process it sequentially."""
        responses = {}
        for name, agent in self.agents.items():
            responses[name] = agent.step(task)
        return responses
