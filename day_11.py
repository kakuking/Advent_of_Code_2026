# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
import math
from utils import read_file, set_print, print, bprint

class Expression:
    def __init__(self, expr: str):
        expr = expr.strip()
        parts = expr.split(" ")
        self.operator = parts[1]
        
        if parts[0] == "acc":
            self.operand = int(parts[2])
            self.operand_first = False
        elif parts[2] == "acc":
            self.operand = int(parts[0])
            self.operand_first = True
    
    def apply(self, acc: int) -> int:
        if self.operator == "+":
            return acc + self.operand
        elif self.operator == "-":
            if self.operand_first:
                return self.operand - acc
            else:
                return acc - self.operand
        
        raise ValueError("No valid operator found")
    
    def print(self):
        print(f"Expression: acc {self.operator} {self.operand}")
    
class Conditional:
    def __init__(self, condi: str):
        condi = condi.strip()
        parts = condi.split(" ")
        self.length = len(condi)
        self.operator = ""
        self.operand = 0
        self.operand_first = True

        if self.length == 0:
            return
        
        self.operator = parts[1]

        if parts[0] == "acc":
            self.operand = int(parts[2])
            self.operand_first = False
        elif parts[2] == "acc":
            self.operand = int(parts[0])
            self.operand_first = True
    
    def check(self, acc: int) -> bool:
        if self.length == 0:
            return True
        
        if self.operator == "<":
            if self.operand_first:
                return self.operand < acc
            else:
                return acc < self.operand
        elif self.operator == ">":
            if self.operand_first:
                return self.operand > acc
            else:
                return acc > self.operand
        
        raise ValueError("No valid operator found")
    
    def print(self):
        print(f"Conditional: operand_first: {self.operand_first} -> acc {self.operator} {self.operand}.")
        

class ProgramLine:
    def __init__(self, line: str):
        parts = line.split(" = ")
        
        rhs = parts[1]
        rhs_parts = rhs.split("if")
        
        self.expression: Expression = Expression(rhs_parts[0])
        
        if len(rhs_parts) == 1:
            rhs_parts.append("")
        
        self.condition: Conditional = Conditional(rhs_parts[1])
    
    def execute(self, acc: int) -> int:
        if self.condition.check(acc):
            return self.expression.apply(acc)
        
        return acc
    
    def print(self):
        print(f"Program Line")
        self.expression.print()
        self.condition.print()
        print()

class Program:
    def __init__(self, lines: list[str]):
        self.lines: list[ProgramLine] = []
        for line in lines:
            self.lines.append(
                ProgramLine(line)
            )
    
    def execute(self, acc:int = 0) -> int:
        acc = acc
        for line in self.lines:
            # print(f"executing New Line: ")
            # line.print()
            acc = line.execute(acc)
        
        return acc

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    program = Program(data)
    
    total = program.execute(2026)
    
    bprint(f"1. Acc after running program: {total}")
    return total

def solve_2(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    bprint(f"2. Total : {total}")
    return total

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_11.csv")

    # solve_2("./input/test.csv")
    # solve_2("./input/day_11.csv")