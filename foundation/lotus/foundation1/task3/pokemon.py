
from __future__ import annotations

import random
from collections.abc import Callable

import skills
from effects import Effect

# 每个元组按（克制方，被克制方）排列，反方向自动减半。
ADVANTAGES = {("草", "水"), ("火", "草"), ("水", "火"), ("电", "水"), ("草", "电")}


class Pokemon:
    name: str
    element: str
    counter_on_dodge = False

    def __init__(self, hp: int, attack: int, defense: int, dodge: float) -> None:
        self.hp = self.max_hp = hp
        self.attack = self.base_attack = attack
        self.defense = defense
        self.dodge = dodge
        self.owner = ""
        self.skills = self.initialize_skills()
        self.statuses: dict[str, Effect] = {}
        self.paralyzed = False
        self.charging: skills.Skill | None = None
        self.shield_next = False
        self.shield_active = False

    def initialize_skills(self) -> list[skills.Skill]:
        raise NotImplementedError

    @property
    def alive(self) -> bool:
        return self.hp > 0

    @property
    def label(self) -> str:
        return self.owner + self.name

    def __str__(self) -> str:
        states = [f"{s.name}×{s.duration}" for s in self.statuses.values()]
        if self.paralyzed:
            states.append("麻痹")
        if self.charging:
            states.append("蓄力")
        if self.shield_active:
            states.append("护盾")
        return f"{self.label}（{self.element}）HP {self.hp}/{self.max_hp} " + " ".join(states)

    def heal(self, amount: int) -> None:
        if self.alive and self.hp < self.max_hp:
            recovered = min(amount, self.max_hp - self.hp)
            self.hp += recovered
            print(f"{self.label} 回复 {recovered} HP，当前 HP {self.hp}。")

    def lose_hp(self, amount: int) -> int:
        lost = min(self.hp, max(0, amount))
        self.hp -= lost
        print(f"{self.label} 失去 {lost} HP，剩余 HP {self.hp}。")
        if not self.alive:
            print(f"{self.label} 昏厥了！")
        return lost

    def type_effectiveness(self, target: Pokemon) -> float:
        if (self.element, target.element) in ADVANTAGES:
            return 2.0
        if (target.element, self.element) in ADVANTAGES:
            return 0.5
        return 1.0

    def receive_damage(self, damage: float) -> int:
        if self.shield_active:
            damage *= 0.5
            print("护盾抵消了一半伤害。")
        return self.lose_hp(max(1, int(damage)))

    def add_effect(self, effect: Effect) -> None:
        # 同名状态只刷新时间，不重复叠加。
        self.statuses[effect.name] = effect
        print(f"{self.label} 陷入{effect.name}，持续 {effect.duration} 回合。")

    def begin(self) -> None:
        self.shield_active = self.shield_next
        self.shield_next = False
        # 使用列表副本，这样可以在循环中安全删除已经过期的状态。
        for effect in list(self.statuses.values()):
            if not self.alive:
                break
            print(f"{self.label} 触发{effect.name}。")
            effect.apply(self)
            effect.duration -= 1
            if effect.duration == 0:
                del self.statuses[effect.name]

    def after_hit(self) -> None:
        """造成直接伤害后触发的被动，默认无额外效果。"""


class GrassPokemon(Pokemon):
    element = "草"

    def begin(self) -> None:
        super().begin()
        self.heal(self.max_hp // 10)


class FirePokemon(Pokemon):
    element = "火"

    def __init__(self, hp: int, attack: int, defense: int, dodge: float) -> None:
        super().__init__(hp, attack, defense, dodge)
        self.stacks = 0

    def after_hit(self) -> None:
        if self.stacks < 4:
            self.stacks += 1
            self.attack = self.base_attack * (10 + self.stacks) // 10
            print(f"火势 {self.stacks}/4 层，攻击力升至 {self.attack}。")


class WaterPokemon(Pokemon):
    element = "水"

    def receive_damage(self, damage: float) -> int:
        if random.random() < 0.5:
            damage *= 0.7
            print("水幕触发，伤害减少 30%。")
        return super().receive_damage(damage)


class ElectricPokemon(Pokemon):
    element = "电"
    counter_on_dodge = True


class StonePokemon(Pokemon):
    element = "岩"

    def receive_damage(self, damage: float) -> int:
        if self.hp * 2 <= self.max_hp:
            damage *= 0.8
            print("岩甲触发，伤害减少 20%。")
        return super().receive_damage(damage)


class SparkMoth(ElectricPokemon):
    name = "闪灯蛾"

    def __init__(self) -> None:
        super().__init__(80, 35, 5, 0.30)

    def initialize_skills(self) -> list[skills.Skill]:
        return [skills.Pulse(), skills.DoubleStrike()]


class VineDeer(GrassPokemon):
    name = "藤角鹿"

    def __init__(self) -> None:
        super().__init__(100, 35, 10, 0.10)

    def initialize_skills(self) -> list[skills.Skill]:
        return [skills.PoisonThorn(), skills.Vine()]


class TideOwl(WaterPokemon):
    name = "潮汐鸮"

    def __init__(self) -> None:
        super().__init__(80, 25, 20, 0.20)

    def initialize_skills(self) -> list[skills.Skill]:
        return [skills.Attack("浪涌", 1.4), skills.Shield()]


class EmberLynx(FirePokemon):
    name = "炉心猞猁"

    def __init__(self) -> None:
        super().__init__(80, 35, 15, 0.10)

    def initialize_skills(self) -> list[skills.Skill]:
        return [skills.Flame(), skills.Eruption()]


class RockCrab(StonePokemon):
    name = "页岩蟹"

    def __init__(self) -> None:
        super().__init__(95, 30, 15, 0.05)

    def initialize_skills(self) -> list[skills.Skill]:
        return [skills.Attack("碎岩钳", 1.35), skills.Siphon()]


# 这里保存类。组队时再调用构造函数，双方不会共用同一个实例。
ROSTER: list[Callable[[], Pokemon]] = [SparkMoth, VineDeer, TideOwl, EmberLynx, RockCrab]
