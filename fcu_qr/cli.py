#!/usr/bin/env python3
"""
FCU QR Code Generator CLI

A command-line tool for generating QR codes with optional center images.
"""

import os
import sys
from pathlib import Path
from typing import Optional

import click
import qrcode
from PIL import Image, ImageDraw


def create_qr_with_image(data: str, image_path: Optional[str] = None, output_path: str = "qrcode.png") -> None:
    """
    Create a QR code with optional center image.
    
    Args:
        data: The data to encode in the QR code
        image_path: Optional path to an image to place in the center
        output_path: Path where the generated QR code will be saved
    """
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo
        box_size=10,
        border=4,
    )
    
    # Add data and make the QR code
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create QR code image
    qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
    
    if image_path and os.path.exists(image_path):
        # Open and process the center image
        center_img = Image.open(image_path)
        
        # Calculate center image size (should be about 1/5 of QR code size)
        qr_width, qr_height = qr_img.size
        center_size = min(qr_width, qr_height) // 5
        
        # Resize center image while maintaining aspect ratio
        center_img.thumbnail((center_size, center_size), Image.Resampling.LANCZOS)
        
        # Create a white background slightly larger than the center image
        bg_size = center_size + 20  # Add padding
        background = Image.new('RGB', (bg_size, bg_size), 'white')
        
        # Calculate position to center the image on the background
        bg_x = (bg_size - center_img.width) // 2
        bg_y = (bg_size - center_img.height) // 2
        background.paste(center_img, (bg_x, bg_y))
        
        # Calculate position to center the background on the QR code
        pos_x = (qr_width - bg_size) // 2
        pos_y = (qr_height - bg_size) // 2
        
        # Paste the center image with background onto the QR code
        qr_img.paste(background, (pos_x, pos_y))
    
    # Save the final QR code
    qr_img.save(output_path)
    click.echo(f"QR code saved to: {output_path}")


@click.command()
@click.option(
    '--data', 
    required=True, 
    help='The data to encode in the QR code (text, URL, etc.)'
)
@click.option(
    '--image-path', 
    type=click.Path(exists=True, path_type=Path),
    help='Path to an image file to place in the center of the QR code'
)
@click.option(
    '--output', 
    default='qrcode.png',
    help='Output file path for the generated QR code (default: qrcode.png)'
)
@click.option(
    '--size',
    default=10,
    type=int,
    help='Size of each box in the QR code (default: 10)'
)
@click.option(
    '--border',
    default=4,
    type=int,
    help='Border size around the QR code (default: 4)'
)
def main(data: str, image_path: Optional[Path], output: str, size: int, border: int) -> None:
    """
    Generate a QR code with optional center image.
    
    This tool creates a QR code from the provided data and optionally places
    an image in the center of the QR code. The center image is automatically
    resized to fit properly within the QR code while maintaining readability.
    
    Examples:
    
        # Basic QR code
        fcu-qr --data "https://www.example.com"
        
        # QR code with center image
        fcu-qr --data "Contact Info" --image-path logo.png
        
        # Custom output path and settings
        fcu-qr --data "Hello World" --image-path icon.jpg --output my_qr.png --size 15
    """
    try:
        # Convert Path to string if provided
        image_path_str = str(image_path) if image_path else None
        
        # Validate image file if provided
        if image_path_str and not os.path.exists(image_path_str):
            click.echo(f"Error: Image file '{image_path_str}' does not exist.", err=True)
            sys.exit(1)
        
        # Update QR code settings if provided
        if size != 10 or border != 4:
            # We need to recreate the QR code with custom settings
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=size,
                border=border,
            )
            qr.add_data(data)
            qr.make(fit=True)
            qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
            
            if image_path_str:
                # Process center image
                center_img = Image.open(image_path_str)
                qr_width, qr_height = qr_img.size
                center_size = min(qr_width, qr_height) // 5
                
                center_img.thumbnail((center_size, center_size), Image.Resampling.LANCZOS)
                bg_size = center_size + 20
                background = Image.new('RGB', (bg_size, bg_size), 'white')
                
                bg_x = (bg_size - center_img.width) // 2
                bg_y = (bg_size - center_img.height) // 2
                background.paste(center_img, (bg_x, bg_y))
                
                pos_x = (qr_width - bg_size) // 2
                pos_y = (qr_height - bg_size) // 2
                qr_img.paste(background, (pos_x, pos_y))
            
            qr_img.save(output)
            click.echo(f"QR code saved to: {output}")
        else:
            # Use the default function
            create_qr_with_image(data, image_path_str, output)
            
        # Display QR code info
        click.echo(f"Data encoded: {data}")
        if image_path_str:
            click.echo(f"Center image: {image_path_str}")
        click.echo(f"Box size: {size}, Border: {border}")
        
    except Exception as e:
        click.echo(f"Error generating QR code: {str(e)}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()