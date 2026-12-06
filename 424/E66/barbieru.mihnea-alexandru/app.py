from importlib import import_module
from io import BytesIO

from flask import Flask, abort, render_template, request, send_file

from config import CSV_PATH

# Numele directoarelor sunt impuse de enunț și încep cu o cifră.
analysis = import_module("2.analysis")
team = import_module("1.team")


def create_app(csv_path=CSV_PATH):
    app = Flask(__name__)
    frame = analysis.load_data(csv_path)
    missing, inverted = analysis.quality(frame)
    employees, managers = team.create_team()
    rows = frame.astype(object).where(frame.notna(), "—")
    images = {}
    for key in analysis.TITLES:
        buffer = BytesIO()
        analysis.make_figure(frame, key).savefig(buffer, format="png", dpi=135)
        images[key] = buffer.getvalue()

    @app.get("/")
    def dashboard():
        query = request.args.get("q", "").strip()
        records = [(index, list(values)) for index, values in
                   zip(rows.index, rows.itertuples(index=False, name=None))]
        if query:
            records = [(i, values) for i, values in records
                       if any(query in str(value) for value in [i, *values])]
        return render_template("dashboard.html", frame=frame, records=records, query=query,
                               missing=missing, inverted=inverted, employees=employees,
                               managers=managers, titles=analysis.TITLES)

    @app.get("/grafice/<key>.png")
    def chart(key):
        if key not in images:
            abort(404)
        return send_file(BytesIO(images[key]), mimetype="image/png",
                         as_attachment=request.args.get("download") == "1",
                         download_name=f"{key}.png")

    @app.get("/data.csv")
    def download_csv():
        return send_file(csv_path, as_attachment=True, download_name="data.csv")

    return app


if __name__ == "__main__":
    try:
        create_app().run(host="127.0.0.1", port=5000)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Pornire eșuată: {error}") from error
