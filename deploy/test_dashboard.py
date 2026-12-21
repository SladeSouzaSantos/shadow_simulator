"""Exercise the actual bundled dashboard and geographic dataset."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "shadow_app.py"))
app.run(timeout=60)
assert not app.exception, "Dashboard initialization failed"
assert not app.error, "Dashboard reported an error"
assert any(widget.label == "Cidade" for widget in app.selectbox), "City data not loaded"
assert any(metric.label == "Comprimento da Sombra" for metric in app.metric), "Missing shadow metric"
app.sidebar.number_input[0].set_value(60.0).run(timeout=60)
assert not app.exception, "Dashboard interaction failed"
assert not app.error, "Dashboard interaction reported an error"
assert any(metric.label == "Comprimento da Sombra" for metric in app.metric), "Missing shadow metric after interaction"
print("Shadow dashboard functional smoke passed")
