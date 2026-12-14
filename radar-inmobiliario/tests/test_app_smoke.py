import pytest

streamlit = pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest


def test_streamlit_app_renders_without_exceptions():
    app = AppTest.from_file("app.py", default_timeout=120).run()
    assert not app.exception
