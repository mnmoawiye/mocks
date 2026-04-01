from lab_game import *
from unittest.mock import Mock


def test_get_random_item():
    rng = Mock()
    rng.choice.return_value = "sword"
    result = get_random_item("Aria", rng)
    assert "sword" in result


def test_award_badge():
    logger = Mock()    
    award_badge("Aria", "Champion", logger)
    assert logger.log.called