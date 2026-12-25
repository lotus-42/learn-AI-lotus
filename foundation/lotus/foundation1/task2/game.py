import sys
from character import Character
from data import SCENES
import manager


class Game:
    current_target: Character
    scene_id: int
    line_id: int

    def __init__(self) -> None:
        self.current_target = Character(None, None, 0)
        self.scene_id = 0
        self.line_id = 0

    def save_game(self) -> None:
        data: manager.SaveData = {
            "target": self.current_target.name,
            "affinity": self.current_target.affinity,
            "save_scene_id": self.scene_id,
            "save_line_id": self.line_id,
        }

        manager.save(data)
        print("存档成功")

    def start(self) -> None:
        while True:
            print("欢迎来到校园if恋，请选择")
            choice = input("1.新游戏\n2.读档")

            if choice == "1":
                self.current_target.name = None
                self.current_target.affinity = 0
                self.scene_id = 0
                self.line_id = 0
                break

            elif choice == "2":
                data = manager.load()

                if data != {}:  # 读存档需要放在游戏开始时

                    self.current_target.name = data["target"]
                    self.current_target.affinity = data["affinity"]
                    self.scene_id = data["save_scene_id"]
                    self.line_id = data["save_line_id"]

                    print("读档成功")
                    break

                else:
                    print("请先进行新游戏并存档")

            else:
                print("请输入正确选项")



        if self.current_target.name is not None:
            self.story_loop()
            return

        if self.scene_id == 0:
            self.show_story()

        if self.scene_id <= 1:
            if self.scene_senpai():
                return

        if self.scene_id <= 2:
            if self.scene_xiaobai():
                return

        if not self.scene_jiejie():
            print("\n啥，眼前三妹子都不要？？死现充别玩 galgame")

    def show_story(self) -> None:


        lines = SCENES[self.scene_id]
        for self.line_id in range(self.line_id, len(lines)):
            print(lines[self.line_id])

            choice = input("（按回车继续,或按s存档）")
            if choice == "s":
                self.save_game()
                input("按回车继续")
        #更新场景
        self.scene_id+=1
        self.line_id=0

    def scene_senpai(self) -> bool:

        self.show_story()

        choice = input(
            "1. 主动表现兴趣，拿起一只笔作画\n2. 表示抱歉，没兴趣，转身离开\n请选择："
        )
        if choice == "1":
            print("\n你随手挑起一只笔，在纸上几笔勾勒出惊艳的图案，引得周围阵阵惊呼。")
            print("学姐目光一震，眼神变得格外认真。你进入【学姐线】！")
            self.current_target.name = "学姐"
            self.story_loop()
            return True
        else:
            print("在纵目睽睽下，你扬长而去。")
            return False

    def scene_xiaobai(self) -> bool:

        self.show_story()

        choice = input("1. 主动帮她解题\n2. 敷衍几句，转身离开\n请选择：")
        #  两种选择 如果选择了 1 则进入该位角色的故事线 并返回 True 如果选择了 2 则进入下一位角色的选择 并且返回 False
        # 注意 除了判断外 你可以同时输出角色的反应

        if choice == "1":
            print(
                "你随手拿起随身携带的笔记本，打开vscode行云流水地敲下了算法题答案，并且达到了o(1/n)的复杂度（不是）"
            )
            print("小白看你的目光多出了几分崇拜。你进入【小白线】")
            self.current_target.name = "小白"
            self.story_loop()
            return True
        else:
            print("你选择了视而不见")
            return False

    def scene_jiejie(self) -> bool:

        self.show_story()

        choice = input(
            "1. 缓缓低眉，毫不在意的开始解释\n2. 头也不抬，保持敲代码的状态\n请选择："
        )
        if choice == "1":
            print("wiqjd")
            print("dwijq")
            self.current_target.name = "姐姐"
            self.story_loop()
            return True
        else:
            print("你断然拒绝了大姐姐")
            return False

    def story_loop(self) -> None:
        print("温馨提示,游戏过程中可随时按s进行存档")
        """角色线主循环"""
        while True:
            print("\n你要做什么？")
            print("1. 和她聊天")
            print("2. 送她礼物")
            print("3. 查看好感度")
            print("4. 离开（退出游戏）")
            print("5,存档")

            choice = input("请输入选项：")

            # 输入 1---关于聊天的内容可以自己构思 也可以从剧本中截取
            if choice == "1":  # 记得加引号

                Character.talk(self.current_target)

            # 输入 2----
            elif choice == "2":
                gifts = [
                    "鲜花",
                    "编程笔记",
                    "奶茶",
                    "奇怪的石头",
                    "精致的钢笔",
                    "可爱玩偶",
                    "夜宵外卖",
                ]
                print("请选择以下礼物")
                print("鲜花 编程笔记 奶茶 奇怪的石头 精致的钢笔 可爱玩偶 夜宵外卖")
                gift = input()
                if gift in gifts:

                    Character.give_gift(self.current_target, gift)  # 这里的self是什么？

                else:
                    print("请选择恰当的礼物")
            # 输入 3----
            elif choice == "3":
                print(f"当前好感度为{self.current_target.affinity}")

            elif choice == "4":
                print("你选择离开，游戏结束。")
                sys.exit(0)

            elif choice == "s":
                data: manager.SaveData = {
                    "target": self.current_target.name,
                    "affinity": self.current_target.affinity,
                    "save_scene_id": self.scene_id,
                    "save_line_id": self.line_id,
                }

                manager.save(data)
                print("存档成功")

            else:
                print("无效输入，请重新选择。")

            if self.current_target.check_ending():
                break


if __name__ == "__main__":
    game = Game()
    game.start()
