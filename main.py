"""Entry for 'The Song on Repeat in Your Headphones the Longest'."""

from pathlib import Path

ENTRY_LINE = (
    'I looped the beat switch in Frank Ocean\'s "Nights" 312 times in my headphones '
    'after quitting my $94,000 Seattle job at 4:15 p.m., waiting for my own clean '
    'split; only my marriage got one.'
)


def main() -> None:
    print(ENTRY_LINE)
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
