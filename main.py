#!/usr/bin/env python3
"""
Surge Pricing at the Front Door -- entry 1 craft notes.

The prediction works because it never leaves the hallway.
No flying car hovers over the joke, no robot butler winks,
and no moon colony is asked to carry the punchline.
Instead the future arrives as a billing feature,
bolted onto a door the reader already walks through.

A smart lock is the perfect landlord instrument:
it already knows when you come home,
it already decides who counts as a guest,
and it already logs the hour without being asked.
Adding surge pricing merely gives that knowledge a price,
the way ride apps taught everyone that rain costs extra.

The three triggers escalate in a deliberate order.
Late is ordinary and faintly shameful, like a curfew.
Drunk is personal; the lock is now judging your evening.
A guest it has not approved is the darkest turn,
because approval implies a form, a queue, a rejection,
and a landlord quietly vetting your love life by software.

That guest clause is where eerie plausibility bites.
Buildings already register visitors, deposits, and fobs,
so pre-approval is only one policy update away.
The horror is not that the lock can refuse entry;
it is that it lets you in, then invoices the exception.

Quotability comes from the familiar phrase surge pricing
landing where no one expects a market: your own front door.
Rent already buys the home, yet access becomes metered,
so the line compresses a whole rental economy into a tap.
It stays under the character cap with room to breathe,
one sentence, no setup, and the landlord never appears --
only his lock, collecting.
"""

import os

ENTRY = (
    "In 2030 your landlord's smart lock will charge surge pricing "
    "for coming home late, drunk, or with a guest it hasn't approved."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
