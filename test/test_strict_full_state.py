import pytest

import markovify
from markovify.text import ParamError


CORPUS = "\n".join(
    [
        "Amber birds carry silver ribbons.",
        "Bronze birds carry velvet ribbons.",
        "Quiet foxes carry amber stones.",
        "Quiet foxes follow Amber stones.",
        "Silver owls follow Amber birds drift.",
    ]
)
MIDDLE_PREFIXES = [
    (1, "birds"),
    (2, "birds carry"),
    (2, "Amber stones."),
    (3, "birds carry silver"),
    (3, "Amber birds drift."),
]


def make_model(state_size, compiled):
    model = markovify.NewlineText(CORPUS, state_size=state_size, retain_original=False)
    if compiled:
        model.chain.compile(inplace=True)
    return model


@pytest.mark.parametrize("compiled", [False, True])
@pytest.mark.parametrize("state_size,prefix", MIDDLE_PREFIXES)
def test_strict_full_state_requires_a_sentence_start(state_size, prefix, compiled):
    model = make_model(state_size, compiled)
    assert tuple(prefix.split()) in model.chain.model
    assert not any(line.startswith(prefix) for line in CORPUS.splitlines())
    with pytest.raises(ParamError):
        model.make_sentence_with_start(prefix, strict=True, test_output=False)


@pytest.mark.parametrize("compiled", [False, True])
@pytest.mark.parametrize("state_size", [1, 2, 3])
def test_strict_full_state_accepts_an_actual_start(state_size, compiled):
    model = make_model(state_size, compiled)
    prefix = " ".join(["Amber", "birds", "carry"][:state_size])
    result = model.make_sentence_with_start(prefix, strict=True, test_output=False)
    assert result.startswith(prefix)


@pytest.mark.parametrize("compiled", [False, True])
@pytest.mark.parametrize("state_size,prefix", MIDDLE_PREFIXES)
def test_non_strict_full_state_still_accepts_middle_prefix(
    state_size, prefix, compiled
):
    model = make_model(state_size, compiled)
    result = model.make_sentence_with_start(prefix, strict=False, test_output=False)
    assert result.startswith(prefix)


@pytest.mark.parametrize("compiled", [False, True])
@pytest.mark.parametrize("state_size", [1, 2, 3])
def test_unknown_full_state_keeps_existing_key_error(state_size, compiled):
    model = make_model(state_size, compiled)
    prefix = " ".join(["unseen"] * state_size)
    with pytest.raises(KeyError):
        model.make_sentence_with_start(prefix, strict=True, test_output=False)
