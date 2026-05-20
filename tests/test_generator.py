from unittest.mock import patch, MagicMock
from src.generator import generate_code


@patch("src.generator.httpx.post")
def test_generate_code_returns_content(mock_post):
    mock_resp = MagicMock()
    mock_resp.json.return_value = {
        "choices": [{"message": {"content": "def hello(): pass"}}]
    }
    mock_resp.raise_for_status = MagicMock()
    mock_post.return_value = mock_resp

    result = generate_code("create hello function", "python")
    assert "def hello" in result
    mock_post.assert_called_once()
