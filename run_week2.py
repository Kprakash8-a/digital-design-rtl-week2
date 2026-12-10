import subprocess
import sys

sv_tests = [
    ("Parameterized Decoder", ["rtl/decoder.sv", "tb/tb_decoder.sv"]),
    ("Priority Encoder",      ["rtl/priority_encoder.sv", "tb/tb_priority_encoder.sv"]),
    ("4-Bit ALU + Flags",     ["rtl/alu_4bit.sv", "tb/tb_alu_4bit.sv"]),
]

py_tests = [
    ("ALU Exhaustive Golden Model (1,536 vectors)", "alu_golden_verify.py"),
]

total = len(sv_tests) + len(py_tests)
passed = 0

for name, files in sv_tests:
    out_bin = "sim_tmp.out"
    comp = subprocess.run(["iverilog", "-g2012", "-o", out_bin] + files, capture_output=True, text=True)
    if comp.returncode != 0:
        print(f"[COMPILE FAIL] {name}:\n{comp.stderr}")
        continue
    sim = subprocess.run(["vvp", out_bin], capture_output=True, text=True)
    print(sim.stdout.strip())
    if sim.returncode == 0 and "[PASS]" in sim.stdout:
        passed += 1
    else:
        print(f"[SIM FAIL] {name}:\n{sim.stderr}")

for name, script in py_tests:
    res = subprocess.run([sys.executable, script], capture_output=True, text=True)
    print(res.stdout.strip())
    if res.returncode == 0 and "[PASS]" in res.stdout:
        passed += 1
    else:
        print(f"[PY FAIL] {name}:\n{res.stderr}")

print(f"\nSUMMARY: {passed}/{total} TESTS PASSED")
if passed != total:
    sys.exit(1)
