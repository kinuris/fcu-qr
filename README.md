# FCU QR Code Generator

A command-line tool for generating QR codes with optional center images.

## Features

- Generate QR codes from any text data (URLs, contact info, plain text, etc.)
- Add custom images to the center of QR codes
- Customizable QR code size and border
- High error correction for better readability even with center images
- Simple CLI interface

## Installation

1. Clone or download this repository
2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

Or install manually:
```bash
pip install qrcode[pil] pillow click
```

## Usage

### Basic QR Code
```bash
fcu-qr --data "https://www.example.com"
```

### QR Code with Center Image
```bash
fcu-qr --data "Contact Information" --image-path logo.png
```

### Custom Output and Settings
```bash
fcu-qr --data "Hello World" --image-path icon.jpg --output my_qr.png --size 15 --border 6
```

## Command Line Options

- `--data` (required): The data to encode in the QR code
- `--image-path`: Path to an image file to place in the center of the QR code
- `--output`: Output file path for the generated QR code (default: qrcode.png)
- `--size`: Size of each box in the QR code (default: 10)
- `--border`: Border size around the QR code (default: 4)

## Examples

1. **Simple URL QR Code:**
   ```bash
   fcu-qr --data "https://github.com"
   ```

2. **QR Code with Logo:**
   ```bash
   fcu-qr --data "Visit our website!" --image-path company_logo.png --output website_qr.png
   ```

3. **Contact Information QR Code:**
   ```bash
   fcu-qr --data "BEGIN:VCARD
   VERSION:3.0
   FN:John Doe
   ORG:Example Corp
   TEL:+1234567890
   EMAIL:john@example.com
   END:VCARD" --image-path profile.jpg
   ```

4. **WiFi QR Code:**
   ```bash
   fcu-qr --data "WIFI:T:WPA;S:NetworkName;P:password;;" --output wifi_qr.png
   ```

## Technical Details

- Uses high error correction (ERROR_CORRECT_H) to ensure QR codes remain readable even with center images
- Center images are automatically resized to approximately 1/5 of the QR code size
- Images are placed on a white background with padding for better contrast
- Supports various image formats (PNG, JPEG, GIF, etc.)

## Requirements

- Python 3.12+
- qrcode[pil]
- Pillow
- click

## License

This project is open source and available under the MIT License.