# Implementación de hash de contraseñas con bcrypt
import bcrypt


class PasswordHasher:
    """Implementación de hash de contraseñas usando bcrypt (SRP)"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Genera un hash de la contraseña (SRP)"""
        if not password:
            raise ValueError("La contraseña no puede estar vacía")
        
        # Generar salt y hash
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """Verifica si una contraseña coincide con su hash (SRP)"""
        if not password or not hashed_password:
            return False
        
        try:
            return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
        except Exception:
            return False
