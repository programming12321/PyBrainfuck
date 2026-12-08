# PyBrainfuck v1.0.9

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
>,[>,]<[<]>[----------------------------------------[++++++++++++++++++++++++++++++++++++++++>----------------------------------------]]>[>]<[-]<[<]><+>----------------------------------[-----[<-><+>------[<->+++++++++++++++++++++++++++++++++++++++++++++------------------------------------------------[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<+>-[<[-]>[-]]]]]]]]]]]<[>>-------------------------------------[-----[-[--[--[+[[-]<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>[.[-]>]<<<[<]>[>]>]>[<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>++++++++++++++++++++++++++++++++++++++++++++++.[-]>[.[-]>]<<<[<]>[>]>]]>[------------------------------------------------[-<+>]<<<[>>[-<+<[>>>>+<<<<-]>>>>>+<[-[<<<<+>>>>-]>[-]<]<<]<[->+<]>>>><<+>>[-[<<->>]]<<<<<]>>[-]>[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<<<->>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------<<<[->+<]>>>[-<<[-<+>>+<]>[-<+>]>]<<[-]++++++++++<[->[->+>>]>[<<+>>[-<+>]>+>>]<<<<<]>[>>>]>[[-<+>]>+>>]<<[++++++++++++++++++++++++++++++++++++++++++++++++.[-]]<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]>[------------------------------------------------[-<+>]<<<[>>>[-]<<<[->>>+>+<<<<]>>>>[-<<<<+>>>>]<<<<>>[-<+<[>>>>+<<<<-]>>>>>[-]+<[-[<<<<+>>>>-]>[-]<]<<]<[->+<]>>>+>[[-]<[-]>]<[-<[-]>]<<<<]>>[-]>[-<<<+>>>]<<<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>>>[-]<<<[<]>[>]>]]]<[[-]>>------------------------------------------------[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<+>>-[<<[-]>>[-]]]]]]]]]]]<<[>+++++++++++++++++++++++++++++++++++++++++++++.[-]<++++++++++++++++++++++++++++++++++++++++++++++++.[-]>>[.[-]>]<<<[<]>[>]]]>]]<[[-]>>[>]<[-]<<[<]>[.>]]
```

## How It Works

PyBrainfuck translates its higher-level instructions into Brainfuck operations.

For example:

```text
print("Hello World!")
```

is converted into Brainfuck code that processes the characters and prints them using the `.` instruction.

## Achievements

Supports:
* Double quotes with strings, added in v1.0.0. `print("PyBrainfuck")`
* Single quotes with strings, added in v1.0.2. `print('PyBrainfuck')`
* Positive numbers, added in v1.0.1 (only supports 1 digit) `print(1)`
* Negative numbers, added in v1.0.3 (only supports 1 digit) `print(-1)`
* Addition, added in v1.0.4  `print(5+4)`
* Subtraction, added in v1.0.5 `print(9-6)`
* Multiplication, added in v1.0.6 (handles 2 digits in v1.0.9) `print(4*3)`
* Division, added in v1.0.7 (only supports 1 digit FOR NOW, update 1.0.10 handles 2 digits) `print(6/3)`
* Modulo, added in v1.0.8 `print(8%7)`

## Upcoming updates

* Division update with 2 digits (`print(45/9)`) in v1.0.10.
* Exponentiation add in v1.0.11.
* Subtraction update with negative numbers (`print(2-5)`) in v1.1.0.

## License

This project is open source.
