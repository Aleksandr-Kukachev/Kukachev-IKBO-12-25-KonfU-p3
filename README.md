# Вариант 10 — ассемблер и УВМ

Этап 1: парсер команд LOAD B,C; READ B,C; WRITE B,C,D; SHR B,C,D.
Запуск: python -m src.assembler examples/spec.asm build/spec.bin --test
Тесты: python -m unittest discover -s tests -v
