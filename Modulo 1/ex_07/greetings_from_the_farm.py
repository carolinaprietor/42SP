import cowsay
import sys

def greeting(name: str) -> None:
  """
  receives a name and prints a greeting
  """
  # seu código
  cowsay.cow(f"Olá {name}")


if len(sys.argv) > 1:  
  name = sys.argv[1]
  greeting(name)
else:
  print("Não possui argumento")