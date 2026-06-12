import pytest

from score_processor import ScoreProcessor


# Shared fixture
@pytest.fixture
def processor():
    return ScoreProcessor()


# Test successful calculation
def test_valid_score_file(tmp_path, processor):

    # Create temporary file
    test_file = tmp_path / "score.txt"

    # Write valid number
    test_file.write_text("8")

    result = processor.process_score_file(str(test_file))

    assert result == 80


# Test missing file
def test_missing_file(processor):

    with pytest.raises(FileNotFoundError):
        processor.process_score_file("missing_file.txt")


# Test invalid data format
def test_invalid_data(processor, tmp_path):

    test_file = tmp_path / "invalid.txt"

    # Write letters instead of number
    test_file.write_text("abc")

    with pytest.raises(ValueError):
        processor.process_score_file(str(test_file))