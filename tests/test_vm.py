"""Проверки памяти, адресации и исполнения."""
from pathlib import Path
import unittest
from src.codec import encode
from src.parser import parse_program
from src.vm import VirtualMachine

ROOT = Path(__file__).resolve().parents[1]


def machine(source):
    """Создает машину из текстового ассемблера."""
    commands = parse_program(source)
    return VirtualMachine(b''.join(map(encode, commands)))


class MemoryTests(unittest.TestCase):
    """Базовые операции и ошибки интерпретатора."""

    def test_copy(self):
        """Массив копируется через READ и WRITE со смещением."""
        vm = machine((ROOT / 'examples/copy.asm').read_text('utf-8'))
        self.assertEqual(vm.run(), 13)
        self.assertEqual(vm.memory[1100:1104], [10, 20, 30, 40])
        self.assertEqual(vm.memory[1000:1004], [10, 20, 30, 40])

    def test_unified_memory(self):
        """Изменение будущего байта команды влияет на выполнение."""
        vm = machine('LOAD 9, 0\nLOAD 1000, 1')
        vm.run()
        self.assertEqual(vm.read(1000), 0)

    def test_invalid_pointer(self):
        """Косвенная запись за границу памяти отвергается."""
        vm = machine('LOAD 900, 131071\nWRITE 1, 900, 901')
        with self.assertRaises(ValueError):
            vm.run()

    def test_invalid_code(self):
        """Неизвестный и усеченный код не исполняется."""
        for data in (b'\x00', b'\x04'):
            with self.assertRaises(ValueError):
                VirtualMachine(data).run()

    def test_empty_program(self):
        """Пустая программа корректно завершается."""
        self.assertEqual(VirtualMachine(b'').run(), 0)
