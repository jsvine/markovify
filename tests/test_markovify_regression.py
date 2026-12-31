from markovify import Text


def test_retaining_one_shot_sentences_also_populates_chain():
    rows = [["one", "two", "three"], ["four", "five", "six"]]
    model = Text(None, parsed_sentences=iter(rows))
    assert model.parsed_sentences == rows
    assert model.chain.model == Text(None, parsed_sentences=rows).chain.model
