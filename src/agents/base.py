from core.orchestrator import orchestrator
from core.logger import get_logger

log = get_logger("AGENT_BASE")

class SynapseAgent:
    def __init__(self, role, instructions):
        self.role = role
        self.instructions = instructions

    async def execute_task(self, task_description):
        full_prompt = f"{self.instructions}\n\nTarefa Atual: {task_description}"
        response = await orchestrator.ask_agent(self.role, full_prompt)
        return response

# Definição da Equipe Core
class Strategist(SynapseAgent):
    def __init__(self):
        super().__init__(
            role="Estrategista de Negócios",
            instructions="Sua meta é focar em ROI, mercado e conversão. Seja analítico e prático."
        )

class Developer(SynapseAgent):
    def __init__(self):
        super().__init__(
            role="Engenheiro de Software",
            instructions="Seu foco é código limpo, arquitetura e performance. Responda com lógica técnica."
        )
