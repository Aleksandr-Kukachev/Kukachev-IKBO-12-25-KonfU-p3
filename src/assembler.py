"""CLI ассемблера варианта 10."""
import argparse
from pathlib import Path
from .codec import encode
from .parser import parse_program


def assemble(source, output, test=False, ir=False):
    """Сохраняет машинный код; возвращает количество инструкций."""
    instructions = parse_program(source.read_text('utf-8'))
    chunks = [encode(command) for command in instructions]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(b''.join(chunks))
    if ir:
        for command in instructions:
            print(', '.join(f'{k}={v}' for k, v in command.fields().items()))
    if test:
        for chunk in chunks:
            print(', '.join(f'0x{byte:02X}' for byte in chunk))
    print(f'Ассемблировано команд: {len(instructions)}')
    return len(instructions)


def main():
    """Обрабатывает аргументы командной строки ассемблера."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--ir', action='store_true')
    args = parser.parse_args()
    try:
        assemble(args.source, args.output, args.test, args.ir)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Ошибка: {error}\n')


if __name__ == '__main__':
    main()
