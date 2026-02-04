import pytest
from madlibs import (
    extract_placeholders,
    generate_madlib,
    generate_madlib_randomized,
    WordPool,
    RandomWordEngine,
    MadLibInputError,
    MadLibTemplateError,
    WordPoolError,
)


def test_strict_generation():
    result = generate_madlib(
        "Hello {name}",
        {"name": "Alice"},
    )
    assert result == "Hello Alice"


def test_missing_input_strict():
    with pytest.raises(MadLibInputError):
        generate_madlib("Hello {name}", {})


def test_randomized_generation_deterministic():
    pool = WordPool({
        "noun": ["cat"],
        "verb": ["sleeps"],
    })
    engine = RandomWordEngine(pool, seed=1)

    result = generate_madlib_randomized(
        "The {noun} {verb}.",
        {},
        engine,
    )

    assert result == "The cat sleeps."


def test_partial_input_preserved():
    pool = WordPool({
        "adjective": ["big"],
        "noun": ["dog"],
    })
    engine = RandomWordEngine(pool, seed=1)

    result = generate_madlib_randomized(
        "The {adjective} {noun}.",
        {"adjective": "small"},
        engine,
    )

    assert result == "The small dog."


def test_missing_word_pool_fails():
    pool = WordPool({"adjective": ["red"]})
    engine = RandomWordEngine(pool)

    with pytest.raises(WordPoolError):
        generate_madlib_randomized(
            "The {noun}.",
            {},
            engine,
        )


def test_unmatched_braces():
    with pytest.raises(MadLibTemplateError):
        generate_madlib("Hello {name", {"name": "Alice"})
