# todo-report

Collects `TODO`, `FIXME` and `HACK` comments from your project into a Markdown report. Python 3.8+, no dependencies.

## Usage

```bash
python todo_report.py path/to/project
python todo_report.py . -o TODO.md
```

## Limitations

Matching is line based, so a marker inside a string literal may also be reported.

## Tests

```bash
python -m unittest discover -s tests -t .
```

## License

MIT
