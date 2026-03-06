from skills.study_skill import StudySkill

class StudyAgent:
    """
    Agente que coordina la lectura de documentos y su procesamiento educativo.
    Demuestra flujo agéntico al usar herramientas MCP para obtener datos reales.
    """
    
    def __init__(self, read_tool_func):
        self.read_tool = read_tool_func
        self.skill = StudySkill()

    def process_request(self, filename: str, mode: str):
        # 1. Decisión de acción: Invocar la tool de lectura
        # Nota: En un sistema más complejo, esto lo decidiría un LLM
        tool_response = self.read_tool(filename)
        
        if "error" in tool_response:
            return tool_response
        
        # 2. Obtener el contenido crudo desde la tool MCP
        raw_content = tool_response.get("content", "")
        
        # 3. Aplicar la Skill de procesamiento
        processed_data = self.skill.execute(raw_content, mode)
        
        # 4. Enriquecer el resultado final
        return {
            "agent": "study_agent",
            "status": "success",
            "source": filename,
            "mode_applied": mode,
            "data": processed_data.get("result")
        }
