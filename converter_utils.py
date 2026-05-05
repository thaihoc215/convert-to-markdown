import os


def resolve_output_path(input_path: str, output_path: str) -> str:
    """
    Resolve the output markdown file path.

    If output_path is provided, return it as-is.
    If empty, derive the output path from the input file:
    same directory and base name, with .md extension.
    """
    if output_path and output_path.strip():
        return output_path.strip()

    base, _ = os.path.splitext(input_path)
    return f"{base}.md"
