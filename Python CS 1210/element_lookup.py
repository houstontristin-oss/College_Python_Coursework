"""
Homework Week 5 - Cafiero
Tristin Houston
thousto2@uvm.edu

"""

ELEMENTS = (None, "Hydrogen", "Helium", "Lithium", "Beryllium", "Boron",
            "Carbon", "Nitrogen", "Oxygen", "Fluorine", "Neon", "Sodium",
            "Magnesium", "Aluminum", "Silicon", "Phosphorus", "Sulfur",
            "Chlorine", "Argon", "Potassium", "Calcium", "Scandium",
            "Titanium", "Vanadium", "Chromium", "Manganese", "Iron", "Cobalt",
            "Nickel", "Copper", "Zinc", "Gallium", "Germanium", "Arsenic",
            "Selenium", "Bromine", "Krypton", "Rubidium", "Strontium",
            "Yttrium", "Zirconium", "Niobium", "Molybdenum", "Technetium",
            "Ruthenium", "Rhodium", "Palladium", "Silver", "Cadmium", "Indium",
            "Tin", "Antimony", "Tellurium", "Iodine", "Xenon", "Cesium",
            "Barium", "Lanthanum", "Cerium", "Praseodymium", "Neodymium",
            "Promethium", "Samarium", "Europium", "Gadolinium", "Terbium",
            "Dysprosium", "Holmium", "Erbium", "Thulium", "Ytterbium",
            "Lutetium", "Hafnium", "Tantalum", "Tungsten", "Rhenium", "Osmium",
            "Iridium", "Platinum", "Gold", "Mercury", "Thallium", "Lead",
            "Bismuth", "Polonium", "Astatine", "Radon", "Francium", "Radium",
            "Actinium", "Thorium", "Protactinium", "Uranium", "Neptunium",
            "Plutonium", "Americium", "Curium", "Berkelium", "Californium",
            "Einsteinium", "Fermium", "Mendelevium", "Nobelium", "Lawrencium",
            "Rutherfordium", "Dubnium", "Seaborgium", "Bohrium", "Hassium",
            "Meitnerium", "Darmstadtium", "Roentgenium", "Copernicium",
            "Nihonium", "Flerovium", "Moscovium", "Livermorium", "Tennessine",
            "Oganesson")


def lookup_by_name():
    element_name = input("Enter the name of the element: ").capitalize()
    
    if element_name in ELEMENTS:
        atomic_number = ELEMENTS.index(element_name)
        print(f"The atomic number of {element_name} is {atomic_number}")
        
    else:
        print(f"Error. I've never heard of {element_name}!")
        
        

def lookup_by_atomic_number():
    atomic_number = input("Enter the atomic number of the element: ")
    
    
    try:
        atomic_number = int(atomic_number)
        if 1 <= atomic_number < len(ELEMENTS):
            element_name = ELEMENTS[atomic_number]
            print(f"The element with atomic number {atomic_number} if {element_name}")
        else:
            print("Invalid atomic number supplied.")
    except ValueError:
        print("Invalid atomic number supplied.")
        
        
if __name__ == '__main__':
    
    choice = input("Do you wish to look up by element name or by atomic number? (e/n): ")
    
    if choice == 'e':
        lookup_by_name()
    elif choice == 'n':
        lookup_by_atomic_number()
    else:
        print("Invalid choice.  Choose 'e' or 'n' as prompted.")
