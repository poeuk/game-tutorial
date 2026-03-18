"""
던전 탈출 게임 v0.1 - 버그가 숨어있어요!

미션: Claude Code를 사용해서 이 코드의 버그를 찾고 수정하세요.

버그 힌트:
1. 플레이어 체력이 이상하게 계산됩니다
2. 아이템 획득이 제대로 작동하지 않습니다
3. 게임 종료 조건에 문제가 있습니다
"""

import random


ROOMS = {
    "입구": {
        "description": "차갑고 어두운 던전 입구입니다. 북쪽으로 복도가 보입니다.",
        "exits": {"north": "복도"},
        "item": None,
    },
    "복도": {
        "description": "좁은 복도입니다. 동쪽에 보물창고, 서쪽에 함정방이 보입니다.",
        "exits": {"south": "입구", "east": "보물창고", "west": "함정방"},
        "item": "열쇠",
    },
    "보물창고": {
        "description": "반짝이는 보물들이 가득합니다!",
        "exits": {"west": "복도"},
        "item": "보물",
    },
    "함정방": {
        "description": "바닥에 함정이 보입니다. 조심하세요!",
        "exits": {"east": "복도", "north": "보스방"},
        "item": "방패",
    },
    "보스방": {
        "description": "거대한 드래곤이 잠들어 있습니다!",
        "exits": {"south": "함정방"},
        "item": None,
    },
}


class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.max_hp = 100
        self.inventory = []
        self.current_room = "입구"

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        print(f"💥 {amount} 데미지를 받았습니다! 현재 HP: {self.hp}")

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)
        print(f"💚 {amount} HP 회복! 현재 HP: {self.hp}")

    def pick_up_item(self, item):
        if item in self.inventory:
            print(f"🎒 이미 {item}을(를) 가지고 있습니다!")
            return False
        self.inventory.append(item)
        print(f"🎒 {item}을(를) 획득했습니다!")
        return True

    def is_alive(self):
        return self.hp > 0


class Game:
    def __init__(self):
        name = input("플레이어 이름을 입력하세요: ")
        self.player = Player(name)
        self.game_over = False
        self.won = False

    def current_room_info(self):
        room_name = self.player.current_room
        room = ROOMS[room_name]
        print(f"\n{'='*40}")
        print(f"📍 현재 위치: {room_name}")
        print(f"📝 {room['description']}")

        if room["item"]:
            print(f"✨ 바닥에 {room['item']}이(가) 있습니다.")

        exits = ", ".join(room["exits"].keys())
        print(f"🚪 이동 가능: {exits}")
        print(f"❤️  HP: {self.player.hp}/{self.player.max_hp}")
        print(f"🎒 인벤토리: {self.player.inventory if self.player.inventory else '비어있음'}")

    def move(self, direction):
        room = ROOMS[self.player.current_room]
        if direction in room["exits"]:
            self.player.current_room = room["exits"][direction]
            print(f"\n➡️  {self.player.current_room}으로 이동했습니다.")

            # 함정방 진입 시 데미지
            if self.player.current_room == "함정방":
                print("⚠️  함정을 밟았습니다!")
                self.player.take_damage(30)
                if not self.player.is_alive():
                    print("\n💀 쓰러졌습니다... 게임 오버!")
                    self.game_over = True
                    return

            # 보스방 진입 시 보스 전투
            if self.player.current_room == "보스방":
                self.boss_battle()
        else:
            print("❌ 그쪽으로는 갈 수 없습니다.")

    def pick_up(self):
        room = ROOMS[self.player.current_room]
        if room["item"]:
            item = room["item"]
            if self.player.pick_up_item(item):
                room["item"] = None
        else:
            print("여기에는 아이템이 없습니다.")

    def boss_battle(self):
        print("\n🐉 드래곤이 깨어났습니다!")

        if "방패" in self.player.inventory:
            print("🛡️  방패로 드래곤의 공격을 막았습니다!")
            damage = random.randint(5, 15)
        else:
            print("방패가 없어서 그대로 맞았습니다!")
            damage = random.randint(30, 50)

        self.player.take_damage(damage)

        if not self.player.is_alive():
            print("\n💀 당신은 쓰러졌습니다... 게임 오버")
            self.game_over = True
            return

        # 보물이 있으면 승리
        if "보물" in self.player.inventory:
            print("\n🏆 보물의 힘으로 드래곤을 물리쳤습니다!")
            self.won = True
            self.game_over = True
        else:
            print("\n드래곤을 물리쳤지만 보물이 없어서 탈출하지 못했습니다...")
            print("보물창고로 돌아가세요!")

    def run(self):
        print("🏰 던전 탈출 게임에 오신 것을 환영합니다!")
        print("명령어: north/south/east/west (이동), pick (아이템 획득), quit (종료)")

        while not self.game_over:
            self.current_room_info()
            command = input("\n무엇을 하시겠습니까? ").strip().lower()

            if command in ["north", "south", "east", "west"]:
                self.move(command)
            elif command == "pick":
                self.pick_up()
            elif command == "quit":
                print("게임을 종료합니다.")
                break
            else:
                print("❓ 알 수 없는 명령어입니다.")

        if self.won:
            print(f"\n🎉 축하합니다, {self.player.name}! 던전을 탈출했습니다!")


if __name__ == "__main__":
    game = Game()
    game.run()
