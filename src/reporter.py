from abc import ABC
from collections.abc import Iterable
from src.interfaces import Descridable, TimeCalculable

class MachiningStep(TimeCalculable, Descridable, ABC):
  """Абстракция технологического перхода для отчёта (DIP)"""

class OperationReporter:
  """Отвечает только за расчёт итога и вывод сводки (SRP, OCP)"""

  def print_summary(self, operations: Iterable[MachiningStep]) -> float:
    total_minutes = 0.0

    for op in operations:
      minutes = op.calculate_cycle_time_min()
      total_minutes += minutes
      print(f"- {op.describe()} -> {minutes:.2f} мин")

    print(f"Итого машинное время: {total_minutes:.2f} мин")
    return total_minutes