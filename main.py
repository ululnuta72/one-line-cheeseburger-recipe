#!/usr/bin/env python3
"""Emit a single-sentence cheeseburger recipe to entry.txt.

The bounty asks for exactly one line of plain text. This script keeps
that sentence in one constant, sanity-checks its shape before doing
anything with it, then drops it into the output folder the runner
points us at (falling back to /output when nothing is configured).
"""

import os

# The whole recipe, start to finish, in the order you would cook it:
# bun first, then the patty, then cheese, then the sharp toppings.
RECIPE_SENTENCE = (
    "Toast a soft bun golden, sear a thin 45g beef patty 40 seconds a side, "
    "salt it, melt American cheese on top, add 2 pickles, diced onion, "
    "ketchup and mustard."
)

MAX_SENTENCE_LENGTH = 160
OUTPUT_FILENAME = "entry.txt"
FALLBACK_OUTPUT_FOLDER = "/output"


def check_sentence_shape(sentence):
    """Reject anything that is not one tidy ASCII line.

    Every rule is checked on its own so a failure message points at
    the exact problem instead of a vague "bad format".
    """
    if sentence == "":
        raise ValueError("the recipe sentence is empty")
    if len(sentence) > MAX_SENTENCE_LENGTH:
        raise ValueError(
            "recipe sentence runs %d characters; the cap is %d"
            % (len(sentence), MAX_SENTENCE_LENGTH)
        )
    if sentence.strip() != sentence:
        raise ValueError("recipe sentence has stray space at an edge")
    if "  " in sentence:
        raise ValueError("recipe sentence contains a double space")
    for character in sentence:
        code = ord(character)
        if code > 127:
            raise ValueError("recipe sentence must stay within plain ASCII")
        if code < 32 or code == 127:
            # This also covers tabs, carriage returns and newlines,
            # which is what keeps the output to a single line.
            raise ValueError("recipe sentence contains a control character")


def resolve_output_folder():
    """Pick the destination folder from the environment, if given.

    A blank value counts as "not configured", so the runner can leave
    the variable unset or empty and still land in the default folder.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return FALLBACK_OUTPUT_FOLDER


def write_recipe_file(folder, sentence):
    """Create the folder when needed and store the sentence inside."""
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence)
        handle.write("\n")
    return destination


def run():
    check_sentence_shape(RECIPE_SENTENCE)
    write_recipe_file(resolve_output_folder(), RECIPE_SENTENCE)
    print(RECIPE_SENTENCE)


if __name__ == "__main__":
    run()
