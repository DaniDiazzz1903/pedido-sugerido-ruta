"""Permite ejecutar: python -m pedidos historial.json"""
import sys

from pedidos.cli import main

sys.exit(main(sys.argv[1:]))
