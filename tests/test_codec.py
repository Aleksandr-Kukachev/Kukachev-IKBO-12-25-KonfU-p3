"""Эталонные байты из спецификации и проверки границ."""
import unittest
from src.codec import decode, encode
from src.parser import parse_program

CASES = (
    ('LOAD 790, 540', 'B4 18 C0 21 00 00 00'),
    ('READ 724, 822', 'A6 16 60 33 00'),
    ('WRITE 124, 200, 398', 'E5 83 0C C0 31 00'),
    ('SHR 121, 794, 553', 'CA 03 A0 31 20 45 00'),
)


class CodecTests(unittest.TestCase):
    """Побайтовая совместимость со спецификацией."""

    def test_reference_bytes(self):
        """Все четыре образца совпадают побайтово."""
        for source, expected in CASES:
            with self.subTest(source=source):
                command = parse_program(source)[0]
                self.assertEqual(encode(command), bytes.fromhex(expected))
                self.assertEqual(decode(bytes.fromhex(expected)), command)

    def test_maximum_fields(self):
        """Крайние значения сохраняются при кодировании."""
        for source in ('LOAD 131071, 4294967295',
                       'WRITE 511, 131071, 131071',
                       'SHR 131071, 131071, 131071'):
            command = parse_program(source)[0]
            self.assertEqual(decode(encode(command)), command)

    def test_invalid_bytes(self):
        """Неизвестные коды, усечение и резервные биты запрещены."""
        for data in (b'', b'\x00', b'\x04', bytes.fromhex('06 00 00 00 E0')):
            with self.assertRaises(ValueError):
                decode(data)
