"""Build language-agnostic semantic token rules with Regular and Smart Italic support."""

from __future__ import annotations

from src.palettes.schema import ThemePalette


def _style(color: str, italic: bool = False, bold: bool = False, strikethrough: bool = False) -> dict[str, object]:
    rule: dict[str, object] = {
        "foreground": color,
        "italic": italic,
    }
    if bold:
        rule["bold"] = True
    if strikethrough:
        rule["strikethrough"] = True
    return rule


def build_semantic_tokens(p: ThemePalette, italic: bool) -> dict[str, dict[str, object]]:
    # NOTE: Intentionally omit generic "variable" here so Pylance's "variable" token
    # on instance attributes (self.name, item.contrast) does not overwrite TextMate's
    # meta.attribute.python rule. Regular variables cleanly inherit p.fg from TextMate.
    return {
        # Comments & Keywords
        "comment": _style(p.comment, italic=italic),
        "keyword": _style(p.keyword, italic=italic),

        # Literals
        "string": _style(p.string),
        "number": _style(p.number),
        "regexp": _style(p.escape),
        "builtinConstant": _style(p.builtin_constant),

        # Decorators & Macros (High-specificity beats builtin class overrides like @property)
        "decorator": _style(p.decorator, italic=italic),
        "*.decorator": _style(p.decorator, italic=italic),
        "function.decorator": _style(p.decorator, italic=italic),
        "function.builtin.decorator": _style(p.decorator, italic=italic),
        "function.defaultLibrary.decorator": _style(p.decorator, italic=italic),
        "class.decorator": _style(p.decorator, italic=italic),
        "class.builtin.decorator": _style(p.decorator, italic=italic),
        "class.decorator.builtin": _style(p.decorator, italic=italic),
        "class.defaultLibrary.decorator": _style(p.decorator, italic=italic),
        "macro": _style(p.decorator, italic=italic),

        # Types, Classes, Structs, Interfaces & Enums
        "class": _style(p.class_type),
        "class.declaration": _style(p.class_type),
        "struct": _style(p.class_type),
        "interface": _style(p.class_type),
        "enum": _style(p.class_type),
        "type": _style(p.class_type),
        "typeParameter": _style(p.class_type),
        "class.builtin": _style(p.builtin_type),
        "class.defaultLibrary": _style(p.builtin_type),
        "type.defaultLibrary": _style(p.builtin_type),

        # Functions & Methods
        "function": _style(p.function),
        "function.builtin": _style(p.function),
        "function.defaultLibrary": _style(p.function),
        "method": _style(p.function),
        "method.defaultLibrary": _style(p.function),
        "magicFunction": _style(p.function),

        # Constants, Magic Builtins, Enums & Properties
        "variable.builtin": _style(p.constant),
        "variable.defaultLibrary": _style(p.builtin_type),
        "variable.readonly": _style(p.constant),
        "variable.readonly.defaultLibrary": _style(p.builtin_constant),
        "enumMember": _style(p.constant),

        "property": _style(p.property),
        "property.readonly": _style(p.property),
        "property.defaultLibrary": _style(p.property),

        # Parameters & self/cls: upright in expressions, italic ONLY on declarations in Italic variant
        "parameter": _style(p.parameter, italic=False),
        "parameter.declaration": _style(p.parameter, italic=italic),
        "selfParameter": _style(p.self_param, italic=False),
        "selfParameter.declaration": _style(p.self_param, italic=italic),
        "clsParameter": _style(p.self_param, italic=False),
        "clsParameter.declaration": _style(p.self_param, italic=italic),

        # Modules & Namespaces
        "module": _style(p.namespace),
        "namespace": _style(p.namespace),

        # Operators & Deprecated symbols
        "operator": _style(p.operator),
        "*.deprecated": {"strikethrough": True},
    }
