# --- Imports --- #

try:
    from .structures import Infrastructure
    from .builders import Builder
    from .forts import Fort
    from .ports import Port
    from .airports import Airport
except ImportError:
    from structures import Infrastructure
    from builders import Builder
    from forts import Fort
    from ports import Port
    from airports import Airport

__all__ = ("Infrastructure", "Builder", "Fort", "Port", "Airport")


 # --- Main --- #

if __name__ == "__main__":
    fort_dict = {"name": "Alamo Mission", "level": 1}
    port_dict = {"name": "Victoria", "level": 3}
    airport_dict = {"name": "Austin-Bergstrom", "level": 4}
    infrastructure_dict = {"name": "Sabine", "type": "Bunker", "level": 2}
    
    builder = Builder("American Infrastructure")
    infrastructure = Infrastructure(**infrastructure_dict)
    fort = builder.build(Infrastructure, "The Alamo", "Fort", 1) #Infrastructure("The Alamo", "Fort", 1)
    port = builder.build(Infrastructure, "Houston", "Port", 5) #Infrastructure("Houston", "Port", 5)
    airport = builder.build(Infrastructure, "Hobby", "Airport", 5) #Infrastructure("Hobby", "Airport", 5)
    
    fort2 = builder.build(Fort, "The Alamo", 1) #Fort("The Alamo", 1)
    port2 = builder.build(Port, "Houston", 5) #Port("Houston", 5)
    airport2 = builder.build(Airport, "Hobby", 5) #Airport("Hobby", 5)

    infrastructure2 = builder.build(Infrastructure, "Sabine", "Bunker")
    infrastructure3 = builder.build(Infrastructure, "Teron", "Fort", 1)

    fort3 = Fort(**fort_dict)
    port3 = Port(**port_dict)
    airport3 = Airport(**airport_dict)
    infrastructure4 = Infrastructure.from_object(fort)
    infrastructure5 = Infrastructure.from_object(port)
    infrastructure6 = Infrastructure.from_object(airport)

    objs = (infrastructure, fort, fort2, port, port2, airport, airport2,
            infrastructure2, infrastructure3, fort3, infrastructure4,
            port3, infrastructure5, airport3, infrastructure6)
    for obj in objs:
        print(obj, repr(obj), hasattr(obj, "__dict__"), sep="\t")
    print(f"{fort:#}")
    
##    fort3 = Infrastructure("The Alamo", "Z")            # ValueError: Unknown kind 'Z'; known: ['Fort']
##    print(fort3)
