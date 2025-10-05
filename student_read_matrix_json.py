#copia este script en el HackerRank del ejercicio 2
import sys
import json


raw_input = sys.stdin.read()
data = json.loads(raw_input)


matrix_1 = {
    "start": data["MatrixA"]["start"],
    "end": data["MatrixA"]["end"],
    "matrix": data["MatrixA"]["matrix"]
}

matrix_2 = {
    "start": data["MatrixB"]["start"],
    "end": data["MatrixB"]["end"],
    "matrix": data["MatrixB"]["matrix"]
}
