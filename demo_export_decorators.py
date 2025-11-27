# Ejemplo de uso del Decorator Pattern para exportaciones

from app.domain.services.excel_export_service import ExcelExportService
from app.domain.decorators.validation_export_decorator import ValidationExportDecorator
from app.domain.decorators.logging_export_decorator import LoggingExportDecorator
from app.domain.decorators.compression_export_decorator import CompressionExportDecorator


def demo_export_decorators():
    """
    Demostración del patrón Decorator aplicado a exportaciones
    """
    
    print("=" * 60)
    print("DECORATOR PATTERN - EXPORT SERVICE")
    print("=" * 60)
    
    # 1. Servicio base
    print("\n1. Servicio base (sin decoradores)")
    base_service = ExcelExportService()
    print("✓ ExcelExportService creado")
    
    # 2. Agregar validación
    print("\n2. Agregar ValidationDecorator")
    validated_service = ValidationExportDecorator(base_service)
    print("✓ Validación agregada")
    
    # 3. Agregar logging
    print("\n3. Agregar LoggingDecorator")
    logged_service = LoggingExportDecorator(validated_service)
    print("✓ Logging agregado")
    
    # 4. Agregar compresión (opcional)
    print("\n4. Agregar CompressionDecorator")
    compressed_service = CompressionExportDecorator(logged_service, compress=True)
    print("✓ Compresión agregada")
    
    # Cadena de decoradores completa
    print("\n" + "=" * 60)
    print("CADENA DE DECORADORES:")
    print("=" * 60)
    print("ExcelExportService")
    print("  → ValidationDecorator (valida datos)")
    print("    → LoggingDecorator (registra operaciones)")
    print("      → CompressionDecorator (comprime archivos)")
    
    print("\n" + "=" * 60)
    print("BENEFICIOS DEL DECORATOR PATTERN:")
    print("=" * 60)
    print("✓ Funcionalidad extensible sin modificar código base")
    print("✓ Composición flexible de comportamientos")
    print("✓ Cumple con OCP (Open/Closed Principle)")
    print("✓ Fácil agregar/quitar decoradores")
    print("✓ Cada decorador tiene una responsabilidad única (SRP)")
    
    return compressed_service


if __name__ == '__main__':
    demo_export_decorators()
