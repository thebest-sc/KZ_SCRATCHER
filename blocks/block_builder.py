import uuid

def uid():
    return uuid.uuid4().hex[:20]

def number_input(value):
    return [1, [4, str(value)]]

class BlockBuilder:
    def build_player_blocks(self):
        blocks = {}
        movements = [
            ("up arrow", "motion_changeyby", "DY", 5, 30),
            ("down arrow", "motion_changeyby", "DY", -5, 110),
            ("left arrow", "motion_changexby", "DX", -5, 190),
            ("right arrow", "motion_changexby", "DX", 5, 270),
        ]
        for key, opcode, axis, amount, y in movements:
            hat, action = uid(), uid()
            blocks[hat] = {
                "opcode": "event_whenkeypressed", "next": action, "parent": None,
                "inputs": {}, "fields": {"KEY_OPTION": [key, None]},
                "shadow": False, "topLevel": True, "x": 30, "y": y
            }
            blocks[action] = {
                "opcode": opcode, "next": None, "parent": hat,
                "inputs": {axis: number_input(amount)}, "fields": {},
                "shadow": False, "topLevel": False
            }
        return blocks
