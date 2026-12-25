
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pokemon import Pokemon


class Effect:
    name: str

    def __init__(self, duration: int) -> None:
        self.duration = duration

    def apply(self, target: Pokemon) -> None:
        raise NotImplementedError


class Poison(Effect):
    name = "中毒"

    def __init__(self) -> None:
        super().__init__(3)

    def apply(self, target: Pokemon) -> None:
        target.lose_hp(target.max_hp // 10)


class Burn(Effect):
    name = "烧伤"

    def __init__(self) -> None:
        super().__init__(2)

    def apply(self, target: Pokemon) -> None:
        target.lose_hp(10)


class Drain(Effect):
    name = "寄生"

    def __init__(self, source: Pokemon) -> None:
        super().__init__(3)
        self.source = source

    def apply(self, target: Pokemon) -> None:
        # 只回复实际吸取的生命值，避免目标只剩 1 HP 时仍然回满一整份。
        amount = target.lose_hp(target.max_hp // 10)
        if self.source.alive:
            self.source.heal(amount)
