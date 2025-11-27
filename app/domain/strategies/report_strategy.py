# Strategy Pattern - Base (GoF)
# Permite intercambiar algoritmos de generación de reportes
from abc import ABC, abstractmethod
from typing import Dict, Any


class ReportStrategy(ABC):
    """
    Strategy Pattern (GoF) - Interfaz base
    Define el contrato para diferentes estrategias de reportes
    """
    
    @abstractmethod
    def generate_report(self, **kwargs) -> Dict[str, Any]:
        """
        Genera un reporte según la estrategia específica
        Returns:
            Dict con los datos del reporte
        """
        pass
