# --- Imports --- #

try:
    from .structures import Infrastructure
except ImportError:
    from structures import Infrastructure

__all__ = ("Fort",)


# --- Fort Class --- #

class Fort(Infrastructure):
    pass
