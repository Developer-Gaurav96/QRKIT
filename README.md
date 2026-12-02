# QRKIT

This app creates and customises text and URL QR codes.

Users can select the type of QR code to create, as well as change the colours of the foreground and background. The personalised QR code can then be viewed and downloaded in multiple file formats.

My main objective was to design an easy to use and functional app. Throughout my project I explored how Python can, along with Flask, be used to both create and modify images on a web page.

## Application preview

![QRKIT Preview](assets/qrkit_preview.png)

## How I created my application

As outlined earlier, my application was created using Python. As well as this, HTML, CSS and JavaScript were also used.

- [Flask](https://github.com/pallets/flask): Used for directing and gathering data.

- HTML: To form the web based application.

- CSS: For designing and making the application responsive.

- JavaScript: For colour display and for use with forms.

- [qrcode](https://github.com/lincolnloop/python-qrcode): For creation and customisation of QR codes.

- [Pillow](https://github.com/python-pillow/Pillow): For colour and file format modification.

## Application features

- Create text and/or URL QR codes.
- Select between 4 QR types - ‘Rounded’, ‘Dots’, ‘Square’ and ‘Classy’.
- Choose from standard colours for the foreground.
- Change colours of both the foreground and background.
- Display the created QR code.
- Download the QR code in PNG, SVG and/or WEBP format.
- Validate that appropriate data has been entered and a suitable QR type has been selected.
- Ensure that the colours of the background and foreground are different.
- Display colours if these are typed in by the user.

## Want to test it?

Access the application at: https://qrkit-o54q.onrender.com

To do this you must first install Python 3 and pip on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/Developer-Gaurav96/QRKIT.git
cd QRKIT
```

**2. Generate a virtual environment**

```bash
python -m venv .venv
```

**3. And then activate it.**

On Linux and macOS:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

**4. Install necessary libraries**

```bash
pip install Flask "qrcode[pil]"
```

**5. Launch QRKIT**

```bash
python app.py
```

Finally, type the following URL into your preferred web browser:

```text
http://127.0.0.1:5000
```

## What I learnt

Creating the QRKIT application allowed me to explore how Flask collects form data and also how Python libraries can be employed to create and modify images.

I learnt how to use differing QR types and to type in colours (using Pillow). Moreover, I explored how to save images in diverse file types such as SVG.

I further enhanced my knowledge of HTML forms, CSS design, JavaScript event functions, validation and handling different file types.

Ensuring that colours that had been typed in by a user, as well as selected QR types, were correctly implemented in PNG, SVG and WEBP files proved to be particularly challenging. By researching and then resolving these issues I deepened my understanding of the image creation methods adopted in the QR code library.

## AI Information

Whilst developing my application I consulted ChatGPT. Firstly this aided my understanding of issues that I was experiencing. Following this, I used it to research and assess potential solutions. In addition, I used this AI to clarify and analyse code. Any suggested changes were analysed, amended and then tested.

---

Learning... and creating! :D
