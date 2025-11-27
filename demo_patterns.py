# Ejemplo de uso de todos los patrones de diseño
# Este archivo demuestra cómo usar los 6 patrones implementados

from app.infrastructure.factories.repository_factory import RepositoryFactory
from app.domain.services.transaccion_service import TransaccionService
from app.domain.services.reporte_service import ReporteService
from app.domain.observers.budget_observer import BudgetObserver
from app.domain.observers.notification_observer import NotificationObserver
from app.domain.decorators.validation_decorator import ValidationDecorator
from app.domain.decorators.logging_decorator import LoggingDecorator
from app.domain.decorators.audit_decorator import AuditDecorator


def demo_design_patterns():
    """
    Demostración de los 6 patrones de diseño GoF implementados
    """
    
    print("=" * 60)
    print("DEMOSTRACIÓN DE PATRONES DE DISEÑO EN FINANCE TRACK")
    print("=" * 60)
    
    # 1. SINGLETON PATTERN
    print("\n1. SINGLETON PATTERN - DatabaseConfig")
    print("-" * 60)
    from config.database import DatabaseConfig
    db1 = DatabaseConfig()
    db2 = DatabaseConfig()
    print(f"db1 es db2: {db1 is db2}")  # True - misma instancia
    print("✓ Singleton garantiza una única instancia de configuración")
    
    # 2. FACTORY PATTERN
    print("\n2. FACTORY PATTERN - RepositoryFactory")
    print("-" * 60)
    usuario_repo = RepositoryFactory.create_usuario_repository()
    cuenta_repo = RepositoryFactory.create_cuenta_repository()
    transaccion_repo = RepositoryFactory.create_transaccion_repository()
    categoria_repo = RepositoryFactory.create_categoria_repository()
    print("✓ Factory crea repositorios sin exponer lógica de creación")
    
    # 3. OBSERVER PATTERN
    print("\n3. OBSERVER PATTERN - Transaction Observers")
    print("-" * 60)
    transaccion_service = TransaccionService(transaccion_repo, cuenta_repo)
    
    # Crear observers
    budget_observer = BudgetObserver(transaccion_repo, categoria_repo)
    notification_observer = NotificationObserver()
    
    # Registrar observers
    transaccion_service.attach(budget_observer)
    transaccion_service.attach(notification_observer)
    print("✓ Observers registrados para monitorear transacciones")
    
    # 4. STRATEGY PATTERN
    print("\n4. STRATEGY PATTERN - Report Strategies")
    print("-" * 60)
    reporte_service = ReporteService(transaccion_repo, cuenta_repo, categoria_repo)
    
    # Usar diferentes estrategias
    reporte_service.set_strategy('mensual')
    print("✓ Estrategia 'mensual' establecida")
    
    reporte_service.set_strategy('categoria')
    print("✓ Estrategia 'categoria' establecida")
    
    reporte_service.set_strategy('patrimonio')
    print("✓ Estrategia 'patrimonio' establecida")
    
    # 5. COMMAND PATTERN
    print("\n5. COMMAND PATTERN - Transaction Commands")
    print("-" * 60)
    print("✓ Comandos encapsulan operaciones con undo/redo")
    print(f"  - Puede deshacer: {transaccion_service.puede_deshacer()}")
    print(f"  - Puede rehacer: {transaccion_service.puede_rehacer()}")
    print(f"  - Historial: {transaccion_service.obtener_historial_comandos()}")
    
    # 6. DECORATOR PATTERN
    print("\n6. DECORATOR PATTERN - Service Decorators")
    print("-" * 60)
    
    # Aplicar decoradores en cadena
    decorated_service = transaccion_service
    decorated_service = ValidationDecorator(decorated_service)
    decorated_service = LoggingDecorator(decorated_service)
    decorated_service = AuditDecorator(decorated_service)
    
    print("✓ Decoradores aplicados en cadena:")
    print("  - ValidationDecorator (valida datos)")
    print("  - LoggingDecorator (registra operaciones)")
    print("  - AuditDecorator (auditoría completa)")
    
    print("\n" + "=" * 60)
    print("TODOS LOS PATRONES IMPLEMENTADOS CORRECTAMENTE")
    print("=" * 60)
    
    return {
        'singleton': db1,
        'factory': RepositoryFactory,
        'observer': transaccion_service,
        'strategy': reporte_service,
        'command': transaccion_service.command_invoker,
        'decorator': decorated_service
    }


if __name__ == '__main__':
    demo_design_patterns()
