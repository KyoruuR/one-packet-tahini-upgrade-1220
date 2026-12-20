"""One Packet, One Genius Upgrade: print the entry sentence.

The single upgrade is tahini whisked into the hot broth. It needs no
extra cooking, emulsifies with the packet seasoning, and turns a thin
broth creamy and sesame-rich, in the direction of tantanmen.
"""

import os

ENTRY = (
    "Whisk a heaped spoon of tahini into the steaming broth and it turns "
    "pale-gold and velvety, its nutty toasted-sesame richness clinging to "
    "every springy strand like tantanmen."
)

assert 1 <= len(ENTRY) <= 180
assert ENTRY.count(".") == 1


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
