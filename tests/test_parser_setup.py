import pytest
from src.parser import Parser


def test_parser_initialization():
    parser = Parser()
    assert parser is not None

    # Test parsing a simple python string
    source_code = "print('hello')"
    tree = parser.parse(bytes(source_code, "utf8"))
    assert tree.root_node.type == "module"
