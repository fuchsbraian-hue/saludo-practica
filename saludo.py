import sys


def construir_saludo(nombre):
    return f"Hola, {nombre}! Bienvenido/a."


def main():
    if len(sys.argv) < 2:
        print("Uso: python saludo.py <nombre>")
        sys.exit(1)

    nombre = sys.argv[1]
    print(construir_saludo(nombre))


if __name__ == "__main__":
    main()
