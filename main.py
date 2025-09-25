from manager import PowerLabManager
from services.repository_mysql import RepositorioMySQL
from services.metrics import BasicMetricsCalculator
from datetime import date

def main():
    repo = RepositorioMySQL(user="root", password="jason0808", database="powerlab")
    metrics = BasicMetricsCalculator()
    manager = PowerLabManager(repo, metrics)

    while True:
        print("\n--- PowerLab ---")
        print("1. Crear sucursal")
        print("2. Listar sucursales")
        print("3. Crear instructor")
        print("4. Crear cliente")
        print("5. Registrar medición")
        print("0. Salir")
        op = input("Opción: ")

        if op == "1":
            c = input("Código: ")
            p = input("Provincia: ")
            ca = input("Cantón: ")
            co = input("Correo: ")
            t = input("Teléfono: ")
            manager.crear_sucursal(c,p,ca,co,t)
            print("Sucursal creada.")
        elif op == "2":
            sucs = manager.listar_sucursales()
            for s in sucs:
                print(s)
        elif op == "3":
            ced = input("Cédula: ")
            nom = input("Nombre: ")
            tel = input("Teléfono: ")
            cor = input("Correo: ")
            fn = input("Fecha nacimiento (YYYY-MM-DD): ")
            esp = input("Especialidades separadas por coma: ").split(",")
            manager.crear_instructor(ced, nom, tel, cor, fn, esp)
            print("Instructor creado.")
        elif op == "4":
            ced = input("Cédula: ")
            nom = input("Nombre: ")
            tel = input("Teléfono: ")
            cor = input("Correo: ")
            fn = input("Fecha nacimiento (YYYY-MM-DD): ")
            sexo = input("Sexo (M/F): ")
            fi = date.today()
            ced_instr = input("Cédula instructor asignado: ")
            cod_suc = input("Código sucursal: ")
            manager.crear_cliente(ced, nom, tel, cor, fn, sexo, fi, ced_instr, cod_suc)
            print("Cliente creado.")
        elif op == "5":
            ced = input("Cédula cliente: ")
            peso = float(input("Peso: "))
            est = float(input("Estatura: "))
            g = float(input("Grasa %: "))
            m = float(input("Músculo %: "))
            manager.registrar_medicion(ced, peso, est, g, m)
            print("Medición registrada.")
        elif op == "0":
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()
