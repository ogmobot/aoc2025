const std = @import("std");
const print = std.debug.print;

// 107556375
// good work anon. it was really fun. one of those days where pen and paper is the least brainfuck option (get it ^-^). learnt a few tricks about common operations in bf
since I did it on paper idk what to commit in my aoc repo. I want to write a bf to zig transpiler and see if llvm optimizes the fuck out of it

// 107556520
// it does. omw to write an optimizing compiler for bf. anyone know a good book for learning how to write optimizing compilers?

pub fn main() !void {
    var input_buf: [1 << 10]u8 = undefined;
    const input = try std.fs.cwd().readFile(std.mem.span(std.os.argv[1]), &input_buf);
    std.debug.assert(input[input.len - 1] == '\n');
    print(
        \\const std = @import("std");
        \\
        \\pub fn main() !void {{
        \\    var strip = std.mem.zeroes([1 << 10]u64);
        \\    var active: usize = strip.len / 2;
    , .{});

    for (input[0 .. input.len - 1]) |instruction| {
        switch (instruction) {
            '+' => print("strip[active] += 1;\n", .{}),
            '-' => print("strip[active] -= 1;\n", .{}),
            '<' => print("active -= 1;\n", .{}),
            '>' => print("active += 1;\n", .{}),
            '[' => print("while (strip[active] != 0) {{\n", .{}),
            ']' => print("}}\n", .{}),
            '.' => print("std.debug.print(\"{{}}\\n\", .{{strip[active]}});\n", .{}),
            else => unreachable,
        }
    }
    print("}}\n", .{});
}