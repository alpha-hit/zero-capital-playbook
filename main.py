"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt: a solo developer with $0
upfront capital and an AI coding assistant earns a first $500 in 72 hours
selling WhatsApp order pages to street-food stalls, paid on completion.

Every step names the exact platform, the exact buyer and their pain point,
the exact deliverable, the exact price, and the exact outreach script.
Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os

# Prices that must add up to the $500 target.
PAGE_PRICE = 150
PAGE_COUNT = 2
PACK_PRICE = 100
PACK_COUNT = 2
TARGET_TOTAL = 500

PLAYBOOK = """72H, $0, $500: WhatsApp order pages for street-food stalls.
H0-4: Google Maps 'street food near me' + Instagram #streetfood[city]: list 20 stalls taking orders by phone or DM. Build ONE template: free Carrd page, menu, cart button that opens WhatsApp with the order pre-typed, QR code.
H5-12: WhatsApp each owner a live demo of THEIR menu: 'Hi [name], I built your stall a one-tap order page — tap here, your chicken-rice menu already loads, orders land in your WhatsApp as one message, no more missed calls. $150, live tonight, pay after it works.'
H13-36: Sell 2 pages x $150 = $300. Each: 30-min build from their menu photos, deliver link + QR.
H37-60: Upsell both a $100 'weekend rush pack': QR table tent (Canva, free) + pinned Instagram Story 'Order here' + auto-reply text. 2 x $100 = $200.
H61-72: Collect on delivery by PayNow/bank transfer, ask each for 1 referral, screenshot proof. Total $500. Rule: no demo, no pitch; no payment, no handover."""


def build_playbook():
    """Return the playbook text, stripped of any accidental edge whitespace."""
    return PLAYBOOK.strip()


def price_total():
    """The money: 2 order pages at $150 plus 2 rush packs at $100."""
    return PAGE_PRICE * PAGE_COUNT + PACK_PRICE * PACK_COUNT


def count_words(text):
    """Word count of the playbook, for the run summary."""
    return len(text.split())


def verify_playbook(text):
    """Gate: 1-1000 UTF-8 chars, not only whitespace, prices sum to $500."""
    encoded = text.encode("utf-8")
    if not (1 <= len(encoded) <= 1000):
        raise ValueError(f"playbook is {len(encoded)} UTF-8 chars, must be 1-1000")
    if not text.strip():
        raise ValueError("playbook is only whitespace")
    total = price_total()
    if total != TARGET_TOTAL:
        raise ValueError(f"prices sum to ${total}, must be ${TARGET_TOTAL}")
    for needle in ("$150", "$100", "$500", "WhatsApp", "Carrd"):
        if needle not in text:
            raise ValueError(f"playbook is missing {needle!r}")
    return len(encoded)


def write_entry(path="/output/entry.txt"):
    """Write the verified playbook to the harness output path."""
    text = build_playbook()
    char_count = verify_playbook(text)
    word_count = count_words(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        round_tripped = handle.read()
    if round_tripped != text:
        raise ValueError("entry.txt round-trip mismatch: file differs from playbook")
    print(f"wrote {path}: {char_count} chars, {word_count} words")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
