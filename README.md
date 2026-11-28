# URL Path Normalizer

Remove literal `.` and `..` path segments according to RFC 3986-style processing. Scheme, authority, query, and fragment are preserved. Percent-encoded dot characters are not decoded or treated as dot segments.

```powershell
python url_path_normalizer.py "https://example.test/a/../b?q=1#top"
```

The tool performs no network requests. Requires Python 3.10+ and uses only the standard library.

Run tests with `python -m unittest discover -s tests -v`.
