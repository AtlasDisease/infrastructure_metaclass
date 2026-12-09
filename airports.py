# --- Imports --- #

try:
    from .structures import Infrastructure
except ImportError:
    from structures import Infrastructure

__all__ = ("Airport",)


# --- Airport Class --- #

class Airport(Infrastructure):
    pass
