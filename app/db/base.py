import importlib
import pkgutil
from pathlib import Path
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

def load_all_models() -> None:
    """
    Auto-importa cualquier módulo que termine en `.models` dentro de `app.modules`
    para registrar todas las tablas en Base.metadata.
    """
    from app import modules  # paquete
    pkg_path = Path(modules.__file__).parent

    prefix = modules.__name__ + "."
    for _, name, _ in pkgutil.walk_packages([str(pkg_path)], prefix):
        if name.endswith(".models"):
            importlib.import_module(name)
