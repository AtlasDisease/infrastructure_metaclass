# --- Imports --- #

try:
    from .structures import Infrastructure
except ImportError:
    from structures import Infrastructure

__all__ = ("Airport",)


# --- Airport Class --- #

class Airport(Infrastructure):
    """An Airport object"""
    __slots__ = ("name", "_level", "type")
    pass
