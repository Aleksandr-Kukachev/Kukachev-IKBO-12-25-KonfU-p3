"""Сквозные проверки CLI, XML и векторной задачи."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as et
from src.demo import EXPECTED
from src.interpreter import dump_memory
from test_vm import ROOT, machine


class IntegrationTests(unittest.TestCase):
    """Проверяет три вектора и интерфейс командной строки."""

    def test_vectors(self):
        """Все примеры длины 7 дают ожидаемые результаты."""
        for name in ('vector1', 'vector2', 'vector3'):
            with self.subTest(name=name):
                source = ROOT / f'examples/{name}.asm'
                vm = machine(source.read_text('utf-8'))
                self.assertEqual(vm.run(), 28)
                self.assertEqual(vm.memory[1200:1207], EXPECTED[name])

    def test_cli_pipeline(self):
        """Ассемблер и интерпретатор работают отдельными процессами."""
        with tempfile.TemporaryDirectory() as directory:
            binary = str(Path(directory) / 'program.bin')
            dump = str(Path(directory) / 'dump.xml')
            self.run_cli('src.assembler', 'examples/vector1.asm', binary,
                         '--test', '--ir')
            self.run_cli('src.interpreter', binary, dump,
                         '--start', '1200', '--end', '1206')
            cells = et.parse(dump).getroot().findall('cell')
            self.assertEqual([int(c.text) for c in cells],
                             EXPECTED['vector1'])
            self.assertEqual(cells[0].get('address'), '1200')
            self.assertEqual(cells[-1].get('address'), '1206')

    def run_cli(self, *args):
        """Запускает CLI и проверяет успешный статус."""
        result = subprocess.run([sys.executable, '-m', *args], cwd=ROOT,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_cli_error(self):
        """Ошибочный путь приводит к понятной диагностике."""
        result = subprocess.run(
            [sys.executable, '-m', 'src.assembler',
             'missing.asm', 'build/missing.bin'], cwd=ROOT,
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('Ошибка', result.stderr)

    def test_invalid_dump(self):
        """Неверные границы дампа отклоняются."""
        vm = machine('')
        with tempfile.TemporaryDirectory() as directory:
            for start, end in ((-1, 1), (2, 1), (0, 131072)):
                with self.assertRaises(ValueError):
                    dump_memory(vm, Path(directory) / 'x.xml', start, end)
