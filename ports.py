# --- Imports --- #

try:
    from .structures import Infrastructure
except ImportError:
    from structures import Infrastructure

__all__ = ("Port",)


# --- Port Class --- #

class Port(Infrastructure):
    """A Port object"""
    __slots__ = ("name", "_level", "type")
    pass
