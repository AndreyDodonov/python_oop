from src.operations import MachiningOperation, MillingOperation
from src.reporter import OperationReporter

def _read_positive_float(prompt: str) -> float:
  while True:
    raw = input(prompt).strip().replace(",", ".")
    try:
      value = float(raw)
      if value <= 0:
        print("Значение должно быть больше нуля")
        continue
      return value
    except ValueError:
      print("Введите корректное число (float). Оно дол;но быть больше нуля")

def _read_positive_int(prompt: int, default: int | None = None) -> int:
  while True:
    raw = input(prompt).strip()
    if not raw and default is not None:
      return default
    try:
      value = int(raw)
      if value < 1:
        print("Число должно быть больше 0")
        continue
      return value
    except ValueError:
      print("Введите целое чтсло, больше 0")

def _read_operation() -> MachiningOperation:
  print("\nВыберите тип перехода:")
  print(" 1 - Базовый переход / точение")
  print(" 2 - Фрезерование (с учётом числа проходов)")
  while True:
    op_type = input("Тип 1/2: ").strip()
    if op_type in {"1", "2"}:
      break
    print("Выберите 1 или 2")

  name = input("Название перехода: ").strip() or "переход без названия"
  length_mm = _read_positive_float("длина траектории, мм: ")
  feed_rate_mm_min = _read_positive_float("Минутная подача, мм/об: ")
  spindle_rpm = _read_positive_float("Обороты шпинделя, об/мин: ")

  if op_type == "1":
    return MachiningOperation(
      name = name,
      length_mm = length_mm,
      feed_rate_mm_min=feed_rate_mm_min,
      spindle_rpm = spindle_rpm,
    )

  passes = _read_positive_int("число прохдов [по умолчанию 1]: ", default = 1)
  return MillingOperation(
    name=name,
    length_mm = length_mm,
    feed_rate_mm_min = feed_rate_mm_min,
    spindle_rpm = spindle_rpm,
    passes=passes,
  )


def main() -> None:
  operations: list[MachiningOperation] = []
  print("--- Расчёт машинного времени переходов ---")

  while True:
    try:
      op = _read_operation()
      operations.append(op)
      print(f"добавлено: {op.describe()}")
    except ValueError as err:
      print(f"! Ошибка параметров: {err}. переход не добавлен")

    more = input("\nдобавить ещё переход? (y/n): ").strip().lower()
    if more not in {"д", "да", "y", "yes"}:
      break
    
  if not operations:
    print("Список переходов пуст")
    return
  
  print("\n---Сводка---")
  reporter = OperationReporter()
  reporter.print_summary(operations)




if __name__ == "__main__":
  main()