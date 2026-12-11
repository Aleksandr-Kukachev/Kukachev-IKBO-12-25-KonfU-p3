"""Проверки логического сдвига вправо."""
import unittest
from test_vm import machine


class ShiftTests(unittest.TestCase):
    """Проверяет порядок операндов, косвенный результат и границы."""

    def test_shift_cases(self):
        """Сдвиг без знакового расширения и большие счетчики."""
        cases = ((0x80000000, 1, 1073741824),
                 (0xFFFFFFFF, 31, 1), (255, 0, 255),
                 (0xFFFFFFFF, 32, 0), (42, 0xFFFFFFFF, 0))
        for value, count, expected in cases:
            with self.subTest(value=value, count=count):
                vm = machine(f'LOAD 1000, {value}\n'
                             f'LOAD 1100, {count}\n'
                             'LOAD 900, 1200\nSHR 1100, 1000, 900')
                vm.run()
                self.assertEqual(vm.read(1200), expected)
                self.assertEqual(vm.read(900), 1200)

    def test_invalid_destination(self):
        """Адрес результата проверяется после разыменования."""
        vm = machine('LOAD 900, 131072\nSHR 1000, 1100, 900')
        with self.assertRaises(ValueError):
            vm.run()
