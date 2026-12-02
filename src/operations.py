import math
from src.interfaces import Descridable, TimeCalculable

class MachiningOperation(TimeCalculable, Descridable):
  """Базовый технологический переход на станке с ЧПУ."""
  def __init__(
    self,
    name: str,
    length_mm: float,
    feed_rate_mm_min: float,
    spindle_rpm: float,
  ) -> None:
      if length_mm <= 0 or feed_rate_mm_min <= 0:
        raise ValueError("Длина траектории и подачи должны быть больше нуля")

      self.name = name
      self._length_mm = length_mm
      self._feed_rate_mm_min = feed_rate_mm_min
      #приватный аттрибут: инкапсулируем состояние и валидируем через свойствло
      self.__spindle_rpm = self._validate_rpm(spindle_rpm)
  
  @staticmethod
  def _validate_rpm(rpm: float) -> float:
    if not math.isfinite(rpm) or rpm <= 0 or rpm > 60000:
      raise ValueError(f"Некорректные обороты шпинделя (надо от 1 до 60000): {rpm}. ")
    return float(rpm)

  @property
  def spindle_rpm(self) -> float:
    """чтение оборотов шпинделя"""
    return self.__spindle_rpm

  @spindle_rpm.setter
  def spindle_rpm(self, value: float) -> None:
    """Изменение оборотов шпинделя с проверкой диапазона (инкапсуляция)"""
    self.__spindle_rpm = self._validate_rpm(value)

  def calculate_cycle_time_min(self) -> float:
    """базовый расчёт времени по длине и минутной подаче (минуты)"""
    return self._length_mm / self._feed_rate_mm_min
 
  def describe(self) -> str:
    return (
      f"{self.name}: L={self._length_mm:g} мм, "
      f"F={self._feed_rate_mm_min:g} мм/мин, n={self.__spindle_rpm:g} об/мин"
    )

class MillingOperation(MachiningOperation):
  """Фрезерный переход с учётом числа проходов и времени подвода"""
  # наследование + полиморфизм

  def __init__(
    self,
    name: str,
    length_mm: float,
    feed_rate_mm_min: float,
    spindle_rpm: float,
    passes: int = 1,
    approach_time_min: float = 0.15,
  ) -> None:
    super().__init__(name, length_mm, feed_rate_mm_min, spindle_rpm)
    if isinstance(passes, bool) or not isinstance(passes, int) or passes < 1:
      raise ValueError("Число проходов должно быть целым и не меньше 1")
    if not math.isfinite(approach_time_min) or approach_time_min < 1:
      raise ValueError("Время подвода должно быть не отрицательным числом")
      
    self._passes = passes
    self._approach_time_min = approach_time_min

  def calculate_cycle_time_min(self) -> float:
    """полиморфизм: учитываем число проходов и время подвода на каждый проход"""
    cutting_time = (self._length_mm * self._passes) / self._feed_rate_mm_min
    return cutting_time + self._approach_time_min * self._passes

  def describe(self) -> str:
    return f"{super().describe()}, проходов={self._passes}"
