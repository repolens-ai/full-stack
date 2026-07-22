import sys
from pathlib import Path


def set_python_version() -> None:
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}"

    file_names = ["Dockerfile", "Pipfile", ".github/workflows/test.yml"]
    for file_name in file_names:
        path = Path(file_name)
        contents = path.read_text()
        contents = contents.replace("{python_version}", python_version)
        path.write_text(contents)


SUCCESS = "\x1b[1;32m"
TERMINATOR = "\x1b[0m"


def main() -> None:
    set_python_version()
    print(SUCCESS + "Project successfully initialized" + TERMINATOR)


if __name__ == "__main__":
    main()
