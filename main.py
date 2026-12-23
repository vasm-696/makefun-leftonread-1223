"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence to /output/entry.txt: a barely believable
excuse with a twist ending, revised from several candidates
(shower, car, Future Me, cat) down to the shower version.
"""

import os

SENTENCE = (
    "Sorry, I read it in the shower with wet hands, composed the "
    "perfect reply in my head, and my brain filed it as sent — "
    "I've been at peace ever since with a conversation only I attended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
