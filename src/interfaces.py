from abc import ABC, abstractmethod

class TimeCalculable(ABC):
  """Интерфейсы расчёта машинного времени (ISP)."""

  @abstractmethod
  def calculate_cycle_time_min(self) -> float:
    """возвращает машинное время перехода в минутах."""

class Descridable(ABC):
  """Интерфейс текстового описания перехода (ISP)."""
  @abstractmethod
  def describe(self) -> str:
    """Возвращает краткое описание параметров перехода."""