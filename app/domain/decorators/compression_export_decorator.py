# Decorador para compresión de archivos exportados
from app.domain.decorators.export_decorator import ExportServiceDecorator
import zipfile
import os
from typing import Any, List, Dict


class CompressionExportDecorator(ExportServiceDecorator):
    """
    Decorador que comprime los archivos exportados en ZIP
    Útil para exportaciones grandes
    """
    
    def __init__(self, service, compress: bool = True):
        super().__init__(service)
        self.compress = compress
    
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        """Exporta transacciones y comprime si está habilitado"""
        filepath = self._service.export_transactions(transacciones, filename)
        if self.compress:
            return self._compress_file(filepath)
        return filepath
    
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        """Exporta reporte mensual y comprime si está habilitado"""
        filepath = self._service.export_monthly_report(reporte, filename)
        if self.compress:
            return self._compress_file(filepath)
        return filepath
    
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        """Exporta reporte por categorías y comprime si está habilitado"""
        filepath = self._service.export_category_report(categorias, filename)
        if self.compress:
            return self._compress_file(filepath)
        return filepath
    
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        """Exporta reporte de cuentas y comprime si está habilitado"""
        filepath = self._service.export_accounts_report(cuentas, filename)
        if self.compress:
            return self._compress_file(filepath)
        return filepath
    
    def _compress_file(self, filepath: str) -> str:
        """
        Comprime un archivo en formato ZIP
        Args:
            filepath: Ruta del archivo a comprimir
        Returns:
            Ruta del archivo ZIP creado
        """
        zip_filepath = filepath.replace('.xlsx', '.zip')
        
        with zipfile.ZipFile(zip_filepath, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(filepath, os.path.basename(filepath))
        
        # Eliminar archivo original
        os.remove(filepath)
        
        print(f"[COMPRESSION] Archivo comprimido: {zip_filepath}")
        return zip_filepath
