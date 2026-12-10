`timescale 1ns/1ps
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
