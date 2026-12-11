"""Text Case Converter — convert text between UPPER, lower, Title, snake, kebab,
camelCase, PascalCase and Sentence case.

Usage:
    python text_case_converter.py "hello world" --all
    python text_case_converter.py "hello world" --to snake
"""
import argparse
import re


def split_words(text):
    """Split text into words on spaces, dashes, underscores and case changes."""
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return [w for w in re.split(r"[\s_\-]+", text) if w]


def convert(text, style):
    """Convert `text` to the requested case style."""
    words = split_words(text)
    if not words:
        return ""
    lower = [w.lower() for w in words]
    if style == "upper":
        return " ".join(lower).upper()
    if style == "lower":
        return " ".join(lower)
    if style == "title":
        return " ".join(w.capitalize() for w in lower)
    if style == "sentence":
        joined = " ".join(lower)
        return joined[0].upper() + joined[1:] if joined else joined
    if style == "snake":
        return "_".join(lower)
    if style == "kebab":
        return "-".join(lower)
    if style == "camel":
        return lower[0] + "".join(w.capitalize() for w in lower[1:])
    if style == "pascal":
        return "".join(w.capitalize() for w in lower)
    raise ValueError(f"Unknown style: {style}")


STYLES = ["upper", "lower", "title", "sentence", "snake", "kebab", "camel", "pascal"]


def main():
    parser = argparse.ArgumentParser(description="Convert text between case styles.")
    parser.add_argument("text", help="Text to convert")
    parser.add_argument("--to", choices=STYLES, default=None,
                        help="Target case style")
    parser.add_argument("--all", action="store_true",
                        help="Show all case styles")
    args = parser.parse_args()
    if args.all:
        for style in STYLES:
            print(f"{style:9}: {convert(args.text, style)}")
    elif args.to:
        print(convert(args.text, args.to))
    else:
        parser.error("Use --to STYLE or --all.")


if __name__ == "__main__":
    main()
