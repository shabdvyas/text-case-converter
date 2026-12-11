# Text Case Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert text between UPPER, lower, Title, Sentence, snake_case, kebab-case, camelCase, and PascalCase in one command.

## Features

- 8 case styles in one tool
- `--all` shows every style at once for comparison
- Smart word splitting handles spaces, dashes, underscores, and camelCase input
- Pure Python standard library — no dependencies

## How to Run

```bash
python text_case_converter.py "hello world" --to snake
python text_case_converter.py "hello world" --all
```

## Example Output

```
upper    : HELLO WORLD
lower    : hello world
title    : Hello World
sentence : Hello world
snake    : hello_world
kebab    : hello-world
camel    : helloWorld
pascal   : HelloWorld
```

## Author

**Shabd Vyas** — Junior AI Engineer
