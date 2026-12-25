
from __future__ import annotations

import random

from pokemon import ROSTER, Pokemon
from skills import Skill


def read_choices(limit: int, count: int = 1) -> list[int]:
    """读取从 1 开始的编号，转成从 0 开始的列表下标。"""
    valid = {str(i) for i in range(1, limit + 1)}
    while True:
        line = input("请输入编号（q 退出）> ").strip().lower()
        if line == "q":
            raise SystemExit("已退出对战。")
        parts = line.replace("，", " ").replace(",", " ").split()
        if len(parts) == count and len(set(parts)) == count and set(parts) <= valid:
            return [int(part) - 1 for part in parts]
        print(f"请在 1 到 {limit} 中选 {count} 个不同的编号，用空格分隔。")


def choose_team(computer: bool) -> list[Pokemon]:
    if computer:
        classes = random.sample(ROSTER, 3)
        owner = "电脑的"
    else:
        print("选择 3 名队员，用空格分隔，例如 1 2 4。")
        for i, role in enumerate(ROSTER, 1):
            p = role()
            print(f"{i}. {p.name}（{p.element}） HP {p.hp}  攻击 {p.attack}  "
                  f"防御 {p.defense}  闪避 {p.dodge:.0%}")
            print("   " + " / ".join(str(skill) for skill in p.skills))
        classes = [ROSTER[i] for i in read_choices(len(ROSTER), 3)]
        owner = "你的"

    team = [role() for role in classes]
    for member in team:
        member.owner = owner
    print(owner + "队伍：" + "、".join(p.name for p in team))
    return team


def choose_member(team: list[Pokemon], computer: bool) -> Pokemon:
    available = [p for p in team if p.alive]
    if computer:
        member = random.choice(available)
    elif len(available) == 1:
        member = available[0]
    else:
        print("请选择出战队员：")
        for i, p in enumerate(available, 1):
            print(f"{i}. {p}")
        member = available[read_choices(len(available))[0]]
    print(f"{member.label} 出战！")
    return member


def choose_skill(user: Pokemon, computer: bool) -> Skill:
    if computer:
        return random.choice(user.skills)
    print(f"请选择{user.name}的技能：")
    for i, skill in enumerate(user.skills, 1):
        print(f"{i}. {skill}")
    return user.skills[read_choices(len(user.skills))[0]]


def take_action(user: Pokemon, target: Pokemon, computer: bool,
                counter: bool = False) -> None:
    if not user.alive or not target.alive:
        return
    if user.paralyzed:
        print(f"{user.label} 因麻痹跳过本次行动。")
        user.paralyzed = False
        return

    if user.charging is not None:
        skill = user.charging
        user.charging = None
    else:
        skill = choose_skill(user, computer)
        if skill.needs_charge:
            user.charging = skill
            print(f"{user.label} 开始为{skill.name}蓄力！")
            return

    print(f"{user.label} 使用了{skill.name}！")
    dodged = skill.execute(user, target)
    # 反击也可能被闪避，但不会再触发下一次反击。
    if dodged and target.counter_on_dodge and not counter:
        print(f"{target.label} 获得一次反击机会！")
        take_action(target, user, not computer, counter=True)


class Play:
    def __init__(self) -> None:
        self.player_team = choose_team(computer=False)
        self.computer_team = choose_team(computer=True)
        self.player = choose_member(self.player_team, computer=False)
        self.enemy = choose_member(self.computer_team, computer=True)

    def check_teams(self) -> bool:
        """先判断全队是否昏厥，再为仍有队员的一方换人。"""
        player_alive = any(p.alive for p in self.player_team)
        computer_alive = any(p.alive for p in self.computer_team)
        if not player_alive and not computer_alive:
            print("双方均已全员昏厥，平局！")
            return False
        if not player_alive:
            print("你的队伍全员昏厥，电脑获胜。")
            return False
        if not computer_alive:
            print("电脑队伍全员昏厥，你赢了！")
            return False
        if not self.player.alive:
            self.player = choose_member(self.player_team, computer=False)
        if not self.enemy.alive:
            self.enemy = choose_member(self.computer_team, computer=True)
        return True

    def run(self) -> None:
        turn = 0
        while self.check_teams():
            turn += 1
            print(f"\n========== 第 {turn} 回合 ==========")
            self.player.begin()
            self.enemy.begin()
            if not self.player.alive or not self.enemy.alive:
                continue
            print(self.player)
            print(self.enemy)
            take_action(self.player, self.enemy, computer=False)
            # 有人昏厥时立即结束本回合，替补从下一回合开始行动。
            if self.player.alive and self.enemy.alive:
                take_action(self.enemy, self.player, computer=True)


if __name__ == "__main__":
    try:
        print("雾谷擂台  |  三对三元素对战")
        print("克制关系：火 → 草 → 电 → 水 → 火，草也克制水。岩属性中立。")
        Play().run()
    except (EOFError, KeyboardInterrupt):
        print("\n已退出对战。")
