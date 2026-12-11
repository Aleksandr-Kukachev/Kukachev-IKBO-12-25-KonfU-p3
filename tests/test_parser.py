"""Проверки промежуточного представления."""
import unittest
from src.parser import parse_program


class ParserTests(unittest.TestCase):
    """Проверка синтаксиса и ошибок входа."""

    def test_fields(self):
        """Поля совпадают с заданием."""
        command = parse_program('LOAD 790, 540')[0]
        self.assertEqual(command.fields(), {'A': 4, 'B': 790, 'C': 540})

    def test_comments_and_numbers(self):
        """Комментарии и различные основания поддерживаются."""
        commands = parse_program('; hi\nload 010, 0x20 # hi')
        self.assertEqual(commands[0].operands, (10, 32))

    def test_invalid_input(self):
        """Неверные команды и поля отклоняются с номером строки."""
        for source in ('NO 1', 'READ 1', 'LOAD -1, 2',
                       'LOAD 1, 4294967296', 'WRITE 512, 1, 2',
                       'SHR 1, 2, 131072', 'LOAD 1,,2'):
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError, 'Строка 1'):
                    parse_program(source)
