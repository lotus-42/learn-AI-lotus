
from __future__ import annotations

import random
from typing import TYPE_CHECKING

from effects import Burn, Drain, Poison

if TYPE_CHECKING:
    from pokemon import Pokemon


class Skill:
    name: str
    description: str
    needs_charge = False

    def execute(self, user: Pokemon, target: Pokemon) -> bool:
        
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.name}  {self.description}"


class Attack(Skill):
    def __init__(self, name: str, power: float, detail: str = "") -> None:
        self.name = name
        self.power = power
        self.description = f"{power:g} 倍攻击 {detail}".strip()

    def execute(self, user: Pokemon, target: Pokemon) -> bool:
        extra_dodge = 0.2 if self.needs_charge else 0.0
        if random.random() < target.dodge + extra_dodge:
            print(f"{target.label} 闪避成功！")
            return True

        multiplier = user.type_effectiveness(target)
        if multiplier != 1:
            print(f"属性倍率 ×{multiplier:g}")
        # 先扣防御再算克制，防止弱势方全程无法造成伤害。
        damage = max(1.0, user.attack * self.power - target.defense) * multiplier
        lost = target.receive_damage(damage)
        user.after_hit()
        self.on_hit(user, target, lost)
        return False

    def on_hit(self, user: Pokemon, target: Pokemon, lost: int) -> None:
        """普通攻击没有附加效果，子类按需重写。"""


class Pulse(Attack):
    def __init__(self) -> None:
        super().__init__("弧光", 1.4, "10% 麻痹")

    def on_hit(self, user: Pokemon, target: Pokemon, lost: int) -> None:
        if target.alive and random.random() < 0.1:
            target.paralyzed = True
            print(f"{target.label} 麻痹了！")


class DoubleStrike(Attack):
    def __init__(self) -> None:
        super().__init__("振翅", 1.0, "命中后 10% 追加一击")

    def execute(self, user: Pokemon, target: Pokemon) -> bool:
        dodged = super().execute(user, target)
        if not dodged and target.alive and random.random() < 0.1:
            print("触发连击！")
            return super().execute(user, target)
        return dodged


class PoisonThorn(Attack):
    def __init__(self) -> None:
        super().__init__("毒棘", 1.0, "15% 中毒")

    def on_hit(self, user: Pokemon, target: Pokemon, lost: int) -> None:
        if target.alive and random.random() < 0.15:
            target.add_effect(Poison())


class Vine(Skill):
    name = "缠枝"
    description = "连续 3 回合吸取对方最大 HP 的 10%"

    def execute(self, user: Pokemon, target: Pokemon) -> bool:
        if random.random() < target.dodge:
            print(f"{target.label} 闪避成功！")
            return True
        target.add_effect(Drain(user))
        return False


class Shield(Skill):
    name = "潮壁"
    description = "下一回合受到的直接伤害减半"

    def execute(self, user: Pokemon, target: Pokemon) -> bool:
        user.shield_next = True
        print(f"{user.label}的护盾将在下一回合生效。")
        return False


class FireAttack(Attack):
    burn_chance: float

    def on_hit(self, user: Pokemon, target: Pokemon, lost: int) -> None:
        if target.alive and random.random() < self.burn_chance:
            target.add_effect(Burn())


class Flame(FireAttack):
    burn_chance = 0.1

    def __init__(self) -> None:
        super().__init__("余烬", 1.0, "10% 烧伤")


class Eruption(FireAttack):
    needs_charge = True
    burn_chance = 0.8

    def __init__(self) -> None:
        super().__init__("熔流", 3.0, "蓄力 1 回合，80% 烧伤，对方闪避率 +20 个百分点")


class Siphon(Attack):
    def __init__(self) -> None:
        super().__init__("汲矿", 1.0, "回复实际伤害的 50%")

    def on_hit(self, user: Pokemon, target: Pokemon, lost: int) -> None:
        user.heal(lost // 2)
