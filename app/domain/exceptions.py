# Excepciones de dominio


class DomainException(Exception):
    """Excepción base del dominio"""
    pass


class EntityNotFoundException(DomainException):
    """Excepción cuando no se encuentra una entidad"""
    pass


class ValidationException(DomainException):
    """Excepción de validación de datos"""
    pass


class BusinessRuleException(DomainException):
    """Excepción de regla de negocio"""
    pass


class InsufficientFundsException(BusinessRuleException):
    """Excepción cuando no hay fondos suficientes"""
    pass


class BudgetExceededException(BusinessRuleException):
    """Excepción cuando se excede el presupuesto"""
    pass


class DuplicateEntityException(DomainException):
    """Excepción cuando se intenta crear una entidad duplicada"""
    pass
