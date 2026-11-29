
import base64
import ipaddress
from io import BytesIO
from urllib.parse import urlparse

import qrcode
from flask import Flask, render_template, request, send_file


app = Flask(__name__)

# Maximum URL length accepted by itsA2QR
MAX_URL_LENGTH = 2048


def is_valid_url(url):
    """Validate an external HTTP/HTTPS website URL."""

    if not url or len(url) > MAX_URL_LENGTH:
        return False

    # Reject whitespace and control characters
    if any(char.isspace() or ord(char) < 32 for char in url):
        return False

    try:
        parsed_url = urlparse(url)

        if parsed_url.scheme.lower() not in ("http", "https"):
            return False

        # Reject embedded credentials
        if parsed_url.username is not None or parsed_url.password is not None:
            return False

        hostname = parsed_url.hostname

        if not hostname:
            return False

        # Validate port if provided
        port = parsed_url.port

        if port is not None and not (1 <= port <= 65535):
            return False

        # Validate IP addresses or domain names
        try:
            ipaddress.ip_address(hostname)

        except ValueError:
            domain = hostname.encode("idna").decode("ascii")

            if len(domain) > 253:
                return False

            labels = domain.rstrip(".").split(".")

            if len(labels) < 2:
                return False

            for label in labels:
                if (
                    not label
                    or len(label) > 63
                    or label.startswith("-")
                    or label.endswith("-")
                    or not all(c.isalnum() or c == "-" for c in label)
                ):
                    return False

        return True

    except (ValueError, UnicodeError):
        return False


def generate_qr(url):
    """Generate a static QR code containing the original URL."""

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    return qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")


def create_qr_buffer(url):
    """Generate QR image and store it temporarily in memory."""

    image = generate_qr(url)

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    return buffer


@app.route("/", methods=["GET", "POST"])
def home():

    qr_image = None
    error = None
    submitted_url = ""

    if request.method == "POST":

        submitted_url = request.form.get("url", "").strip()

        if not submitted_url:
            error = "Please enter a website URL."

        elif len(submitted_url) > MAX_URL_LENGTH:
            error = "URL is too long. Please enter a shorter URL."

        elif not is_valid_url(submitted_url):
            error = "Please enter a valid external HTTP/HTTPS website URL."

        else:
            try:
                buffer = create_qr_buffer(submitted_url)

                qr_image = base64.b64encode(
                    buffer.getvalue()
                ).decode("utf-8")

            except Exception:
                app.logger.exception("QR generation failed")
                error = "Unable to generate QR code. Please try again."

    return render_template(
        "index.html",
        qr_image=qr_image,
        error=error,
        submitted_url=submitted_url
    )


@app.route("/download", methods=["POST"])
def download():

    url = request.form.get("url", "").strip()

    if not is_valid_url(url):
        return "Invalid URL.", 400

    try:
        buffer = create_qr_buffer(url)

        return send_file(
            buffer,
            mimetype="image/png",
            as_attachment=True,
            download_name="itsA2QR.png"
        )

    except Exception:
        app.logger.exception("QR download failed")
        return "Unable to download QR code. Please try again.", 500


if __name__ == "__main__":
    app.run(debug=False)
