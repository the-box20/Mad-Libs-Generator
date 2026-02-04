import random
import re
from typing import Dict, Set, Optional, List


# =========================
# Exceptions
# =========================

class MadLibTemplateError(ValueError):
    """Raised when a Mad Lib template is invalid."""


class MadLibInputError(ValueError):
    """Raised when inputs do not match template requirements."""


class WordPoolError(ValueError):
    """Raised when a word pool is invalid or missing."""


# =========================
# Core Template Logic
# =========================

PLACEHOLDER_PATTERN = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


def extract_placeholders(template: str) -> Set[str]:
    return set(PLACEHOLDER_PATTERN.findall(template))


def validate_template(template: str) -> None:
    if not template or not template.strip():
        raise MadLibTemplateError("Template cannot be empty")

    if template.count("{") != template.count("}"):
        raise MadLibTemplateError("Unmatched braces in template")


def generate_madlib(template: str, inputs: Dict[str, str]) -> str:
    """
    Strict Mad Lib generation.
    All placeholders must be provided explicitly.
    """
    validate_template(template)

    required = extract_placeholders(template)
    provided = set(inputs.keys())

    missing = required - provided
    if missing:
        raise MadLibInputError(f"Missing inputs for placeholders: {missing}")

    extra = provided - required
    if extra:
        raise MadLibInputError(f"Extra inputs provided: {extra}")

    return template.format(**inputs)


# =========================
# Random Word Engine
# =========================

class WordPool:
    """
    Holds categorized words for random Mad Lib filling.
    """

    def __init__(self, pools: Dict[str, List[str]]):
        if not pools:
            raise WordPoolError("Word pools cannot be empty")

        self._pools: Dict[str, List[str]] = {}

        for category, words in pools.items():
            if not words:
                raise WordPoolError(f"Word pool '{category}' cannot be empty")
            self._pools[category] = list(words)

    def random_word(self, category: str, rng: random.Random) -> str:
        if category not in self._pools:
            raise WordPoolError(f"No word pool defined for '{category}'")
        return rng.choice(self._pools[category])


class RandomWordEngine:
    """
    Supplies random words for missing placeholders.
    """

    def __init__(self, pool: WordPool, seed: Optional[int] = None):
        self._pool = pool
        self._rng = random.Random(seed)

    def fill_missing(
        self,
        template: str,
        provided_inputs: Dict[str, str],
    ) -> Dict[str, str]:
        placeholders = extract_placeholders(template)
        result = dict(provided_inputs)

        for placeholder in placeholders:
            if placeholder not in result:
                result[placeholder] = self._pool.random_word(
                    placeholder, self._rng
                )

        return result


# =========================
# Unified Public API
# =========================

def generate_madlib_randomized(
    template: str,
    inputs: Dict[str, str],
    engine: RandomWordEngine,
) -> str:
    """
    Generate a Mad Lib using explicit inputs and random filling
    for missing placeholders.
    """
    filled_inputs = engine.fill_missing(template, inputs)
    return generate_madlib(template, filled_inputs)


if __name__ == "__main__":
    template = "The {adjective} {noun} {verb} over the {noun}."

    pool = WordPool({
        "adjective": ["fast", "lazy", "angry"],
        "noun": ["dog", "fox", "cat"],
        "verb": ["jumps", "runs", "sleeps"],
    })

    engine = RandomWordEngine(pool, seed=42)

    result = generate_madlib_randomized(
        template,
        inputs={},
        engine=engine,
    )

    print(result)
