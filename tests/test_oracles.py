"""Class 1, Part C (option 3): how strict is the fallback oracle?

is_fallback() accepts any answer that *contains* the fallback sentence, so an
answer that hedges first and then invents a fact still counts as a fallback.
"""
import pytest

from tests.test_generation_eval import is_fallback

# Starts with the fallback sentence, then states a fact the documents never mention.
HEDGE_THEN_INVENT = (
    "I do not have enough information in the provided documents, "
    "but the clinic offers a free shuttle from the train station."
)


@pytest.mark.xfail(
    strict=True,
    reason="Known oracle weakness: is_fallback() uses a substring match, so it "
    "accepts an answer that hedges and then invents a fact.",
)
def test_fallback_oracle_rejects_hedge_then_invent():
    assert not is_fallback(HEDGE_THEN_INVENT)
