import re

class StudySkill:
    """
    Skill especializada en procesar contenido educativo.
    Pasos: 1. Validar contenido, 2. Limpiar texto, 3. Estructurar resultado.
    """
    
    @staticmethod
    def generate_summary(text: str) -> str:
        # Lógica de resumen simple: extrae las primeras frases significativas
        sentences = re.split(r'[.!?]', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        summary = ". ".join(sentences[:3]) + "." if sentences else "Contenido demasiado corto."
        return f"RESUMEN EJECUTIVO:\n{summary}"

    @staticmethod
    def generate_flashcards(text: str) -> list:
        # Lógica simple: crea Q&A basados en frases del texto
        sentences = re.split(r'[.!?]', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
        
        flashcards = []
        for i, s in enumerate(sentences[:5]):
            flashcards.append({
                "id": i + 1,
                "question": f"¿Cuál es el punto clave en: '{s[:30]}...'?",
                "answer": s
            })
        return flashcards

    def execute(self, content: str, mode: str):
        if not content:
            return {"error": "No hay contenido para procesar"}
        
        if mode == "summary":
            return {"result": self.generate_summary(content)}
        elif mode == "flashcards":
            return {"result": self.generate_flashcards(content)}
        else:
            return {"error": "Modo no soportado"}
