import argparse
import json
import os
from src.annotator.module import process_files


def main(params_path: str = "params.json") -> None:
    """Main orchestrator: load params and run processing."""
    if not os.path.exists(params_path):
        raise FileNotFoundError(f"Params file not found: {params_path}")

    with open(params_path, "r", encoding="utf-8") as f:
        params = json.load(f)

    base_dir = params["input_path"]
    extensions = params["extensions"]
    comment_styles = params.get("comment_styles", {})
    default_comment = params.get("default_comment", "//")

    process_files(base_dir, extensions, comment_styles, default_comment)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Annotate source files with relative paths.")
    parser.add_argument(
        "--params-path",
        default="params.json",
        help="Path to JSON config file (default: params.json)",
    )
    args = parser.parse_args()
    main(args.params_path)
