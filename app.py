from flask import Flask, render_template, request, send_file
import qrcode
import io
import base64
from qrcode.image.styles.moduledrawers import (
    RoundedModuleDrawer,
    CircleModuleDrawer,
    SquareModuleDrawer,
    GappedSquareModuleDrawer
)

from qrcode.image.styledpil import StyledPilImage

from qrcode.image.svg import SvgPathImage
from qrcode.image.styles.moduledrawers.svg import (
    SvgPathSquareDrawer,
    SvgPathCircleDrawer
)

QR_STYLES = {
    "rounded": RoundedModuleDrawer(),
    "dots": CircleModuleDrawer(),
    "square": SquareModuleDrawer(),
    "classy": GappedSquareModuleDrawer()
}

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    content = ""
    fill_color = "#000000"
    back_color = "#FFFFFF"
    qr_base64 = None
    selected_fill_color = "#000000"
    selected_style = "square"

    if request.method == "POST":
        content = request.form.get("content")
        selected_fill_color = request.form.get("fill_color", "#000000")
        selected_style = request.form.get("style", "square")
        if selected_fill_color == "custom":
            fill_color = request.form.get("custom_fill_color", "#000000")

        else:
            fill_color = selected_fill_color

        back_color = request.form.get("back_color", "#FFFFFF")
        qr_image = generate_qr(content, fill_color, back_color, selected_style)
        buffer = io.BytesIO()
        qr_image.save(buffer, format="PNG")
        buffer.seek(0)
        qr_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return render_template("index.html",
                           qr_code=qr_base64,
                           back_color=back_color,
                           fill_color=fill_color ,
                           selected_fill_color=selected_fill_color,
                           content=content,
                           selected_style=selected_style   )


@app.route("/download/<file_format>", methods=["POST"])
def download_qr(file_format):
    content = request.form.get("content", "").strip()
    selected_fill_color = request.form.get("fill_color", "#000000")
    selected_style = request.form.get("style") or "square"
    back_color = request.form.get("back_color", "#FFFFFF")

    if not content:
        return "Please enter content before downloading.", 400

    if file_format not in ("png", "svg", "webp"):
        return "Unsupported file format", 400

    if selected_style not in QR_STYLES:
        return "Invalid QR style", 400

    if selected_fill_color == "custom":
        fill_color = request.form.get("custom_fill_color", "#000000")
    else:
        fill_color = selected_fill_color

    buffer = io.BytesIO()

    if file_format == "svg":
        from qrcode.image.svg import SvgPathImage
        from qrcode.image.styles.moduledrawers.svg import (
            SvgPathSquareDrawer,
            SvgPathCircleDrawer
        )

        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=4
        )

        qr.add_data(content)
        qr.make(fit=True)

        svg_drawers = {
            "rounded": SvgPathCircleDrawer(),
            "dots": SvgPathCircleDrawer(),
            "square": SvgPathSquareDrawer(),
            "classy": SvgPathSquareDrawer(size_ratio=0.8)
        }

        svg_image = qr.make_image(
            image_factory=SvgPathImage,
            module_drawer=svg_drawers[selected_style],
            fill_color=fill_color,
            back_color=back_color
        )

        svg_image.save(buffer)
        mimetype = "image/svg+xml"

    else:
        qr_image = generate_qr(
            content,
            fill_color,
            back_color,
            selected_style
        )

        if file_format == "png":
            qr_image.save(buffer, format="PNG")
        else:
            qr_image.save(buffer, format="WEBP")

        mimetype = f"image/{file_format}"

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype=mimetype,
        as_attachment=True,
        download_name=f"qrkit.{file_format}"
    )


def generate_qr(content, fill_color, back_color, selected_style):
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(content)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=QR_STYLES[selected_style],
        fill_color=fill_color,
        back_color=back_color
    )
    return img
if __name__ == "__main__":
    app.run(debug=True)