from zerotrustmetrics.core import analyze

def test_empty_input_is_safe():
    assert analyze({})["count"] == 0

def test_detects_shape_and_mean():
    result = analyze({"values": [1, 2, 3]})
    assert result["count"] == 3
    assert result["mean"] == 2.0
