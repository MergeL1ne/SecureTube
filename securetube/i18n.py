from __future__ import annotations

from .i18n_en import EN as _EN

LANGUAGES = ("ru", "en")
LANGUAGE_NAMES = {"ru": "Русский", "en": "English"}
DEFAULT_LANGUAGE = "en"

_current = DEFAULT_LANGUAGE


def get_language() -> str:
    return _current


def set_language(code: str) -> str:
    global _current
    _current = code if code in LANGUAGES else DEFAULT_LANGUAGE
    return _current


def is_english() -> bool:
    return _current == "en"


def tr(message: str, /, **kwargs) -> str:
    out = _EN.get(message, message) if _current == "en" else message
    if kwargs:
        try:
            out = out.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            pass
    return out
