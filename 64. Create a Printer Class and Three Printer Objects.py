# 64. Create a Printer Class and Three Printer Objects
class Printer:
    def __init__(self, print_capacity, color_type, printer_type):
        self.print_capacity = print_capacity
        self.color_type = color_type
        self.printer_type = printer_type

# Creating three printer objects
printer1 = Printer(20, "Color", "Inkjet")
printer2 = Printer(30, "Mono", "Laser")
printer3 = Printer(15, "Color", "Multifunction")

# Display printer details and object identities
printers = [printer1, printer2, printer3]
for i, printer in enumerate(printers, start=1):
    print(f"\nPrinter {i} Details:")
    print("Print Capacity:", printer.print_capacity, "pages per minute")
    print("Color Type:", printer.color_type)
    print("Printer Type:", printer.printer_type)
    print("Object Identity:", id(printer))