"""Generate greetings for people enrolled in a configured course."""

from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from greetings import CourseGreeter 


def main() -> None:
    greeter = CourseGreeter()
    greeter.generate_greetings(
        people_file=PROJECT_ROOT / "data" / "people.json",
        config_file=PROJECT_ROOT / "config" / "config.json",
        output_file=PROJECT_ROOT / "data" / "final" / "greeting.txt",
    )


if __name__ == "__main__":
  main()
