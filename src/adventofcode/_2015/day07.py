from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Gate = namedtuple("Gate", ["command", "arg1", "arg2"])
    
class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        gates, solved_gates = self.parse_input(input)
        self.process_circuit(gates, solved_gates)
        return solved_gates.get("a")


    def part2(self, input: str) -> int:
        a = self.part1(input)
        gates, solved_gates = self.parse_input(input)
        solved_gates["b"] = a
        if "b" in gates:
            gates.pop("b")
        self.process_circuit(gates, solved_gates)
        return solved_gates.get("a")


    def process_circuit(self, gates: dict, solved_gates: dict) -> dict:
        while(len(gates) > 0):
            labels_to_remove = []
            for label, gate in gates.items():
                updated_gate, is_ready = self.update_gate(gate, solved_gates)
                if is_ready:
                    labels_to_remove.append(label)
                    solved_gates[label] = self.solve_gate(updated_gate)
                else:
                    gates[label] = updated_gate
            for label in labels_to_remove:
                gates.pop(label)
        return solved_gates
    

    def solve_gate(self, gate: Gate) -> int:
        match(gate.command):
            case "NOT":
                return ~gate.arg1
            case "AND":
                return gate.arg1 & gate.arg2
            case "OR":
                return gate.arg1 | gate.arg2
            case "LSHIFT":
                return gate.arg1 << gate.arg2
            case "RSHIFT":
                return gate.arg1 >> gate.arg2
            case "VAL":
                return gate.arg1
            case _:
                raise ValueError("unrecognized command: {gate.command}")
            

    def update_gate(self, gate: Gate, solved_gates: dict) -> Gate:
        is_ready_to_solve = True
        # deal with the first arg
        arg1 = gate.arg1
        if isinstance(gate.arg1, int):
            arg1 = gate.arg1
        elif gate.arg1 in solved_gates:
            arg1 = solved_gates.get(arg1)
        else:
            is_ready_to_solve = False
        # deal with the second arg
        arg2 = gate.arg2
        if gate.arg2 is None or isinstance(gate.arg2, int):
            arg2 = gate.arg2
        elif gate.arg2 in solved_gates:
            arg2 = solved_gates.get(arg2)
        else:
            is_ready_to_solve = False
        return Gate(gate.command, arg1, arg2), is_ready_to_solve


    def parse_input(self, file:str) -> tuple[dict, dict]:
        gates = {}
        solved_gates = {}
        for line in to_lines(file):
            parts = line.strip().split(" -> ")
            label = parts[1]
            inputs = parts[0].split(" ")
            if len(inputs) == 1:
                if(inputs[0].isnumeric()):
                    # it's a constant numeric value
                    solved_gates[label] = int(inputs[0])
                else:
                    # it's a constant obtained from elsewhere
                    gates[label] = Gate("VAL", inputs[0], None)
            elif len(inputs) == 2:
                arg1 = int(inputs[1]) if inputs[1].isnumeric() else inputs[1]
                gates[label] = Gate(inputs[0], arg1, None)
            else:
                arg1 = int(inputs[0]) if inputs[0].isnumeric() else inputs[0]
                arg2 = int(inputs[2]) if inputs[2].isnumeric() else inputs[2]
                gates[label] = Gate(inputs[1], arg1, arg2)
        return gates, solved_gates
