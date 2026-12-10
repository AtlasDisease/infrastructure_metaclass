# --- Imports --- #

from dataclasses import dataclass


# --- Builder Class --- #

@dataclass(slots=True)
class Builder:
    """A Builder object, useful for building objects with specialized builders"""
    name: str

    @staticmethod
    def build(cls, *args, **kwargs):
        return cls.__call__(*args, **kwargs)
