from wrangler import __version__
from wrangler.cli import main


def test_main(capsys):
    exit_code = main([])

    captured = capsys.readouterr()

    assert exit_code == 0
    assert f"LLM Wrangler v{__version__}" in captured.out
    assert "CLI Foundation" in captured.out