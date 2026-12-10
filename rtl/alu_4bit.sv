module alu_4bit (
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
