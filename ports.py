# --- Imports --- #

try:
    from .structures import Infrastructure
except ImportError:
    from structures import Infrastructure

__all__ = ("Port",)


# --- Port Class --- #

class Port(Infrastructure):
    pass
