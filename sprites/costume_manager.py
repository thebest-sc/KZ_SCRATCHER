import hashlib

def player_svg():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100">'
            '<circle cx="50" cy="50" r="38" fill="#2787e8" stroke="#15345a" stroke-width="5"/>'
            '<circle cx="38" cy="43" r="5" fill="white"/><circle cx="62" cy="43" r="5" fill="white"/>'
            '<path d="M35 63 Q50 76 65 63" fill="none" stroke="white" stroke-width="5" stroke-linecap="round"/>'
            '</svg>').encode("utf-8")

def asset_id(data):
    return hashlib.md5(data).hexdigest()
