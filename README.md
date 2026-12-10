[![Week 2 RTL & Golden Model CI](https://github.com/Kprakash8-a/digital-design-rtl-week2/actions/workflows/ci.yml/badge.svg)](https://github.com/Kprakash8-a/digital-design-rtl-week2/actions/workflows/ci.yml)
# Digital Design & RTL Verification - Week 2

Combinational RTL designs, self-checking SystemVerilog testbenches (`iverilog`), and an exhaustive Python golden reference model (1,536 ALU vectors) orchestrated via `run_week2.py`.

## Modules & Verification
1. **Parameterized N-to-$2^N$ Decoder** (`rtl/decoder.sv`) — Exhaustively verified across enabled and disabled states.
2. **4-to-2 Priority Encoder** (`rtl/priority_encoder.sv`) — Verified using `casez` wildcard priority resolution and valid flag checks.
3. **4-Bit ALU with Status Flags** (`rtl/alu_4bit.sv`) — Supports `ADD`, `SUB`, `AND`, `OR`, `XOR`, and `SLT` with `Zero (Z)`, `Negative (N)`, `Carry (C)`, and `Signed Overflow (V)` flags.
4. **Exhaustive Python Golden Reference Model** (`alu_golden_verify.py`) — Generates and checks all **1,536** `(op, a, b)` input combinations against the RTL.

## How to Run
```bash
python run_week2.py
```
