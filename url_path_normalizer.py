"""Normalize dot segments in URL paths without touching query/fragment."""
from __future__ import annotations
import argparse
import json
from urllib.parse import urlsplit, urlunsplit

def remove_dot_segments(path: str) -> str:
    source = path
    output = ""
    while source:
        if source.startswith("../"):
            source = source[3:]
        elif source.startswith("./"):
            source = source[2:]
        elif source.startswith("/./"):
            source = source[2:]
        elif source == "/.":
            source = "/"
        elif source.startswith("/../"):
            source = source[3:]
            output = output.rsplit("/", 1)[0] if "/" in output else ""
        elif source == "/..":
            source = "/"
            output = output.rsplit("/", 1)[0] if "/" in output else ""
        elif source in {".", ".."}:
            source = ""
        else:
            start = 1 if source.startswith("/") else 0
            next_slash = source.find("/", start)
            if next_slash == -1:
                output += source
                source = ""
            else:
                output += source[:next_slash]
                source = source[next_slash:]
    return output

def normalize_url(value: str) -> str:
    parts = urlsplit(value)
    normalized = urlunsplit((parts.scheme, parts.netloc, remove_dot_segments(parts.path), parts.query, parts.fragment))
    before_fragment = value.partition("#")[0]
    has_query_delimiter = "?" in before_fragment
    has_fragment_delimiter = "#" in value
    if has_query_delimiter and not parts.query:
        prefix, separator, fragment = normalized.partition("#")
        normalized = prefix + "?" + (separator + fragment if separator else "")
    if has_fragment_delimiter and not parts.fragment:
        normalized += "#"
    return normalized

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Remove dot segments from a URL path while preserving other components.")
    parser.add_argument("urls", nargs="+")
    args = parser.parse_args(argv)
    results = [{"input": value, "normalized": normalize_url(value)} for value in args.urls]
    print(json.dumps(results[0] if len(results) == 1 else results, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__": raise SystemExit(main())
