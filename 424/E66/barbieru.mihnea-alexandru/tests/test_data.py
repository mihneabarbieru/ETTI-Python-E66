from hashlib import sha256
from importlib import import_module

import numpy as np
import pytest

from config import CSV_PATH, X, Y

analysis = import_module("2.analysis")


def test_csv_matches_verified_transcription():
    # Normalizarea sfârșiturilor de linie permite și checkout cu CRLF pe Windows.
    content = CSV_PATH.read_text(encoding="utf-8").encode()
    assert sha256(content).hexdigest() == "a0dbb3d20a1ac957101b56216854b9286d166cdd7c5ac08bc3e14966a3637cdb"
    frame = analysis.load_data()
    assert frame.shape == (169, 4)
    assert analysis.quality(frame) == ([18, 28, 92, 119, 142], [23, 89])
    assert frame.isna().sum().tolist() == [0, 0, 0, 5]


@pytest.mark.parametrize("key,first,last,columns", [
    ("toate", 1, 169, ["Durata", "Puls", "MaxPuls", "Calorii"]),
    ("primele", 1, 16, ["Durata", "Puls", "Calorii"]),
    ("ultimele", 162, 169, ["Durata", "Puls"]),
])
def test_plot_data(key, first, last, columns):
    frame = analysis.load_data()
    assert (X, Y, X % 6) == (16, 8, 4)
    ax = analysis.make_figure(frame, key).axes[0]
    assert ax.get_title() and ax.get_xlabel() and ax.get_ylabel()
    assert ax.get_legend_handles_labels()[1] == columns
    assert len(ax.lines) == len(columns)
    for line, col in zip(ax.lines, columns):
        assert list(line.get_xdata()) == list(range(first, last + 1))
        np.testing.assert_equal(line.get_ydata(), frame.loc[first:last, col].to_numpy())
    if key == "ultimele":
        assert [line.get_color() for line in ax.lines] == ["orange", "blue"]
        assert [line.get_marker() for line in ax.lines] == [".", "."]


@pytest.mark.parametrize("content", ["A,B\n1,2\n", "Durata,Puls,MaxPuls,Calorii\n",
                                      "Durata,Puls,MaxPuls,Calorii\n60,abc,110,200\n"])
def test_invalid_csv(tmp_path, content):
    path = tmp_path / "invalid.csv"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        analysis.load_data(path)
