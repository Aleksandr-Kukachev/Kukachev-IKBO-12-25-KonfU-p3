"""Интерпретатор с общей памятью команд и данных."""
from .codec import decode, instruction_name
from .isa import MEMORY_SIZE, OPCODE_BITS, SPECS, WORD_BITS, WORD_MAX


class VirtualMachine:
    """Единый массив ячеек; код загружается с нулевого адреса."""

    def __init__(self, program):
        """Загружает байты кода в общий массив 32-битных ячеек."""
        if len(program) > MEMORY_SIZE:
            raise ValueError('Программа не помещается в память')
        self.memory = [0] * MEMORY_SIZE
        self.memory[:len(program)] = program
        self.code_end = len(program)
        self.pc = 0
        self.executed = 0

    def check_address(self, address):
        """Проверяет прямой или вычисленный адрес."""
        if not 0 <= address < MEMORY_SIZE:
            raise ValueError(f'Адрес вне памяти: {address}')
        return address

    def read(self, address):
        """Читает одну ячейку общей памяти."""
        return self.memory[self.check_address(address)]

    def write(self, address, value):
        """Записывает беззнаковое 32-битное значение."""
        if not 0 <= value <= WORD_MAX:
            raise ValueError(f'Значение вне диапазона uint32: {value}')
        self.memory[self.check_address(address)] = value

    def fetch(self):
        """Читает текущую команду именно из изменяемой общей памяти."""
        opcode = self.read(self.pc) & ((1 << OPCODE_BITS) - 1)
        name = instruction_name(opcode)
        size = SPECS[name][1]
        if self.pc + size > self.code_end:
            raise ValueError(f'Неполная команда по адресу {self.pc}')
        cells = self.memory[self.pc:self.pc + size]
        try:
            command = decode(bytes(cells))
        except ValueError as error:
            raise ValueError(f'Некорректный код по адресу {self.pc}') from error
        self.pc += size
        return command

    def execute(self, command):
        """Выполняет загрузку, прямое чтение или косвенную запись."""
        args = command.operands
        if command.name == 'LOAD':
            self.write(args[0], args[1])
        elif command.name == 'READ':
            self.write(args[1], self.read(args[0]))
        elif command.name == 'WRITE':
            offset, pointer, source = args
            self.write(self.read(pointer) + offset, self.read(source))
        elif command.name == 'SHR':
            self.shift_right(*args)

    def shift_right(self, count_address, value_address, pointer_address):
        """Выполняет M[M[D]] = M[C] >> M[B] с заполнением нулями."""
        count = self.read(count_address)
        value = self.read(value_address)
        result = 0 if count >= WORD_BITS else value >> count
        self.write(self.read(pointer_address), result)

    def run(self):
        """Исполняет команды последовательно до конца загруженного кода."""
        while self.pc < self.code_end:
            self.execute(self.fetch())
            self.executed += 1
        return self.executed
