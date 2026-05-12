from agents.base import Strategist, Developer
from core.logger import get_logger

log = get_logger("WORKFLOW")

class ProjectManager:
    def __init__(self):
        self.strategist = Strategist()
        self.developer = Developer()

    async def run_collaboration(self, idea):
        log.info(f"Iniciando colaboração para a ideia: {idea}")
        
        # 1. O Estrategista analisa a viabilidade
        plan = await self.strategist.execute_task(f"Crie um plano de negócios para: {idea}")
        
        # 2. O Desenvolvedor cria a estrutura técnica baseada no plano
        tech_stack = await self.developer.execute_task(f"Com base neste plano: {plan}, defina a Stack tecnológica ideal.")
        
        return {
            "business_plan": plan,
            "technical_stack": tech_stack
        }

manager = ProjectManager()
