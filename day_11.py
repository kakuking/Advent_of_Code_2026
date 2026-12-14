# use print for debug printing (can be disabled via set_print), use bprint for answer printing(always prints)
from typing import Tuple
import math
from utils import read_file, set_print, print, bprint

class Expression:
    def __init__(self, expr: str):
        expr = expr.strip()
        parts = expr.split(" ")
        self.operator = parts[1]
        self.operand: int = 0
        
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
    
    def reverse(self, acc_out: list[Tuple[int, int]]) -> list[Tuple[int, int]]:
        acc_in: list[Tuple[int, int]] = []
        
        for acc in acc_out:
            acc_start: int = acc[0]
            acc_end: int = acc[1]
            if self.operator == "+":
                acc_start = acc_start - self.operand
                acc_end = acc_end - self.operand
            elif self.operator == "-":
                if self.operand_first:
                    # since acc_end is greater than acc_start, subtracting it from a constant results in a smaller output
                    acc_start, acc_end = (
                        self.operand - acc_end,
                        self.operand - acc_start
                    )
                else:
                    acc_start = self.operand + acc_start
                    acc_end = self.operand + acc_end

            acc_in.append((acc_start, acc_end))
        
        return acc_in
    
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

    def is_conditional(self) -> bool:
        return self.length != 0
    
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

    # takes a range of acc_out returns a range of acc_in
    def reverse(self, acc_out: list[Tuple[int, int]]) -> list[Tuple[int, int]]:
        if not self.condition.is_conditional():
            return self.expression.reverse(acc_out)
        
        acceptable_accs = []
        
        # if a acc_in = acc_out can pass through without triggering conditional
        for acc in acc_out:
            acc_start: int = acc[0]
            check_start = self.condition.check(acc_start)
            acc_end: int = acc[1]
            check_end = self.condition.check(acc_end)

            # entire range can pass through un affected
            if not check_start and not check_end:
                acceptable_accs.append(acc)
                
            # start, conditional_operand range can pass unaffected
            elif check_start and not check_end:
                acceptable_accs.append((self.condition.operand, acc_end))
            
            # conditional_operand, end can pass unaffected
            elif not check_start and check_end:
                acceptable_accs.append((acc_start, self.condition.operand))
        
        potential_accs = self.expression.reverse(acc_out)
        
        # if a expr(acc_in) = acc_out can pass through after triggering conditional
        for acc in potential_accs:
            acc_start: int = acc[0]
            check_start = self.condition.check(acc_start)
            acc_end: int = acc[1]
            check_end = self.condition.check(acc_end)
            
            if check_start and check_end:
                acceptable_accs.append(acc)
            
            if check_start and not check_end:
                acceptable_accs.append((acc_start, self.condition.operand-1))
            
            if not check_start and check_end:
                acceptable_accs.append((self.condition.operand+1, acc_end))
        
        return acceptable_accs
    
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
            acc = line.execute(acc)
        
        return acc
    
    # takes a list of ranges after applying the program, and reverses them all, producing other ranges
    def reverse(self, acc_out: list[Tuple[int, int]]) -> list[Tuple[int, int]]:
        acc_in = acc_out
        for idx in range(len(self.lines) - 1, -1, -1):
            acc_in = self.lines[idx].reverse(acc_in)
            acc_in = merge_ranges(acc_in)
        
        return acc_in

def merge_ranges(
    ranges: list[Tuple[int, int]]
) -> list[Tuple[int, int]]:

    merged = []

    for start, end in sorted(ranges):
        if start > end:
            continue

        if merged and start <= merged[-1][1] + 1:
            prev_start, prev_end = merged[-1]

            merged[-1] = (
                prev_start,
                max(prev_end, end)
            )
        else:
            merged.append((start, end))

    return merged

def get_length_from_ranges(data: list[Tuple[int, int]]) -> int:
    total = 0
    
    for cur_range in data:
        total += cur_range[1] - cur_range[0] + 1
    
    return total

def solve_1(filename: str) -> int:
    total: int = 0
    
    data = read_file(filename, "\n")
    
    program = Program(data)
    
    total = program.execute(2026)
    
    bprint(f"1. Acc after running program: {total}")
    return total

def solve_2(filename: str) -> int:
    data = read_file(filename, "\n")
    
    program = Program(data)
    
    expected_output = [(2026, 2026)]
    possible_inputs = program.reverse(expected_output)

    print(f"2. Number of possible inputs to get {expected_output[0][0]}: {get_length_from_ranges(possible_inputs)}")
    # print(f"Possible inputs: {sorted(possible_inputs)}")
    
    return len(possible_inputs)

if __name__ == "__main__":
    set_print(True)
    # solve_1("./input/test.csv")
    solve_1("./input/day_11.csv")

    # solve_2("./input/test.csv")
    solve_2("./input/day_11.csv")