import httpx
from core.config import settings
from core.logger import get_logger
from memory.vector_db import memory

log = get_logger("ORCHESTRATOR")

class AIService:
    def __init__(self):
        # Usando a versão v1 para maior estabilidade
        self.base_url = f"https://generativelanguage.googleapis.com/v1/models/{settings.MODEL_NAME}:generateContent"

    async def ask_agent(self, agent_role, prompt):
        log.info(f"Solicitando resposta do Agente [{agent_role}]...")
        
        url = f"{self.base_url}?key={settings.API_KEY}"
        payload = {
            "contents": [{"parts": [{"text": f"Você é um {agent_role}. {prompt}"}]}]
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, json=payload, timeout=40.0)
                response.raise_for_status()
                result = response.json()
                
                answer = result['candidates'][0]['content']['parts'][0]['text']
                memory.store(agent_role, answer, {"type": "ai_response"})
                return answer
            except Exception as e:
                log.error(f"Erro na chamada da IA: {e}")
                if hasattr(e, 'response'):
                    log.error(f"Detalhes do erro: {e.response.text}")
                return None

orchestrator = AIService()
