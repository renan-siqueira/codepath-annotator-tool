import os


def add_relative_path_comment(file_path: str, base_dir: str, comment_prefix: str) -> None:
    """Add relative path as first line with correct comment prefix."""
    relative_path = os.path.relpath(file_path, base_dir)

    with open(file_path, "r", encoding="utf-8") as f:
        original_content = f.read()

    header = f"{comment_prefix} {relative_path}"

    if original_content.startswith(header):
        return  # already processed

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"{header}\n\n{original_content}")


def process_files(base_dir: str, extensions: list, comment_styles: dict, default_comment: str) -> None:
    """Walk through base_dir and update matching files."""
    for root, _, files in os.walk(base_dir):
        for name in files:
            _, ext = os.path.splitext(name)
            if ext in extensions:
                abs_path = os.path.join(root, name)
                prefix = comment_styles.get(ext, default_comment)
                add_relative_path_comment(abs_path, base_dir, prefix)
