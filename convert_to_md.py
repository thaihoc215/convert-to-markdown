import os
import sys
import tempfile
from markitdown import MarkItDown
from converter_utils import resolve_output_path

# Formats markitdown handles natively
MARKITDOWN_NATIVE_IMAGE_EXTS = {".jpg", ".jpeg", ".png"}

# Extra image formats we support via Pillow (convert to PNG first)
PILLOW_IMAGE_EXTS = {".gif", ".webp", ".bmp", ".tiff", ".tif"}

ALL_SUPPORTED_EXTS = (
    # Documents
    {".docx", ".pdf", ".html", ".htm", ".csv", ".xlsx", ".xls",
     ".pptx", ".epub", ".txt", ".md", ".zip"}
    | MARKITDOWN_NATIVE_IMAGE_EXTS
    | PILLOW_IMAGE_EXTS
)


def clean_path(path_str: str) -> str:
    """Strip surrounding whitespace and quotes (Windows 'Copy as path' adds quotes)."""
    return path_str.strip().strip('"').strip("'")


def normalize_image_to_png(input_path: str) -> tuple[str, bool]:
    """
    If the file is an image format not natively supported by markitdown,
    convert it to a temporary PNG using Pillow.

    Returns (path_to_use, was_temp_file).
    """
    ext = os.path.splitext(input_path)[1].lower()
    if ext not in PILLOW_IMAGE_EXTS:
        return input_path, False

    try:
        from PIL import Image
    except ImportError:
        print(
            "Warning: Pillow is not installed. Cannot convert "
            f"{ext} images. Run: pip install Pillow"
        )
        return input_path, False

    img = Image.open(input_path)
    # For animated GIF, use only the first frame
    if hasattr(img, "n_frames") and img.n_frames > 1:
        img.seek(0)
    # Convert palette/RGBA modes that PNG handles correctly
    if img.mode in ("P", "RGBA"):
        img = img.convert("RGBA")
    else:
        img = img.convert("RGB")

    tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    tmp.close()
    img.save(tmp.name, format="PNG")
    return tmp.name, True


def main():
    print("=== MarkItDown Converter ===")
    print(
        "Supported: .docx .pdf .html .csv .xlsx .pptx .epub "
        ".jpg .jpeg .png .gif .webp .bmp .tiff .txt .md .zip\n"
    )

    input_prompt = input("Enter the path of the file to convert:\n> ")
    input_path = clean_path(input_prompt)

    if not os.path.exists(input_path):
        print(f"Error: Input file does not exist at '{input_path}'")
        sys.exit(1)

    ext = os.path.splitext(input_path)[1].lower()
    if ext not in ALL_SUPPORTED_EXTS:
        print(
            f"Warning: '{ext}' is not in the known supported extensions. "
            "Attempting conversion anyway..."
        )

    output_prompt = input(
        "\nEnter the output markdown file path "
        "(leave empty to use same folder/name with .md extension):\n> "
    )
    output_path = clean_path(output_prompt)
    final_output_path = resolve_output_path(input_path, output_path)

    # Pre-process image formats that markitdown doesn't natively accept
    convert_path, is_temp = normalize_image_to_png(input_path)
    if is_temp:
        print(f"  (Converted {ext} → temporary PNG for processing)")

    print(f"\nConverting '{input_path}'...")
    try:
        md = MarkItDown()
        result = md.convert(convert_path)

        with open(final_output_path, "w", encoding="utf-8") as f:
            f.write(result.text_content)

        print(f"Success! Markdown saved to:\n{final_output_path}")
    except Exception as e:
        print(f"\nConversion failed. Error details:\n{str(e)}")
        sys.exit(1)
    finally:
        if is_temp and os.path.exists(convert_path):
            os.unlink(convert_path)


if __name__ == "__main__":
    main()
