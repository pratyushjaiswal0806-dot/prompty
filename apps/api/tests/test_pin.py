from app.analysis.pin import is_pinned


def test_pin_detection_from_text():
    assert is_pinned("please @pin this", None) is True
    assert is_pinned("no pin here", None) is False


def test_pin_detection_from_metadata():
    assert is_pinned("no pin", {"pin": True}) is True
    assert is_pinned("no pin", {"pinned": True}) is True
    assert is_pinned("no pin", {"is_pinned": True}) is True
    assert is_pinned("no pin", {"pin": False}) is False
