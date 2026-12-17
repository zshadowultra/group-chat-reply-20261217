"""Entry for make.fun bounty u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26."""
import os

ENTRY = 'Official ruling: the next person to send a voice note longer than the argument itself loses by default.'


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
