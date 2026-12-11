"""Воспроизводимая демонстрация всех примеров."""
from pathlib import Path
from .assembler import assemble
from .interpreter import interpret

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'copy': [10, 20, 30, 40],
    'shift': [1073741824],
    'vector1': [64, 63, 128, 4, 3, 0, 1],
    'vector2': [2147483648, 2147483647, 0, 7716049, 255, 0, 1],
    'vector3': [0, 1, 1, 0, 1, 0, 0],
}


def main():
    """Ассемблирует, исполняет и проверяет результаты всех примеров."""
    output = ROOT / 'build'
    assemble(ROOT / 'examples/spec.asm', output / 'spec.bin', True, True)
    for name, expected in EXPECTED.items():
        binary = output / f'{name}.bin'
        assemble(ROOT / f'examples/{name}.asm', binary)
        start = 1100 if name == 'copy' else 1200
        end = start + len(expected) - 1
        vm = interpret(binary, output / f'{name}.xml', start, end)
        actual = vm.memory[start:end + 1]
        if actual != expected:
            raise ValueError(f'{name}: {actual} != {expected}')
        print(f'{name}: OK {actual}')


if __name__ == '__main__':
    main()
