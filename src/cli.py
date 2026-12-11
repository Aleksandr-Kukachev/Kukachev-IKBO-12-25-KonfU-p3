"""Общая точка входа для скриптов запуска."""
import sys
import unittest
from . import assembler, demo, interpreter


def main():
    """Выбирает ассемблер, интерпретатор, демонстрацию или тесты."""
    if len(sys.argv) < 2:
        print('Использование: run.sh {asm|vm|demo|test} [аргументы]')
        return 2
    command = sys.argv.pop(1)
    if command == 'test':
        suite = unittest.defaultTestLoader.discover('tests')
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1
    handlers = {'asm': assembler.main, 'vm': interpreter.main,
                'demo': demo.main}
    if command not in handlers:
        print(f'Неизвестный режим: {command}', file=sys.stderr)
        return 2
    handlers[command]()
    return 0


if __name__ == '__main__':
    sys.exit(main())
