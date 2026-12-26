"""Run with `python -m pytest tests`. Needs a display (on headless Linux, use `xvfb-run`)."""
import json
import tkinter as tk
from pathlib import Path

import numpy as np
import pytest

NOTEBOOK = Path(__file__).resolve().parent.parent / "SNRatio_MassSpec.ipynb"
MZ = np.round(np.arange(500, 510, 0.01), 2)
NOISE = np.where(np.arange(MZ.size) % 2, 110.0, 90.0)  # standard deviation 10
PEAK = 5000 * np.exp(-((MZ - 505) / 0.05) ** 2 / 2)


@pytest.fixture
def app(monkeypatch):
    source = "".join(json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"][0]["source"])
    module = {"__name__": "snr"}
    exec(compile(source, str(NOTEBOOK), "exec"), module)
    errors = []
    monkeypatch.setattr(module["messagebox"], "showerror", lambda *args: errors.append(args))
    monkeypatch.setattr(module["messagebox"], "showinfo", lambda *args: None)
    try:
        root = tk.Tk()
    except tk.TclError as error:
        pytest.skip(f"no display: {error}")
    window = module["MassSpectrumAnalyzer"](root)
    window.dialog = module["filedialog"]
    yield window
    module["plt"].close("all")
    root.destroy()
    assert not errors


def load(app, monkeypatch, path, header):
    rows = [f"{mz},{intensity}" for mz, intensity in zip(MZ, NOISE + PEAK)]
    path.write_text("\n".join(([header] if header else []) + rows))
    monkeypatch.setattr(app.dialog, "askopenfilename", lambda **kwargs: str(path))
    app.load_csv_file()


@pytest.mark.parametrize("header", ["", "m/z,intensity"])
def test_window_is_in_da(app, monkeypatch, tmp_path, header):
    load(app, monkeypatch, tmp_path / "spectrum.csv", header)
    assert app.mz_values.size == MZ.size
    app.mz_entry.insert(0, "505")
    app.window_size.delete(0, tk.END)
    app.window_size.insert(0, "0.5")
    app.calculate_snr()
    snr = float(app.ax.get_title().split("=")[1])
    assert snr == pytest.approx((NOISE + PEAK)[MZ == 505][0] / 10, rel=0.01)
