# FINANCE TRACK - Documentación Técnica

## 📋 Índice
1. [Descripción General](#descripción-general)
2. [Arquitectura del Sistema](#arquitectura-del-sistema)
3. [Patrones de Diseño](#patrones-de-diseño)
4. [Principios SOLID](#principios-solid)
5. [Instalación y Configuración](#instalación-y-configuración)
6. [Guía de Uso](#guía-de-uso)

---

## 📖 Descripción General

**Finance Track** es un sistema de gestión financiera personal desarrollado con Python y Flask que implementa 6 patrones de diseño y principios SOLID para garantizar una arquitectura robusta, mantenible y escalable.

### Características Principales
- ✅ Gestión de múltiples cuentas bancarias
- ✅ Registro de ingresos, gastos y transferencias
- ✅ Categorización de transacciones
- ✅ Generación de reportes financieros
- ✅ Exportación a Excel con formato profesional
- ✅ Funcionalidad Undo/Redo
- ✅ Notificaciones automáticas

### Stack Tecnológico
- **Backend**: Python 3.11+, Flask 3.0.0
- **Base de Datos**: SQLite3
- **Seguridad**: bcrypt 4.1.2
- **Exportación**: openpyxl 3.1.2
- **Frontend**: HTML5, CSS3, Jinja2

---

## 🏗️ Arquitectura del Sistema

### Arquitectura MVC (Model-View-Controller)

```
┌─────────────────────────────────────────────────────────┐
│                    ARQUITECTURA MVC                      │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────┐      ┌──────────────┐      ┌──────────┐  │
│  │   VIEW   │◄─────│  CONTROLLER  │─────►│  MODEL   │  │
│  │ (HTML)   │      │   (Flask)    │      │ (Domain) │  │
│  └──────────┘      └──────────────┘      └──────────┘  │
│                            │                     │       │
│                            ▼                     ▼       │
│                    ┌──────────────┐      ┌──────────┐  │
│                    │   Services   │      │Repository│  │
│                    └──────────────┘      └──────────┘  │
│                                                 │        │
│                                                 ▼        │
│                                          ┌──────────┐   │
│                                          │ Database │   │
│                                          └──────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Estructura de Capas

#### 1. **Capa de Dominio** (`app/domain/`)
Contiene la lógica de negocio pura, independiente de frameworks:
- **Models**: Entidades del negocio (Usuario, Cuenta, Transacción)
- **Services**: Lógica de negocio (TransaccionService, ReporteService)
- **Repositories**: Interfaces de acceso a datos
- **Patterns**: Implementaciones de patrones (Observer, Strategy, Command, Decorator)

#### 2. **Capa de Infraestructura** (`app/infrastructure/`)
Implementaciones técnicas y acceso a datos:
- **Repositories**: Implementaciones concretas con SQLite
- **Factories**: Creación de objetos (Factory Pattern)

#### 3. **Capa de Presentación** (`app/web/`)
Interfaz de usuario y manejo de peticiones HTTP:
- **Controllers**: Lógica de controladores Flask
- **Views**: Templates HTML con Jinja2
- **Routes**: Configuración de rutas

---

## 🎨 Patrones de Diseño

### 1. Singleton Pattern (Creacional)

**Ubicación**: `config/database.py`

**Propósito**: Garantizar una única instancia de configuración de base de datos.

**Implementación**:
```python
class DatabaseConfig:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls, db_path='finance_track.db'):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialize(db_path)
        return cls._instance
```

**Beneficios**:
- ✅ Thread-safe con double-checked locking
- ✅ Una sola conexión a la base de datos
- ✅ Gestión centralizada de recursos

---

### 2. Factory Pattern (Creacional)

**Ubicación**: `app/infrastructure/factories/repository_factory.py`

**Propósito**: Centralizar la creación de repositorios.

**Implementación**:
```python
class RepositoryFactory:
    def create_usuario_repository(self) -> IUsuarioRepository:
        return UsuarioRepository()
    
    def create_cuenta_repository(self) -> ICuentaRepository:
        return CuentaRepository()
```

**Uso**:
```python
factory = RepositoryFactory()
cuenta_repo = factory.create_cuenta_repository()
```

**Beneficios**:
- ✅ Desacoplamiento (DIP)
- ✅ Fácil cambio de implementaciones
- ✅ Centralización de lógica de creación

---

### 3. Observer Pattern (Comportamiento)

**Ubicación**: `app/domain/observers/`

**Propósito**: Notificar automáticamente cuando ocurren transacciones.

**Componentes**:
```python
# Subject
class TransactionSubject:
    def attach(self, observer: TransactionObserver)
    def notify(self, transaccion)

# Observers
- BudgetObserver: Verifica límites de presupuesto
- NotificationObserver: Registra notificaciones
```

**Flujo**:
```
Transacción creada → notify() → Observers actualizados
```

**Beneficios**:
- ✅ Desacoplamiento entre eventos y reacciones
- ✅ Fácil agregar nuevos observers (OCP)
- ✅ Notificaciones automáticas

---

### 4. Strategy Pattern (Comportamiento)

**Ubicación**: `app/domain/strategies/`

**Propósito**: Algoritmos intercambiables para generación de reportes.

**Estrategias**:
```python
class ReportStrategy(ABC):
    @abstractmethod
    def generate_report(self, data) -> Dict

# Implementaciones:
- MonthlyReportStrategy: Reporte mensual
- CategoryReportStrategy: Reporte por categorías
- AccountReportStrategy: Reporte de cuentas
```

**Uso**:
```python
strategy = MonthlyReportStrategy(transaccion_repo, cuenta_repo)
reporte = strategy.generate_report(usuario_id)
```

**Beneficios**:
- ✅ Algoritmos intercambiables en runtime
- ✅ Fácil agregar nuevos reportes (OCP)
- ✅ Código limpio (SRP)

---

### 5. Command Pattern (Comportamiento)

**Ubicación**: `app/domain/commands/`

**Propósito**: Encapsular operaciones como objetos con undo/redo.

**Componentes**:
```python
class TransactionCommand(ABC):
    @abstractmethod
    def execute(self)
    
    @abstractmethod
    def undo(self)

# Comandos:
- RegisterIncomeCommand
- RegisterExpenseCommand
- TransferCommand

# Invoker:
class CommandInvoker:
    def execute_command(self, command)
    def undo_last_command()
    def redo_last_command()
```

**Beneficios**:
- ✅ Funcionalidad undo/redo
- ✅ Historial de operaciones
- ✅ Desacoplamiento

---

### 6. Decorator Pattern (Estructural)

**Ubicación**: `app/domain/decorators/`

**Propósito**: Agregar funcionalidades dinámicamente.

**Contextos de Uso**:

#### A) Decoradores de Transacciones
```python
- ValidationDecorator: Valida datos
- LoggingDecorator: Registra operaciones
- AuditDecorator: Auditoría completa
```

#### B) Decoradores de Exportación
```python
- ValidationExportDecorator: Valida antes de exportar
- LoggingExportDecorator: Registra exportaciones
- CompressionExportDecorator: Comprime archivos
```

**Cadena de Decoradores**:
```python
base = ExcelExportService()
validated = ValidationExportDecorator(base)
logged = LoggingExportDecorator(validated)
# Funcionalidad completa sin modificar el servicio base
```

**Beneficios**:
- ✅ Extensión sin modificación (OCP)
- ✅ Composición flexible
- ✅ Responsabilidad única (SRP)

---

## 🎯 Principios SOLID

### S - Single Responsibility Principle
**Aplicación**: Cada clase tiene una única responsabilidad.

**Ejemplos**:
- `Usuario.py`: Solo gestión de datos de usuario
- `UsuarioRepository.py`: Solo persistencia
- `ValidationDecorator.py`: Solo validación

---

### O - Open/Closed Principle
**Aplicación**: Abierto para extensión, cerrado para modificación.

**Ejemplos**:
- Nuevos reportes sin modificar `ReporteService` (Strategy)
- Nuevas funcionalidades sin modificar servicios (Decorator)
- Nuevos observers sin modificar `TransactionSubject`

---

### L - Liskov Substitution Principle
**Aplicación**: Subclases sustituyen a clases base sin romper funcionalidad.

**Ejemplos**:
- Cualquier `ReportStrategy` funciona en `ReporteService`
- Cualquier `TransactionCommand` se ejecuta por `CommandInvoker`

---

### I - Interface Segregation Principle
**Aplicación**: Interfaces específicas, no generales.

**Ejemplos**:
- `IUsuarioRepository`: Solo métodos de usuario
- `ICuentaRepository`: Solo métodos de cuenta
- `TransactionObserver`: Solo método `update()`

---

### D - Dependency Inversion Principle
**Aplicación**: Depender de abstracciones, no de implementaciones.

**Ejemplos**:
```python
# ✅ BIEN
class TransaccionService:
    def __init__(self, repo: ITransaccionRepository):
        self.repo = repo  # Depende de interfaz

# ❌ MAL
class TransaccionService:
    def __init__(self):
        self.repo = TransaccionRepository()  # Depende de implementación
```

---

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.11 o superior
- pip (gestor de paquetes)

### Pasos de Instalación

1. **Clonar/Descargar el proyecto**
```bash
cd finance_track
```

2. **Crear entorno virtual** (recomendado)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Inicializar base de datos**
```bash
python run.py
# La base de datos se crea automáticamente en el primer arranque
```

5. **Acceder a la aplicación**
```
http://localhost:5000
```

---

## 📖 Guía de Uso

### 1. Registro e Inicio de Sesión
- Crear cuenta de usuario
- Contraseñas hasheadas con bcrypt
- Sesiones seguras con Flask

### 2. Gestión de Cuentas
- Crear múltiples cuentas (Ahorro, Corriente, Efectivo)
- Diferentes monedas
- Ver saldo total (patrimonio)

### 3. Registro de Transacciones
- **Ingresos**: Aumentan el saldo
- **Gastos**: Disminuyen el saldo
- **Transferencias**: Entre cuentas propias
- Categorización opcional
- Funcionalidad Undo/Redo disponible

### 4. Reportes Financieros
- **Reporte Mensual**: Ingresos, gastos, balance
- **Por Categorías**: Distribución de gastos
- **Por Cuentas**: Estado de todas las cuentas

### 5. Exportación a Excel
- Formato profesional con colores
- Validación automática
- Logging de exportaciones
- Archivos en carpeta `exports/`

---

## 📁 Estructura de Archivos Clave

```
finance_track/
├── app/
│   ├── domain/              # Lógica de negocio
│   │   ├── models/          # Entidades
│   │   ├── services/        # Servicios
│   │   ├── observers/       # Observer Pattern
│   │   ├── strategies/      # Strategy Pattern
│   │   ├── commands/        # Command Pattern
│   │   └── decorators/      # Decorator Pattern
│   ├── infrastructure/      # Implementaciones técnicas
│   │   ├── repositories/    # Acceso a datos
│   │   └── factories/       # Factory Pattern
│   └── web/                 # Presentación
│       ├── controllers/     # Controladores Flask
│       └── views/           # Templates HTML
├── config/
│   └── database.py          # Singleton Pattern
├── static/                  # CSS, imágenes
├── exports/                 # Archivos Excel
├── run.py                   # Punto de entrada
└── requirements.txt         # Dependencias
```

---

## 🔒 Seguridad

- **Contraseñas**: Hasheadas con bcrypt (factor 12)
- **Sesiones**: Flask sessions con SECRET_KEY
- **Autenticación**: Decorador `@login_required`
- **Validación**: Entrada validada en decoradores

---

## 🧪 Testing

### Estructura Recomendada
```
tests/
├── unit/
│   ├── test_models.py
│   ├── test_services.py
│   └── test_patterns.py
└── integration/
    ├── test_repositories.py
    └── test_controllers.py
```

### Ventajas para Testing
- ✅ Componentes desacoplados
- ✅ Interfaces claras
- ✅ Fácil crear mocks
- ✅ Inyección de dependencias

---

## 📊 Diagramas

### Flujo de Registro de Transacción
```
Usuario → Controller → TransaccionService → Command
                            ↓
                    CommandInvoker.execute()
                            ↓
                    TransaccionRepository
                            ↓
                        Database
                            ↓
                    notify_observers()
                            ↓
            [BudgetObserver, NotificationObserver]
```

### Flujo de Exportación con Decoradores
```
ExcelExportService (base)
        ↓
ValidationExportDecorator (valida datos)
        ↓
LoggingExportDecorator (registra operación)
        ↓
Archivo Excel generado
```

---

## 🎓 Conclusión

Finance Track demuestra la aplicación práctica de:
- ✅ 6 Patrones de Diseño
- ✅ Principios SOLID
- ✅ Arquitectura MVC
- ✅ Clean Architecture
- ✅ Mejores prácticas de desarrollo

El resultado es una aplicación:
- **Mantenible**: Fácil de modificar
- **Extensible**: Fácil de agregar funcionalidades
- **Testeable**: Componentes desacoplados
- **Escalable**: Preparada para crecer
- **Profesional**: Código limpio y documentado

---

**Versión**: 1.0  
**Autor**: Finance Track Team  
**Licencia**: MIT  
**Última actualización**: Noviembre 2025
