import pytest

from app import create_app
from config import CSV_PATH


@pytest.fixture(scope="module")
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_dashboard(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    for value in ["169 rezultate", "E66_Barbieru", "Team Lead", "23, 89", "18, 28, 92, 119, 142"]:
        assert value in html


def test_search(client):
    html = client.get("/?q=409.1").get_data(as_text=True)
    assert "1 rezultat<" in html and "<td>409.1</td>" in html
    assert "<td>479.0</td>" not in html
    assert "Nicio înregistrare" in client.get("/?q=absent").get_data(as_text=True)


@pytest.mark.parametrize("key", ["toate", "primele", "ultimele"])
def test_png(client, key):
    route = f"/grafice/{key}.png"
    image = client.get(route)
    assert image.mimetype == "image/png" and image.data.startswith(b"\x89PNG\r\n\x1a\n")
    download = client.get(route + "?download=1")
    assert download.headers["Content-Disposition"] == f"attachment; filename={key}.png"
    assert image.data == download.data


def test_csv_and_unknown_plot(client):
    response = client.get("/data.csv")
    assert response.data == CSV_PATH.read_bytes()
    assert "attachment" in response.headers["Content-Disposition"]
    assert client.get("/grafice/inexistent.png").status_code == 404
