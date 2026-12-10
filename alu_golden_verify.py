import subprocess
import sys

def to_signed_4bit(val):
    return val - 16 if val >= 8 else val

def golden_alu(a, b, op):
    carry = 0
    ovf = 0
    if op == 0:  # ADD
        res_ext = a + b
        res = res_ext & 0xF
        carry = (res_ext >> 4) & 1
        ovf = int(((a >> 3) == (b >> 3)) and ((res >> 3) != (a >> 3)))
    elif op == 1:  # SUB (a - b)
        res_ext = a + ((~b) & 0xF) + 1
        res = res_ext & 0xF
        carry = (res_ext >> 4) & 1
        ovf = int(((a >> 3) != (b >> 3)) and ((res >> 3) != (a >> 3)))
    elif op == 2:  # AND
        res = a & b
    elif op == 3:  # OR
        res = a | b
    elif op == 4:  # XOR
        res = a ^ b
    elif op == 5:  # SLT
        res = 1 if to_signed_4bit(a) < to_signed_4bit(b) else 0
    else:
        res = 0

    zero = int(res == 0)
    neg = (res >> 3) & 1
    return res, zero, neg, carry, ovf

# Generate an exhaustive SystemVerilog testbench covering all 1,536 combinations
sv_checks = []
for op in range(6):
    for a in range(16):
        for b in range(16):
            res, z, n, c, v = golden_alu(a, b, op)
            sv_checks.append(
                f"        a=4'd{a}; b=4'd{b}; op=3'd{op}; #1; "
                f"if ({{result,zero,neg,carry,ovf}} !== 8'b{res:04b}{z}{n}{c}{v}) "
                f"$fatal(1, \"[FAIL] op={op} a={a} b={b}\");"
            )

tb_code = """`timescale 1ns/1ps
module tb_alu_exhaustive;
    logic [3:0] a, b, result;
    logic [2:0] op;
    logic zero, neg, carry, ovf;
    alu_4bit dut (.a(a), .b(b), .op(op), .result(result), .zero(zero), .neg(neg), .carry(carry), .ovf(ovf));
    initial begin
""" + "\n".join(sv_checks) + """
        $display("[PASS] Exhaustive Python Golden Model verified all 1,536 ALU vectors!");
        $finish;
    end
endmodule
"""

with open("tb/tb_alu_exhaustive.sv", "w", encoding="utf-8", newline="\n") as f:
    f.write(tb_code)

comp = subprocess.run(["iverilog", "-g2012", "-o", "sim_exh.out", "rtl/alu_4bit.sv", "tb/tb_alu_exhaustive.sv"], capture_output=True, text=True)
if comp.returncode != 0:
    print("[COMPILE FAIL]", comp.stderr)
    sys.exit(1)

sim = subprocess.run(["vvp", "sim_exh.out"], capture_output=True, text=True)
print(sim.stdout.strip())
sys.exit(sim.returncode)
