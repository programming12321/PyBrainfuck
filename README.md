# PyBrainfuck

PyBrainfuck is a programming language inspired by Brainfuck.

It provides a simpler syntax while still using Brainfuck code internally.

***PyBrainfuck*** — Write once, run Python. 🐍

## Hello World

PyBrainfuck supports:

```text
print("Hello World!")
```

Output:

```text
Hello World!
```

It also supports line breaks inside strings:

```text
print("Hello, 
World!")
```

Output:

```text
Hello,
World!
```

It also supports numbers:

```text
print(2)
```

Output:

```text
2
```

It also supports negative numbers:

```text
print(-2)
```

Output:

```text
-2
```

It also supports single quotation marks:

```text
print('Hello, World!')
```

Output:

```text
Hello, World!
```

It also supports algorithms:

```text
print(2+3)
```

Output:

```text
5
```

It also supports numbers type float:
```text
print(3.14)
```

Output:

```text
3.14
```

The Brainfuck implementation is:

```text
>,[>,]<[<]>[----------------------------------------[++++++++++++++++++++++++++++++++++++++++>----------------------------------------]]>[>]<[-]<[<]><+>----------------------------------[-----[<-><+>------[<->+++++++++++++++++++++++++++++++++++++++++++++------------------------------------------------[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<[-]>[-]]]]]]]]]]]<[>>-------------------------------------[-----[-[--[--[+[+++++++++++++++++++++++++++++++++++++++++++++++<<++++++++++++++++++++++++++++++++++++++++++++++++[.[-]>]<<<[<]>[>]>]>[<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>++++++++++++++++++++++++++++++++++++++++++++++.[-]>[.[-]>]<<<[<]>[>]>]]>[------------------------------------------------[-<+>]<<<[>>[-<+<[>>>>+<<<<-]>>>>>+<[-[<<<<+>>>>-]>[-]<]<<]<[->+<]>>>><<+>>[-[<<->>]]<<<<<]>>[-]>[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<<<->>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------<<<[->+<]>>>[-<<[-<+>>+<]>[-<+>]>]<<[-]<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<+>]<<<[>>>[-]<<<[->>>+>+<<<<]>>>>[-<<<<+>>>>]<<<<>>[-<+<[>>>>+<<<<-]>>>>>[-]+<[-[<<<<+>>>>-]>[-]<]<<]<[->+<]>>>+>[[-]<[-]>]<[-<[-]>]<<<<]>>[-]>[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]]<[[-]>>------------------------------------------------[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<[-]>>[-]]]]]]]]]]]<<[>+++++++++++++++++++++++++++++++++++++++++++++.[-]<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>[.[-]>]<<<[<]>[>]]]>]]<[[-]>>[>]<[-]<<[<]>[.>]]
```

## How It Works

PyBrainfuck translates its higher-level instructions into Brainfuck operations.

For example:

```text
print("Hello World!")
```

is converted into Brainfuck code that processes the characters and prints them using the `.` instruction.

## Project Status

PyBrainfuck is currently in development.

More features are planned, including variables and additional `print()` functionality.

## License

This project is open source.
