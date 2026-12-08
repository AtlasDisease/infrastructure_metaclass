# --- _InfrastructureCategory Type --- #

class _InfrastructureCategory(type):
    def __call__(cls, *args, **kwargs):
        # Only Infrastructure() looks for type; Fort(), Port(), Airport() are called normally
        if cls is not Infrastructure:
            return super().__call__(*args, **kwargs)
        
##        type = "Infrastructure"
        strict = kwargs.pop("strict", False)
##        if "type" in kwargs:
##            type = kwargs.pop("type")
        type = kwargs.pop("type", "Infrastructure")
        if len(args) > 1:
            type, args = args[1], args[:1] + args[2:] # remove 2nd positional arg

        if type not in Infrastructure._registry and strict:
            raise ValueError(
                f"Unknown type {type!r}; known: {sorted(Infrastructure._registry)}. "
                f"Pass strict=False to create a generic Infrastructure with this type.")
        
        cls =  Infrastructure._registry.get(type, Infrastructure)  
        obj = super().__call__(*args, **kwargs)
        if type is not None:
            obj.type = type
        return obj


# --- Infrastructure Class --- #

class Infrastructure(metaclass=_InfrastructureCategory):
    _registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        name = cls.__name__.title()
        if name not in Infrastructure._registry:
            Infrastructure._registry[name] = cls
            
##        if name in Infrastructure._registry:
##            raise ValueError(f"type {name!r} already registered by {Infrastructure._registry[name].__module__}")
##        Infrastructure._registry[name] = cls

    @property
    def level(self) -> int:
        return self._level

    def __init__(self, name: str, level: int = 0, strict: bool = False):
        self.name = name
        self._level = level

    def __str__(self) -> str:
        if "The" in self.name:
            return self.name
        
        type = getattr(self, "type", self.__class__.__name__)
        return f"{type} {self.name}"
