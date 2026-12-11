"""Разбор текстового языка ассемблера."""
import re
from .isa import validate


def parse_number(token):
    """Читает десятичное, шестнадцатеричное или двоичное число."""
    base = 0 if token.lower().startswith(('0x', '0b')) else 10
    return int(token, base)


def parse_line(line):
    """Разбирает команду; пустые строки и комментарии пропускаются."""
    line = re.split(r'[;#]', line, maxsplit=1)[0].strip()
    if not line:
        return None
    parts = line.split(maxsplit=1)
    name = parts[0].upper()
    tokens = parts[1].split(',') if len(parts) > 1 else []
    operands = [parse_number(token.strip()) for token in tokens]
    return validate(name, operands)


def parse_program(text):
    """Разбирает программу и добавляет номер строки к ошибкам."""
    result = []
    for number, line in enumerate(text.splitlines(), 1):
        try:
            instruction = parse_line(line)
        except ValueError as error:
            raise ValueError(f'Строка {number}: {error}') from error
        if instruction is not None:
            result.append(instruction)
    return result
