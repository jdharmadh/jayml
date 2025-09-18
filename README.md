# JayML

JayML is a simple, human-readable configuration file format with a Python parser. It supports key-value pairs, arrays, numbers, strings, and comments, making it ideal for configuration files, data serialization, and structured text processing.

## Installation

Ensure you have PLY installed:

```bash
pip install ply
```

## Usage

Parse data from a JayML file:

```python
result: Dict = jayml.from_file("myfile.jayml")
```

Parse data from a string:
```python
result: Dict = jayml.from_string("key: value\n key2: value2")
```

Print from the command line:
```bash
python jayml.py myfile.jayml
```

## Syntax Examples
```jayml
simple_key: simple_value
key_with_underscores: value_with_underscores
quoted_key: "quoted value"
special_chars: "value with !@#$%^&*()+={}|:<>?[]';.,"
escaped_quotes: "value with \"escaped\" quotes"
empty_quoted: ""


string_array: [apple, banana, cherry]
quoted_string_array: ["apple", "banana", "cherry"]
mixed_quotes: [apple, "banana", cherry]
empty_array: []

# This is a hash comment
// This is a slash comment
key_with_comment: value // Inline comment
hash_comment_key: value # Hash style inline comment

number_key: 42
```

## Output Format

The parser returns a list of tuples, where each tuple represents a key-value pair:

```python
[('simple_key', 'simple_value'), ('number_key', 42), ('array_key', ['item1', 'item2'])]
```

## TODO
- Support floats
- Fix empty arrays and array typing