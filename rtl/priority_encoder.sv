module priority_encoder (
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
