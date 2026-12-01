from flask import Flask, render_template, request
import qrcode
import io
import base64


app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    content = ""
    fill_color = "#000000"
    back_color = "#FFFFFF"
    qr_base64 = None
    selected_fill_color = "#000000"

    if request.method == "POST":
        content = request.form.get("content")
        selected_fill_color = request.form.get("fill_color", "#000000")

        if selected_fill_color == "custom":
            fill_color = request.form.get("custom_fill_color", "#000000")

        else:
            fill_color = selected_fill_color
            
        back_color = request.form.get("back_color", "#FFFFFF")
        qr_image = generate_qr(content, fill_color, back_color)
        buffer = io.BytesIO()
        qr_image.save(buffer, format="PNG")
        buffer.seek(0)
        qr_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return render_template("index.html",
                           qr_code=qr_base64,
                           back_color=back_color,
                           fill_color=fill_color ,
                           selected_fill_color=selected_fill_color,
                           content=content   )
    
def generate_qr(content, fill_color, back_color):
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(content)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    return img

if __name__ == "__main__":
    app.run(debug=True)