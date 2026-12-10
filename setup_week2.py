import os

os.makedirs("rtl", exist_ok=True)
os.makedirs("tb", exist_ok=True)

files = {
    "rtl/decoder.sv": """module decoder #(
    parameter int N = 3
) (
    input  logic              en,
    input  logic [N-1:0]      in,
    output logic [(1<<N)-1:0] out
);
    always_comb begin
        if (en) out = {{((1<<N)-1){1'b0}}, 1'b1} << in;
        else    out = '0;
    end
endmodule
""",
    "rtl/priority_encoder.sv": """module priority_encoder (
    input  logic [3:0] req,
    output logic [1:0] code,
    output logic       valid
);
    always_comb begin
        valid = 1'b1;
        casez (req)
            4'b1???: code = 2'd3;
            4'b01??: code = 2'd2;
            4'b001?: code = 2'd1;
            4'b0001: code = 2'd0;
            default: begin code = 2'd0; valid = 1'b0; end
        endcase
    end
endmodule
""",
    "rtl/alu_4bit.sv": """module alu_4bit (
    input  logic [3:0] a,
    input  logic [3:0] b,
    input  logic [2:0] op,
    output logic [3:0] result,
    output logic       zero,
    output logic       neg,
    output logic       carry,
    output logic       ovf
);
    logic [4:0] sum_ext;
    always_comb begin
        result = 4'b0000; carry = 1'b0; ovf = 1'b0; sum_ext = 5'b00000;
        case (op)
            3'b000: begin
                sum_ext = {1'b0, a} + {1'b0, b};
                result  = sum_ext[3:0];
                carry   = sum_ext[4];
                ovf     = (a[3] == b[3]) && (result[3] != a[3]);
            end
            3'b001: begin
                sum_ext = {1'b0, a} + {1'b0, ~b} + 5'd1;
                result  = sum_ext[3:0];
                carry   = sum_ext[4];
                ovf     = (a[3] != b[3]) && (result[3] != a[3]);
            end
            3'b010: result = a & b;
            3'b011: result = a | b;
            3'b100: result = a ^ b;
            3'b101: result = ($signed(a) < $signed(b)) ? 4'd1 : 4'd0;
            default: result = 4'b0000;
        endcase
        zero = (result == 4'b0000);
        neg  = result[3];
    end
endmodule
""",
    "tb/tb_decoder.sv": """`timescale 1ns/1ps
module tb_decoder;
    localparam int N = 3;
    logic en; logic [N-1:0] in; logic [(1<<N)-1:0] out, expected;
    decoder #(.N(N)) dut (.en(en), .in(in), .out(out));
    initial begin
        en = 1'b0;
        for (int i = 0; i < (1 << N); i++) begin
            in = i[N-1:0]; #5;
            if (out !== '0) $fatal(1, "[FAIL] Decoder en=0");
        end
        en = 1'b1;
        for (int i = 0; i < (1 << N); i++) begin
            in = i[N-1:0];
            expected = {{((1<<N)-1){1'b0}}, 1'b1} << i; #5;
            if (out !== expected) $fatal(1, "[FAIL] Decoder en=1");
        end
        $display("[PASS] Decoder passed all 16 vectors");
        $finish;
    end
endmodule
""",
    "tb/tb_priority_encoder.sv": """`timescale 1ns/1ps
module tb_priority_encoder;
    logic [3:0] req; logic [1:0] code, exp_code; logic valid, exp_valid;
    priority_encoder dut (.req(req), .code(code), .valid(valid));
    initial begin
        for (int i = 0; i < 16; i++) begin
            req = i[3:0]; #5;
            if (i == 0) begin exp_valid = 1'b0; exp_code = 2'd0; end
            else if (i[3]) begin exp_valid = 1'b1; exp_code = 2'd3; end
            else if (i[2]) begin exp_valid = 1'b1; exp_code = 2'd2; end
            else if (i[1]) begin exp_valid = 1'b1; exp_code = 2'd1; end
            else begin exp_valid = 1'b1; exp_code = 2'd0; end
            if (valid !== exp_valid || code !== exp_code) $fatal(1, "[FAIL] PrioEnc");
        end
        $display("[PASS] Priority Encoder passed all 16 vectors");
        $finish;
    end
endmodule
""",
    "tb/tb_alu_4bit.sv": """`timescale 1ns/1ps
module tb_alu_4bit;
    logic [3:0] a, b, result; logic [2:0] op; logic zero, neg, carry, ovf;
    alu_4bit dut (.a(a), .b(b), .op(op), .result(result), .zero(zero), .neg(neg), .carry(carry), .ovf(ovf));
    initial begin
        a = 4'd7; b = 4'd1; op = 3'b000; #5;
        if (result !== 4'b1000 || !ovf || !neg || carry || zero) $fatal(1, "[FAIL] ALU Overflow");
        a = 4'd5; b = 4'd5; op = 3'b001; #5;
        if (result !== 4'd0 || !zero || !carry || ovf || neg) $fatal(1, "[FAIL] ALU Zero");
        a = 4'b1101; b = 4'd2; op = 3'b101; #5;
        if (result !== 4'd1 || zero || neg) $fatal(1, "[FAIL] ALU SLT");
        a = 4'b1010; b = 4'b1100; op = 3'b100; #5;
        if (result !== 4'b0110) $fatal(1, "[FAIL] ALU XOR");
        $display("[PASS] 4-Bit ALU passed directed flag & operation checks");
        $finish;
    end
endmodule
"""
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

print("All 6 clean SystemVerilog files generated!")
