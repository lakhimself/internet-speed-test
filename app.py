from flask import Flask, request, send_file
import os, io, time

app = Flask(__name__)

# Serve test file for download (10 MB)
@app.route("/download")
def download():
    data = os.urandom(10 * 1024 * 1024)  # 10MB random bytes
    return send_file(
        io.BytesIO(data),
        mimetype="application/octet-stream",
        as_attachment=False,
        download_name="test.bin"
    )

# Endpoint to test upload
@app.route("/upload", methods=["POST"])
def upload():
    start = time.time()
    _ = request.data  # Read all data (discard)
    duration = time.time() - start
    return {"time": duration}

# Serve frontend
@app.route("/")
def index():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
