"""CLI интерпретатора и экспорт памяти в XML."""
import argparse
from pathlib import Path
import xml.etree.ElementTree as ET
from .isa import MEMORY_SIZE
from .vm import VirtualMachine


def dump_memory(vm, output, start, end):
    """Сохраняет включительный диапазон адресов в XML."""
    vm.check_address(start)
    vm.check_address(end)
    if start > end:
        raise ValueError('Начало диапазона больше конца')
    root = ET.Element('memory', start=str(start), end=str(end))
    for address in range(start, end + 1):
        cell = ET.SubElement(root, 'cell', address=str(address))
        cell.text = str(vm.read(address))
    ET.indent(root, space='  ')
    output.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(output, encoding='utf-8',
                               xml_declaration=True)


def interpret(source, output, start, end):
    """Исполняет бинарную программу и записывает дамп памяти."""
    if not 0 <= start <= end < MEMORY_SIZE:
        raise ValueError('Некорректный диапазон дампа памяти')
    vm = VirtualMachine(source.read_bytes())
    vm.run()
    dump_memory(vm, output, start, end)
    print(f'Выполнено команд: {vm.executed}; дамп: {output}')
    return vm


def main():
    """Принимает файл кода, путь XML и границы диапазона."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--start', type=int, required=True)
    parser.add_argument('--end', type=int, required=True)
    args = parser.parse_args()
    try:
        interpret(args.source, args.output, args.start, args.end)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Ошибка: {error}\n')


if __name__ == '__main__':
    main()
