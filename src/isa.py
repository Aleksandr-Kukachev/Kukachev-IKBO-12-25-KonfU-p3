"""Описание полей инструкций варианта 10."""
from dataclasses import dataclass

ADDRESS_BITS = 17
WORD_BITS = 32
MEMORY_SIZE = 1 << ADDRESS_BITS
WORD_MAX = (1 << WORD_BITS) - 1
OPCODE_BITS = 3
SPECS = {
    'LOAD': (4, 7, (17, 32)),
    'READ': (6, 5, (17, 17)),
    'WRITE': (5, 6, (9, 17, 17)),
    'SHR': (2, 7, (17, 17, 17)),
}


@dataclass(frozen=True)
class Instruction:
    """Проверенная инструкция с аргументами в порядке B, C, D."""

    name: str
    operands: tuple

    def fields(self):
        """Возвращает именованные поля промежуточного представления."""
        code = SPECS[self.name][0]
        return dict(zip('ABCD', (code,) + self.operands))


def validate(name, operands):
    """Проверяет мнемонику, число аргументов и диапазоны полей."""
    if name not in SPECS:
        raise ValueError(f'Неизвестная команда: {name}')
    widths = SPECS[name][2]
    if len(operands) != len(widths):
        raise ValueError(f'{name}: требуется аргументов: {len(widths)}')
    for value, width in zip(operands, widths):
        if not 0 <= value < (1 << width):
            raise ValueError(f'{name}: {value} не помещается в {width} бит')
    return Instruction(name, tuple(operands))
