# Command Invoker - Ejecutor de comandos con historial
from app.domain.commands.transaction_command import TransactionCommand
from typing import List


class CommandInvoker:
    """
    Invoker del patrón Command
    Ejecuta comandos y mantiene historial para undo/redo
    """
    
    def __init__(self):
        self._history: List[TransactionCommand] = []
        self._current_index = -1
    
    def execute_command(self, command: TransactionCommand):
        """
        Ejecuta un comando y lo agrega al historial
        """
        result = command.execute()
        
        # Limpiar historial futuro si estamos en medio
        if self._current_index < len(self._history) - 1:
            self._history = self._history[:self._current_index + 1]
        
        # Agregar comando al historial
        self._history.append(command)
        self._current_index += 1
        
        return result
    
    def undo(self) -> bool:
        """
        Deshace el último comando
        Returns:
            True si se deshizo correctamente
        """
        if self._current_index >= 0:
            command = self._history[self._current_index]
            success = command.undo()
            if success:
                self._current_index -= 1
            return success
        return False
    
    def redo(self) -> bool:
        """
        Rehace el comando deshecho
        Returns:
            True si se rehizo correctamente
        """
        if self._current_index < len(self._history) - 1:
            self._current_index += 1
            command = self._history[self._current_index]
            command.execute()
            return True
        return False
    
    def get_history(self) -> List[str]:
        """Obtiene el historial de comandos"""
        return [cmd.get_description() for cmd in self._history]
    
    def can_undo(self) -> bool:
        """Verifica si se puede deshacer"""
        return self._current_index >= 0
    
    def can_redo(self) -> bool:
        """Verifica si se puede rehacer"""
        return self._current_index < len(self._history) - 1
