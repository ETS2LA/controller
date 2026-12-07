__version__ = "1.1.2"

from ._controls import Axis, Button
from .controller import Controller, ControllerStats, Latency

__all__ = ["Axis", "Button", "Controller", "ControllerStats", "Latency", "__version__"]