import random



point_order = ["大王", "小王", "2", "A", "K", "Q", "J", "10",
               "9", "8", "7", "6", "5", "4", "3"]
suit_order = ["黑桃", "红桃", "梅花", "方块"]

#初始化牌库
poker = {}
for point in ["3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A", "2"]:
    for suit in suits:
        poker[suit + point] = 1
poker["小王"] = 1
poker["大王"] = 1

player1_poker = {}
player2_poker = {}
player3_poker = {}

#需要用copy，不然只是引用
left_poker = poker.copy()


def card_key(card: str):
    if card in ("大王", "小王"):
        return (point_order.index(card), 0)
    suit = card[:2]      # 花色是 2 个字
    point = card[2:]     # 剩下的是点数
    return (point_order.index(point), suit_order.index(suit))


def distribute(player: dict) -> None:
    cnt = 0
    while cnt < 17:
        point = random.choice(list(poker))
        if left_poker[point] > 0:
            cnt += 1
            left_poker[point] -= 1
            if point in player:
                player[point] += 1
            else:
                player[point] = 1


distribute(player1_poker)
distribute(player2_poker)
distribute(player3_poker)


def save(file_name: str, player_poker: dict) -> None:
    with open(file_name, "w", encoding="utf-8") as f:
        cards = sorted([c for c in player_poker if player_poker[c] > 0],
                       key=card_key)
        for i in cards:
            f.write(f"{i}:{player_poker[i]}张\n")


save("D:/桌面/player1.txt", player1_poker)
save("D:/桌面/player2.txt", player2_poker)
save("D:/桌面/player3.txt", player3_poker)
save("D:/桌面/others.txt", left_poker)