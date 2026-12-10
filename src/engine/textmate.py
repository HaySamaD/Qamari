"""Build clean, multi-language TextMate tokenColors with Smart Italic support."""

from __future__ import annotations

from src.palettes.schema import ThemePalette


def _font_style(italic: bool, extra: str = "") -> str:
    parts: list[str] = []
    if italic:
        parts.append("italic")
    if extra:
        parts.append(extra)
    return " ".join(parts)


def _rule(name: str, scopes: list[str], color: str, italic: bool = False, extra_style: str = "") -> dict[str, object]:
    return {
        "name": name,
        "scope": scopes,
        "settings": {
            "foreground": color,
            "fontStyle": _font_style(italic, extra_style),
        },
    }


def build_token_colors(p: ThemePalette, italic: bool) -> list[dict[str, object]]:
    return [
        # 1. Base Variables, Identifiers & Interpolated Expressions
        _rule(
            "Variables & Source Baseline",
            [
                "source",
                "meta.embedded",
                "meta.interpolation",
                "meta.template.expression",
                "variable",
                "variable.other",
                "variable.other.readwrite",
                "variable.other.local",
                "support.variable",
            ],
            p.fg,
        ),

        # 2. Punctuation, Delimiters & Template Braces
        _rule(
            "Punctuation & Braces",
            [
                "punctuation",
                "meta.brace",
                "meta.delimiter",
                "punctuation.separator",
                "punctuation.separator.key-value",
                "punctuation.terminator",
                "punctuation.accessor",
                "punctuation.section.brackets",
                "punctuation.section.parens",
                "punctuation.section.braces",
                "punctuation.definition.template-expression",
                "punctuation.section.interpolation",
                "punctuation.section.embedded",
            ],
            p.punctuation,
        ),

        # 3. Comments (Explicit scopes keep Regular strictly upright)
        _rule(
            "Comments",
            [
                "comment",
                "comment.line",
                "comment.block",
                "comment.block.documentation",
                "punctuation.definition.comment",
            ],
            p.comment,
            italic=italic,
        ),

        # 4. Keywords & Storage Modifiers (Explicit lambda scopes keep Regular upright)
        _rule(
            "Keywords & Storage",
            [
                "keyword",
                "keyword.control",
                "keyword.other",
                "keyword.operator.logical",
                "keyword.operator.wordlike",
                "keyword.operator.new",
                "keyword.operator.expression",
                "keyword.operator.sizeof",
                "keyword.operator.typeof",
                "storage.type",
                "storage.type.function",
                "storage.type.function.lambda",
                "storage.type.function.lambda.python",
                "storage.modifier",
            ],
            p.keyword,
            italic=italic,
        ),

        # 5. Operators
        _rule(
            "Operators",
            [
                "keyword.operator",
                "keyword.operator.assignment",
                "keyword.operator.comparison",
                "keyword.operator.arithmetic",
                "keyword.operator.bitwise",
                "keyword.operator.relational",
                "keyword.operator.increment-decrement",
                "keyword.operator.arrow",
                "keyword.operator.ternary",
                "keyword.operator.spread",
                "keyword.operator.rest",
                "keyword.operator.range",
                "keyword.operator.channel",
            ],
            p.operator,
        ),

        # 6. Runtime Strings
        _rule(
            "Strings",
            [
                "string",
                "string.quoted",
                "string.template",
                "punctuation.definition.string",
            ],
            p.string,
        ),

        # 6b. Docstrings & API Documentation Blocks (Calmer sage tone; italic in Italic mode)
        _rule(
            "Docstrings & Documentation Blocks",
            [
                "string.quoted.docstring",
                "string.quoted.docstring.multi",
                "string.quoted.docstring.single",
                "string.quoted.docstring punctuation.definition.string",
                "comment.block.documentation",
            ],
            p.docstring,
            italic=italic,
        ),

        # 7. Python String Prefixes (f"", r"", b"", u"") — distinct cyan, upright
        _rule(
            "String Prefixes",
            [
                "storage.type.string.python",
            ],
            p.builtin_type,
            italic=False,
        ),

        # 8. String Escapes & Format Placeholders
        _rule(
            "String Escapes & Placeholders",
            [
                "constant.character.escape",
                "constant.other.placeholder",
                "constant.character.format.placeholder",
            ],
            p.escape,
        ),

        # 9. Numbers
        _rule(
            "Numbers",
            [
                "constant.numeric",
                "storage.type.number",
                "storage.type.number.python",
                "storage.type.imaginary.number.python",
                "keyword.other.unit",
            ],
            p.number,
        ),

        # 10. Built-in Language Constants & HTML/XML/JSX Tags
        _rule(
            "Language Constants & Markup Tags",
            [
                "constant.language",
                "entity.name.tag",
            ],
            p.builtin_constant,
        ),

        # 11. Properties, Attributes & Config Keys (HTML, JSON, YAML, TOML, CSS properties)
        _rule(
            "Properties, Attributes & Config Keys",
            [
                "variable.other.property",
                "variable.other.object.property",
                "variable.other.member",
                "variable.other.attribute",
                "meta.attribute.python",
                "meta.object-literal.key",
                "support.type.property-name",
                "support.type.property-name.json",
                "support.type.property-name.css",
                "meta.property-name.css",
                "entity.name.tag.yaml",
                "keyword.key.toml",
                "entity.other.attribute-name",
            ],
            p.property,
        ),

        # 12. User Constants, Enum Members & Magic Builtin Variables (Beats meta.attribute.python for Mode.ITALIC)
        _rule(
            "User Constants, Enums & Magic Variables",
            [
                "constant.other",
                "constant.other.caps",
                "variable.other.constant",
                "variable.other.enummember",
                "entity.name.constant",
                "support.constant",
                "support.variable.magic",
            ],
            p.constant,
        ),

        # 13. Regular Expressions (Unified green body + pink escapes only — zero confetti)
        _rule(
            "Regex Unified Body",
            [
                "string.regexp",
                "string.regexp punctuation.definition.string",
                "string.regexp keyword",
                "string.regexp keyword.other",
                "string.regexp keyword.operator",
                "string.regexp punctuation",
                "string.regexp constant",
                "string.regexp support",
                "string.regexp meta",
                "keyword.control.anchor.regexp",
                "keyword.operator.quantifier.regexp",
                "keyword.operator.or.regexp",
                "keyword.operator.negation.regexp",
                "support.other.match.begin.regexp",
                "support.other.match.end.regexp",
                "support.other.parenthesis.regexp",
                "punctuation.character.set.begin.regexp",
                "punctuation.character.set.end.regexp",
                "punctuation.definition.character-class.regexp",
                "punctuation.definition.group.regexp",
                "punctuation.parenthesis.begin.regexp",
                "punctuation.parenthesis.end.regexp",
                "constant.other.character-class.regexp",
                "constant.other.character-class.set.regexp",
                "constant.other.character-class.range.regexp",
                "constant.character.numeric.regexp",
                "constant.character.control.regexp",
                "meta.group.regexp",
            ],
            p.string,
            italic=False,
        ),
        _rule(
            "Regex Escapes",
            [
                "string.regexp constant.character.escape",
                "constant.character.escape.regexp",
                "constant.character.escape.backslash.regexp",
            ],
            p.escape,
            italic=False,
        ),

        # 14. Parameters (Italic only on declarations in Italic mode; call-site kwargs stay upright)
        _rule(
            "Parameters",
            [
                "variable.parameter",
                "meta.function.parameters variable",
            ],
            p.parameter,
            italic=italic,
        ),
        _rule(
            "Call-Site Keyword Arguments",
            [
                "variable.parameter.function-call",
                "meta.function-call.arguments variable.parameter",
            ],
            p.parameter,
            italic=False,
        ),

        # 15. Self/This/Super: declaration italic in Italic mode, usages always upright
        _rule(
            "Self & Cls Parameter Declarations",
            [
                "variable.parameter.function.language.special.self",
                "variable.parameter.function.language.special.cls",
            ],
            p.self_param,
            italic=italic,
        ),
        _rule(
            "Self, This & Super Usages",
            [
                "variable.language.this",
                "variable.language.self",
                "variable.language.super",
                "variable.language.special.self",
                "variable.language.special.cls",
            ],
            p.self_param,
            italic=False,
        ),

        # 16. Built-in / Primitive Types
        _rule(
            "Built-in & Primitive Types",
            [
                "support.type",
                "support.type.primitive",
                "support.type.builtin",
                "support.type.python",
                "support.type.exception.python",
                "storage.type.primitive",
                "storage.type.built-in",
                "entity.name.type.primitive",
                "entity.name.type.numeric",
            ],
            p.builtin_type,
        ),

        # 17. Classes, Structs, Interfaces & Custom Types
        _rule(
            "Classes, Interfaces & Custom Types",
            [
                "entity.name.type",
                "entity.name.type.class",
                "entity.name.type.struct",
                "entity.name.type.interface",
                "entity.name.type.enum",
                "entity.name.class",
                "entity.other.inherited-class",
                "support.class",
            ],
            p.class_type,
        ),

        # 18. CSS / SCSS Selectors & Property Values (After Properties so selectors never collide)
        _rule(
            "CSS Tag Selectors",
            [
                "entity.name.tag.css",
                "entity.name.tag.scss",
            ],
            p.builtin_constant,
        ),
        _rule(
            "CSS Class Selectors",
            [
                "entity.other.attribute-name.class.css",
                "entity.other.attribute-name.class.scss",
            ],
            p.class_type,
        ),
        _rule(
            "CSS ID Selectors",
            [
                "entity.other.attribute-name.id.css",
                "entity.other.attribute-name.id.scss",
            ],
            p.function,
        ),
        _rule(
            "CSS Pseudo-Classes & Pseudo-Elements",
            [
                "entity.other.attribute-name.pseudo-class.css",
                "entity.other.attribute-name.pseudo-element.css",
                "entity.other.attribute-name.pseudo-class.scss",
                "entity.other.attribute-name.pseudo-element.scss",
            ],
            p.decorator,
        ),
        _rule(
            "CSS Property Keyword Values",
            [
                "support.constant.property-value.css",
                "meta.property-value.css support.constant",
            ],
            p.builtin_type,
        ),

        # 19. Namespaces, Modules & Packages
        _rule(
            "Namespaces & Modules",
            [
                "entity.name.namespace",
                "entity.name.module",
                "entity.name.package",
                "entity.name.scope-resolution",
                "support.module",
            ],
            p.namespace,
        ),

        # 20. Functions & Methods (After properties so obj.method() stays blue without Pylance)
        _rule(
            "Functions & Methods",
            [
                "entity.name.function",
                "support.function",
                "support.function.builtin",
                "support.function.magic",
                "meta.function-call.generic",
                "meta.member.access.python meta.function-call.generic.python",
                "meta.attribute.python meta.function-call.generic.python",
            ],
            p.function,
        ),

        # 21. Decorators, Macros & Preprocessor (After types & functions so @property stays solid)
        _rule(
            "Decorators, Macros & Preprocessor",
            [
                "meta.function.decorator",
                "meta.function.decorator.python support.type.python",
                "meta.function.decorator.python entity.name.function.decorator.python",
                "punctuation.definition.decorator",
                "entity.name.function.decorator",
                "entity.name.function.macro",
                "meta.attribute.rust",
                "meta.preprocessor",
                "keyword.control.directive",
                "punctuation.definition.directive",
                "entity.name.other.preprocessor.macro",
            ],
            p.decorator,
            italic=italic,
        ),

        # 22. Markdown & Documentation
        _rule(
            "Markdown Headings",
            [
                "markup.heading",
                "entity.name.section.markdown",
            ],
            p.function,
            extra_style="bold",
        ),
        _rule(
            "Markdown Bold",
            ["markup.bold"],
            p.class_type,
            extra_style="bold",
        ),
        {
            "name": "Markdown Italic",
            "scope": ["markup.italic"],
            "settings": {
                "foreground": p.decorator,
                "fontStyle": "italic",
            },
        },
        _rule(
            "Markdown Inline Code & Fenced Blocks",
            [
                "markup.inline.raw",
                "markup.fenced_code.block",
            ],
            p.string,
        ),
        _rule(
            "Markdown Links",
            [
                "markup.underline.link",
                "string.other.link.title",
            ],
            p.property,
        ),
        _rule(
            "Markdown Quotes",
            ["markup.quote"],
            p.comment,
            italic=italic,
        ),
        _rule(
            "Markdown List Punctuation",
            ["punctuation.definition.list.begin.markdown"],
            p.keyword,
        ),
        {
            "name": "Strikethrough",
            "scope": ["markup.deleted", "markup.strikethrough"],
            "settings": {
                "foreground": p.error,
                "fontStyle": "strikethrough",
            },
        },
    ]
