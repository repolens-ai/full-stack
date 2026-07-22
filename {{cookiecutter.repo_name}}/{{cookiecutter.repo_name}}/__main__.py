import sys

from {{cookiecutter.repo_name}}.{{cookiecutter.repo_name}} import fib


def main() -> None:
    n = int(sys.argv[1])
    print(fib(n))


if __name__ == "__main__":
    main()
