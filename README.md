# QRKIT

An application which produces and can further personalise QR codes for both text and URLs.

It enables users to decide which style of QR code they wish to produce, and also allows them to alter the colours of both the foreground and background. Users can view and download their personalised QR code in various file types.

My key aims were to develop an application that is both practical and user-friendly. In doing so I investigated how Python and Flask can be used to produce and manipulate images via a web page.

## View of application

![QRKIT](assets/qrkit_preview.png)

## How I made it

As previously mentioned I developed my application using Python, in addition to HTML, CSS and JavaScript.

- [Flask](https://github.com/pallets/flask) – for routing and receiving information

- HTML – to structure the web based application

- CSS – for designing and ensuring that the application is responsive

- JavaScript – to facilitate colour visualisation and manage forms

- [qrcode](https://github.com/lincolnloop/python-qrcode) – to produce and further personalise QR codes

- [Pillow](https://github.com/python-pillow/Pillow) – to manipulate image colours and file types

## Application functionality

- Produce QR codes for text and/or URLs.
- Decide upon a QR code type; the options are: Rounded, Dots, Square and Classy.
- Pick from default foreground colours.
- Alter both the foreground and background colours.
- Visualise the resulting QR code.
- Download the produced QR code in PNG, SVG and/or WEBP format.
- Confirm and check that correct information has been entered and that a valid QR type has been selected.
- Ensure that the foreground and background colours are not the same.
- Visualise colours when manually inputting them.

## Want to try it?

You will need to have Python 3 and pip installed on your computer.

**1. Copy the repo**

```bash
git clone https://github.com/Developer-Gaurav96/QRKIT.git
cd QRKIT
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate it.**

For Linux and macOS:

```bash
source .venv/bin/activate
```

For Windows:

```powershell
.venv\Scripts\activate
```

**4. Install the required libraries**

```bash
pip install Flask "qrcode[pil]"
```

**5. Run QRKIT**

```bash
python app.py
```

Finally, enter this URL into your favoured web browser:

```text
http://127.0.0.1:5000
```

## What I learned

Working on QRKIT enabled me to investigate how Flask processes information from forms and how Python libraries can be used to produce and manipulate images.

In particular I discovered how to utilise various QR types and manually input colours (using Pillow) and how to output images in a range of file types including SVG.

Furthermore I developed my knowledge of HTML forms, CSS design, JavaScript event functions, information confirmation and dealing with a variety of file types.

I found it especially difficult to ensure that manually inputted colours and chosen QR types were successfully utilised in the PNG, SVG and WEBP files. Investigating and then overcoming these problems increased my comprehension of the image production processes within the QR code library.

## AI Note

During the development of my application I referred to ChatGPT in order to firstly enhance my understanding of errors, and then to research and evaluate ways of overcoming them. I also used it to both explain and analyse code. I analysed, modified and tested any recommended alterations.

---

Learning… and producing! :D
