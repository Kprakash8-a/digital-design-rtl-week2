`timescale 1ns/1ps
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
