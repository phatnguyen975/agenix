"""A deliberately small YAML 1.2 subset for managed records."""

import math
import re
from collections.abc import Hashable
from typing import Any

import yaml
from yaml.nodes import MappingNode, Node, ScalarNode

from .core import MAX_BYTES, Invalid, Record, mapping, require

INTEGER = re.compile(r"-?(?:0|[1-9][0-9]*)")
FLOAT = re.compile(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+(?:[eE][+-]?[0-9]+)?|[eE][+-]?[0-9]+)")
AMBIGUOUS = re.compile(
    r"(?i)^(?:[-+.]?[0-9]|[-+]?\.?(?:inf|nan)$|(?:yes|no|on|off|y|n|true|false|null|~|<<|=)$)"
)


class Loader(yaml.SafeLoader):
    """Keep scalar resolution local and reject aliases before expansion."""

    def compose_node(self, parent: Node | None, index: Any) -> Node:
        event = self.peek_event()
        if getattr(event, "anchor", None) or getattr(event, "tag", None):
            raise Invalid("Explicit tags, anchors and aliases are not supported")
        node: Node | None = super().compose_node(parent, index)
        if node is None:
            raise Invalid("Malformed YAML or invalid UTF-8")
        return node

    def construct_mapping(self, node: MappingNode, deep: bool = False) -> dict[Hashable, Any]:
        result: dict[Hashable, Any] = {}
        for key, child in node.value:
            name = self.construct_object(key, deep=True)
            require(
                isinstance(name, str) and name.strip() and name != "<<",
                "Expected string keys",
            )
            require(name not in result, f"Duplicate key on line {key.start_mark.line + 1}")
            result[name] = self.construct_object(child, deep=True)
        return result

    def construct_scalar(self, node: ScalarNode | MappingNode) -> Any:
        if isinstance(node, MappingNode):
            raise Invalid("Expected a scalar")
        value = node.value
        if node.style is not None:
            return value
        if value in {"true", "false", "null"}:
            return {"true": True, "false": False, "null": None}[value]
        if INTEGER.fullmatch(value):
            return int(value)
        if FLOAT.fullmatch(value):
            number = float(value)
            require(math.isfinite(number), "Non-finite number")
            return number
        if not value or AMBIGUOUS.match(value):
            raise Invalid(f"Quote ambiguous scalar on line {node.start_mark.line + 1}")
        return value


Loader.yaml_implicit_resolvers = {}


def load(data: bytes) -> Record:
    require(len(data) <= MAX_BYTES, "Record exceeds size limit")
    try:
        text = data.decode("utf-8")
        return mapping(yaml.load(text, Loader=Loader))
    except Invalid:
        raise
    except (yaml.YAMLError, ValueError, RecursionError, OverflowError):
        raise Invalid("Malformed YAML or invalid UTF-8") from None
