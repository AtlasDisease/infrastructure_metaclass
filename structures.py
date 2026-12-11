__all__ = ("Infrastructure",)


# --- _InfrastructureBuilder Type --- #

class _InfrastructureBuilder(type):
    """Specialized builder for Infrastructure objects and its subclasses"""
    def __call__(cls, *args, **kwargs):
        # Only Infrastructure() looks for type; Fort(), Port(), Airport() are called normally
        if cls is not Infrastructure:
            return super().__call__(*args, **kwargs)
        
        type = kwargs.pop("type", "Infrastructure")
        if len(args) > 1: #If type is not given, use the 2nd argument
            type, args = args[1], args[:1] + args[2:]

        if type not in Infrastructure._registry and Infrastructure.strict:
            raise ValueError(
                f"Unknown type {type!r}; known: {sorted(Infrastructure._registry)}. "
                f"Pass strict=False to create a generic Infrastructure with this type.")
        
        cls =  Infrastructure._registry.get(type, Infrastructure)  
        obj = super().__call__(*args, **kwargs)
        if type is not None:
            obj.type = type
        return obj


# --- Infrastructure Class --- #

class Infrastructure(metaclass=_InfrastructureBuilder):
    """Generic Infrastructure object"""
    __slots__ = ("name", "level", "type")
    _registry = {}
    strict = False #A setting that should be set before use of the class

    @classmethod
    def from_object(cls, obj) -> Self:
        """Converts an object to the generic Infrastructure object"""
        if cls is Infrastructure:
            return cls(obj.name, obj.__class__.__name__, obj.level)
        return cls(obj.name, obj.level)

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        name = cls.__name__.title()
        Infrastructure._registry[name] = cls  #Override outputted class, if package user creates a custom class that we previously defined - BB

    def __init__(self, name: str, level: int = 0):
        self.name = name
        self.level = level

    def __repr__(self) -> str:
        if not hasattr(self, "type"):
            return f"{self.__class__.__name__}(name={self.name}, level={self.level})"
        return f"{self.__class__.__name__}(name={self.name}, type={self.type}, level={self.level})"

    def __str__(self) -> str: 
        if "The" in self.name:
            return self.name
        
        type = self.type
        if type == "Fort" or type == "Port":
            return f"{type} {self.name}"
        return f"{self.name} {type}"

    def __format__(self, format_spec="") -> str:
        if "#" in format_spec:
            return f"{self.type} of {self.name}"
        return str(self)

    def __int__(self) -> int:
        return self.level

    @property
    def type(self) -> str:
        return getattr(self, "_type", self.__class__.__name__)
