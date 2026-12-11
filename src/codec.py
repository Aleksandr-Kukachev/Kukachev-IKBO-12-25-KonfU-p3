"""Упаковка и декодирование little-endian машинных команд."""
from .isa import OPCODE_BITS, SPECS, validate


def encode(instruction):
    """Упаковывает инструкцию в указанное спецификацией число байтов."""
    validate(instruction.name, instruction.operands)
    code, size, widths = SPECS[instruction.name]
    word, shift = code, OPCODE_BITS
    for value, width in zip(instruction.operands, widths):
        word |= value << shift
        shift += width
    return word.to_bytes(size, 'little')


def instruction_name(opcode):
    """Находит мнемонику по коду операции."""
    for name, spec in SPECS.items():
        if spec[0] == opcode:
            return name
    raise ValueError(f'Неизвестный код операции: {opcode}')


def decode(data):
    """Декодирует одну команду и проверяет резервные биты."""
    if not data:
        raise ValueError('Пустая команда')
    name = instruction_name(data[0] & ((1 << OPCODE_BITS) - 1))
    _, size, widths = SPECS[name]
    if len(data) != size:
        raise ValueError('Неполная команда или лишние байты')
    word = int.from_bytes(data, 'little') >> OPCODE_BITS
    operands = []
    for width in widths:
        operands.append(word & ((1 << width) - 1))
        word >>= width
    if word:
        raise ValueError('Ненулевые резервные биты')
    return validate(name, operands)
