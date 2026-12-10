`timescale 1ns/1ps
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
