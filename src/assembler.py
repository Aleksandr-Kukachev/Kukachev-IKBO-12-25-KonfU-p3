"""CLI перевода исходного текста в промежуточное представление."""
import argparse
from pathlib import Path
from .parser import parse_program


def main():
    """Принимает пути и выводит поля команд в тестовом режиме."""
    parser = argparse.ArgumentParser()
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()
    try:
        instructions = parse_program(args.source.read_text('utf-8'))
        if args.test:
            for instruction in instructions:
                print(instruction.fields())
        print(f'Разобрано команд: {len(instructions)}')
    except (OSError, ValueError) as error:
        parser.exit(1, f'Ошибка: {error}\n')


if __name__ == '__main__':
    main()
