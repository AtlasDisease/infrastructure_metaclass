# --- Imports --- #

try:
    from .structures import Infrastructure
    from .forts import Fort
    from .ports import Port
    from .airports import Airport
except ImportError:
    from structures import Infrastructure
    from forts import Fort
    from ports import Port
    from airports import Airport

__all__ = ("Infrastructure", "Fort", "Port", "Airport")


 # --- Main --- #

if __name__ == "__main__":
    infrastructure = Infrastructure("Sabine", "Bunker", strict=False)
    fort = Infrastructure("The Alamo", "Fort", 1) # Fort with level=1 (remaining args pass straight through)
    port = Infrastructure("Houston", "Port", 5)
    airport = Infrastructure("Hobby", "Airport", 5)
    
    fort2 = Fort("The Alamo", 1) # Fort with level=1, and the 2nd argument here is just extra
    port2 = Port("Houston", 5)
    airport2 = Airport("Hobby", 5)
    
    print(infrastructure, repr(infrastructure), sep="\t")
    print(fort, repr(fort), sep="\t")
    print(fort2, repr(fort2), sep="\t")
    print(port, repr(port), sep="\t")
    print(port2, repr(port2), sep="\t")
    print(airport, repr(airport), sep="\t")
    print(airport2, repr(airport2), sep="\t")
    
##    fort3 = Infrastructure("The Alamo", "Z")            # ValueError: Unknown kind 'Z'; known: ['Fort']
##    print(fort3)
