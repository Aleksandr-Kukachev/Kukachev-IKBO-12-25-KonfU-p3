# Функции и настройки проекта

Все публичные функции снабжены docstring в исходном коде.

| Модуль / функция | Назначение |
| --- | --- |
| `isa.Instruction` | Неизменяемое представление команды: мнемоника и кортеж аргументов |
| `Instruction.fields()` | Словарь полей A, B, C, D для демонстрации |
| `isa.validate(name, operands)` | Проверка мнемоники, числа аргументов, разрядности |
| `parser.parse_number(token)` | Разбор десятичного, hex или binary литерала |
| `parser.parse_line(line)` | Разбор одной строки; None для пустой строки |
| `parser.parse_program(text)` | Список инструкций; номер строки при ошибке |
| `codec.encode(instruction)` | Машинные байты одной инструкции |
| `codec.instruction_name(opcode)` | Преобразование кода операции в имя |
| `codec.decode(data)` | Декодирование одной команды; проверка размера и резервных битов |
| `assembler.assemble(source, output, test, ir)` | Чтение исходника, запись бинарного файла, диагностика; число команд |
| `assembler.main()` | CLI ассемблера |
| `VirtualMachine(program)` | Создание и загрузка общей памяти из bytes |
| `VirtualMachine.check_address(address)` | Проверка адреса и возврат адреса |
| `VirtualMachine.read(address)` | Чтение 32-битной ячейки |
| `VirtualMachine.write(address, value)` | Проверка и запись 32-битного значения |
| `VirtualMachine.fetch()` | Чтение команды из общей памяти и продвижение PC |
| `VirtualMachine.execute(command)` | Диспетчер выполнения команды |
| `VirtualMachine.shift_right(count_address, value_address, pointer_address)` | Логический сдвиг с косвенным адресом результата |
| `VirtualMachine.run()` | Цикл исполнения; возвращает число выполненных команд |
| `interpreter.dump_memory(vm, output, start, end)` | XML-дамп включительного диапазона |
| `interpreter.interpret(source, output, start, end)` | Запуск бинарного файла, XML; возвращает машину |
| `interpreter.main()` | CLI интерпретатора |
| `demo.main()` | Запуск примеров, сравнение с ожидаемыми значениями |
| `cli.main()` | Выбор asm, vm, demo, test; код возврата |

Пути в API файловых функций передаются как `pathlib.Path`.
Парсер/кодек/машина сообщают об ошибках через `ValueError`;
CLI дополнительно обрабатывает `OSError`.

## Константы и состояние

`ADDRESS_BITS=17`, `MEMORY_SIZE=131072`, `WORD_BITS=32`,
`WORD_MAX=4294967295`, `OPCODE_BITS=3`.
`SPECS` задает код операции, длину команды и разрядности полей B/C/D.
Эти константы соответствуют выбранной модели и не являются CLI-настройками.

`memory` — единый массив данных и кода; `pc` — индекс следующего байта
команды; `code_end` — исходная длина программы; `executed` — счетчик команд.
Объект создается заново для каждой программы.

## Тестовые модули

- `test_parser.py`: синтаксис, представление, ошибки полей.
- `test_codec.py`: четыре эталона задания, граничные значения, ошибки кода.
- `test_vm.py`: копирование, общая память, неверные адреса, завершение.
- `test_shift.py`: порядок операндов, uint32, счетчики 0/31/32 и более.
- `test_integration.py`: векторы, отдельные процессы CLI, XML, ошибки CLI.

Вспомогательная `test_vm.machine(source)` собирает текст в машину для
тестирования. `IntegrationTests.run_cli(*args)` проверяет статус процесса.
