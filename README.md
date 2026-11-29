
# itsA2QR

A free static QR code generator for website URLs.

itsA2QR allows users to generate and download QR codes for external website links without subscriptions, accounts, or third-party redirect services.

## Features

- Generate static QR codes for website URLs.
- Preview generated QR codes.
- Download QR codes in PNG format.
- Validate HTTP and HTTPS website URLs.
- No login or registration required.
- No watermark.
- No expiry or scan limits imposed by itsA2QR.

## Live Demo

Try itsA2QR here:

https://itsa2qr.onrender.com

## Technology Stack

- Python
- Flask
- HTML5
- CSS3
- qrcode
- Pillow

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AayushAggarwal06/itsA2QR.git
cd itsA2QR
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000/

## How It Works

itsA2QR generates static QR codes that directly contain the original website URL. It does not use an intermediate redirect link.

The QR code can continue to work independently of the itsA2QR website, provided the destination website remains available.
