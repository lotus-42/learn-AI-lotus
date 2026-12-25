import json
from typing import TypedDict, cast
from pathlib import Path


class SaveData(TypedDict):
    target: str | None
    affinity: int
    save_scene_id: int
    save_line_id: int


save_file: Path = Path(__file__).with_name("save_file.json")

#global st: bool = False 不要用这种方法判断是否存档过，不然每次调用都会重新赋值


def save(data: SaveData) -> None:

    with open(save_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load() -> SaveData:
    if not save_file.exists(): #这样判断更好
        return cast(SaveData, {})

    with open(save_file, "r", encoding="utf-8") as f:
        data = cast(SaveData, json.load(f))

    return data
