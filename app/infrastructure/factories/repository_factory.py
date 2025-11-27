# Factory Pattern para creación de repositorios (GoF)
# Centraliza la creación de instancias de repositorios
from app.domain.repositories.i_usuario_repo import IUsuarioRepository
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.repositories.i_categoria_repo import ICategoriaRepository
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.infrastructure.persistence.usuario_repo_sql import UsuarioRepositorySQL
from app.infrastructure.persistence.cuenta_repo_sql import CuentaRepositorySQL
from app.infrastructure.persistence.categoria_repo_sql import CategoriaRepositorySQL
from app.infrastructure.persistence.transaccion_repo_sql import TransaccionRepositorySQL
from config.database import db_config


class RepositoryFactory:
    """
    Factory Pattern (GoF) para creación de repositorios
    Ventajas:
    - Centraliza la lógica de creación
    - Facilita cambio de implementaciones
    - Desacopla clientes de implementaciones concretas
    - Cumple con DIP (Dependency Inversion Principle)
    """
    
    @staticmethod
    def create_usuario_repository() -> IUsuarioRepository:
        """Crea una instancia del repositorio de usuarios"""
        return UsuarioRepositorySQL(db_config)
    
    @staticmethod
    def create_cuenta_repository() -> ICuentaRepository:
        """Crea una instancia del repositorio de cuentas"""
        return CuentaRepositorySQL(db_config)
    
    @staticmethod
    def create_categoria_repository() -> ICategoriaRepository:
        """Crea una instancia del repositorio de categorías"""
        return CategoriaRepositorySQL(db_config)
    
    @staticmethod
    def create_transaccion_repository() -> ITransaccionRepository:
        """Crea una instancia del repositorio de transacciones"""
        return TransaccionRepositorySQL(db_config)
    
    @staticmethod
    def create_all_repositories() -> dict:
        """
        Crea todas las instancias de repositorios
        Útil para inyección de dependencias
        """
        return {
            'usuario': RepositoryFactory.create_usuario_repository(),
            'cuenta': RepositoryFactory.create_cuenta_repository(),
            'categoria': RepositoryFactory.create_categoria_repository(),
            'transaccion': RepositoryFactory.create_transaccion_repository()
        }
