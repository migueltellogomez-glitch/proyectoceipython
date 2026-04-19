import os
import sys
from cei_template.Fachadataller import Fachadataller

sys.path.append(os.path.abspath("cei_template"))

def main():
    
    taller = Fachadataller()
    print(taller.get_vehiculos())
    taller.get_grafico().show()
    


if __name__ == '__main__':
    main()
