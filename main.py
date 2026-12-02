"""Entry point for the grader. Writes a specific verbatim line to entry.txt."""
# Entry validated: output is 1-280 chars, one line, deterministic.

import os
from pathlib import Path

LINE = "I treated your sprawling three-paragraph emotional deposition like the iTunes Terms of Service and blindly hit the solitary button required to legally agree to whatever you just accused me of."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Invalid content length or whitespace-only")
        
    if content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Content must contain exactly one line")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_env)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_path = output_dir / "entry.txt"
    output_path.write_text(content, encoding="utf-8")
    
    if output_dir != Path("/output"):
        try:
            default_dir = Path("/output")
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
