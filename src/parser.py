from tree_sitter import Language, Parser as TSParser, Query, QueryCursor
import tree_sitter_python as tspython


class Parser:
    def __init__(self):
        self.language = Language(tspython.language())
        self.parser = TSParser(self.language)

    def parse(self, source_code: bytes):
        return self.parser.parse(source_code)


def get_comments_list(source: str) -> list[str]:
    """Return a list of all comments in given source"""
    p = Parser()
    tree = p.parse(bytes(source, "utf8"))

    query = Query(p.language, "(comment) @comment")
    cursor = QueryCursor(query)
    captures_dict = cursor.captures(tree.root_node)

    comments = []
    if "comment" in captures_dict:
        for node in captures_dict["comment"]:
            comments.append(node.text.decode("utf8"))

    return comments


def remove_comments(source: str, line_range: tuple[int, int]) -> str:
    """Remove comments from source string while preserving structure.
    If line_range is provided (start_line, end_line), only comments within
    that inclusive range are removed. Line numbers are 1-based.
    """
    p = Parser()
    source_bytes = bytes(source, "utf8")
    tree = p.parse(source_bytes)

    query = Query(p.language, "(comment) @comment")
    cursor = QueryCursor(query)
    captures_dict = cursor.captures(tree.root_node)

    if "comment" not in captures_dict:
        return source

    nodes = captures_dict["comment"]

    # Filter nodes by range if provided
    if line_range:
        start_line, end_line = line_range
        # Tree-sitter rows are 0-based, so subtract 1 from 1-based input
        nodes = [
            n
            for n in nodes
            if (n.start_point[0] + 1) >= start_line
            and (n.start_point[0] + 1) <= end_line
        ]
        if not nodes:
            raise ValueError(
                f"No comments found in the specified range: {start_line}-{end_line}"
                if start_line != end_line
                else f"No comments found on line {start_line}"
            )

    # Sort nodes by start_byte in descending order to avoid offset shift
    nodes.sort(key=lambda n: n.start_byte, reverse=True)

    result_bytes = bytearray(source_bytes)
    for node in nodes:
        # Delete the comment bytes
        del result_bytes[node.start_byte : node.end_byte]

    return result_bytes.decode("utf8")


def parse_expression(expression: str) -> tuple[str, tuple[int, int] | None]:
    """Parse expression like 'file.py#1-2' or 'file.py#5' or 'file.py'.
    Returns (filename, (start_line, end_line)) or (filename, None).
    Line numbers are 1-based.
    """
    if "#" not in expression:
        return expression, None

    filename, range_part = expression.split("#", 1)
    if not range_part:
        return filename, None

    if "-" in range_part:
        try:
            start_str, end_str = range_part.split("-", 1)
            return filename, (int(start_str), int(end_str))
        except ValueError:
            raise ValueError(f"Invalid range format: {range_part}")
    else:
        try:
            line = int(range_part)
            return filename, (line, line)
        except ValueError:
            raise ValueError(f"Invalid range format: {range_part}")
