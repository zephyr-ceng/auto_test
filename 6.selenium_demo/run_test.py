from pathlib import Path
import os
import sys

try:
    import pytest
except ModuleNotFoundError:
    print("[ERROR] 未安装 pytest，无法运行自动化用例。")
    print("请先在当前项目目录执行：")
    print("  py -m pip install -r requirements.txt")
    print("如果你的电脑没有 py 命令，也可以使用：")
    print("  python -m pip install -r requirements.txt")
    sys.exit(1)


def main():
    project_root = Path(__file__).resolve().parent
    os.chdir(project_root)

    print("=" * 70)
    print("Selenium UI Test Runner")
    print(f"Project: {project_root}")
    print("Pytest concise mode will hide captured logs unless a test fails.")
    print("=" * 70)

    pytest_args = [
        str(project_root / "tests"),
        "-q",
        "--tb=short",
        "-rN",
        "--show-capture=no",
        "--disable-warnings",
    ]

    return pytest.main(pytest_args)


if __name__ == "__main__":
    sys.exit(main())
