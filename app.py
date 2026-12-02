from flask import Flask, render_template, request, send_file
import qrcode
import io
from PIL import ImageColor
import base64
from decimal import Decimal
from qrcode.compat.etree import ET
from qrcode.image.styles import colormasks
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
    SvgPathCircleDrawer,
    SvgPathQRModuleDrawer
)


# this class is made with the help of ai

class RoundedSvgDrawer(SvgPathQRModuleDrawer):

    def subpath(self, box):
        coords = self.coords(box)

        radius = self.box_size * Decimal("0.3")

        x0 = self.img.units(coords.x0, text=False)
        y0 = self.img.units(coords.y0, text=False)
        x1 = self.img.units(coords.x1, text=False)
        y1 = self.img.units(coords.y1, text=False)

        left = self.img.units(coords.x0 + radius, text=False)
        right = self.img.units(coords.x1 - radius, text=False)
        top = self.img.units(coords.y0 + radius, text=False)
        bottom = self.img.units(coords.y1 - radius, text=False)

        return (
            f"M{left},{y0} "
            f"H{right} Q{x1},{y0} {x1},{top} "
            f"V{bottom} Q{x1},{y1} {right},{y1} "
            f"H{left} Q{x0},{y1} {x0},{bottom} "
            f"V{top} Q{x0},{y0} {left},{y0} Z"
        )


QR_STYLES = {
    "rounded": RoundedModuleDrawer(),
    "dots": CircleModuleDrawer(),
    "square": SquareModuleDrawer(),
    "classy": GappedSquareModuleDrawer()
}

def valid_colors(fill_color, back_color):
    try:
        fill_rgb = ImageColor.getrgb(fill_color)
        back_rgb = ImageColor.getrgb(back_color)

        return fill_rgb != back_rgb

    except ValueError:
        return False

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    content = ""
    fill_color = "#000000"
    back_color = "#FFFFFF"
    qr_base64 = None
    selected_fill_color = "#000000"
    selected_style = "square"
    error = None
    
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        selected_fill_color = request.form.get("fill_color", "#000000")
        selected_style = request.form.get("style", "square")
        back_color = request.form.get("back_color", "#FFFFFF")

        if not content:
            error = "Please enter some text or a URL."

        elif selected_style not in QR_STYLES:
            error = "Invalid QR style selected."

        else:
            if selected_fill_color == "custom":
                fill_color = request.form.get("custom_fill_color", "#000000")
            else:
                fill_color = selected_fill_color

            if not valid_colors(fill_color, back_color):
                error = "Foreground and background colors must be different."

        if not error:
            qr_image = generate_qr(
                content,
                fill_color,
                back_color,
                selected_style
            )

            buffer = io.BytesIO()
            qr_image.save(buffer, format="PNG")
            buffer.seek(0)

            qr_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return render_template(
        "index.html",
        qr_code=qr_base64,
        back_color=back_color,
        fill_color=fill_color,
        selected_fill_color=selected_fill_color,
        content=content,
        selected_style=selected_style,
        error=error
    )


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

    if not valid_colors(fill_color, back_color):
        return "Foreground and background colors must be different.", 400

    buffer = io.BytesIO()

    if file_format == "svg":

        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=4
        )

        qr.add_data(content)
        qr.make(fit=True)

        svg_drawers = {
            "rounded": RoundedSvgDrawer(),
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

        svg_root = ET.fromstring(buffer.getvalue())

        background = ET.Element(
            "{http://www.w3.org/2000/svg}rect",
            {
                "width": "100%",
                "height": "100%",
                "fill": back_color
            }
        )

        svg_root.insert(0, background)

        buffer = io.BytesIO()

        ET.ElementTree(svg_root).write(
            buffer,
            encoding="utf-8",
            xml_declaration=True
        )

        buffer.seek(0)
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
        color_mask=colormasks.SolidFillColorMask(
            front_color=ImageColor.getrgb(fill_color),
            back_color=ImageColor.getrgb(back_color)
        )
    )

    return img

if __name__ == "__main__":
    app.run(debug=True)
