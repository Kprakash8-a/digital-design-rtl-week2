module decoder #(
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
