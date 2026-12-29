"""Print the day record/log text."""
import pathlib
print(pathlib.Path(__file__).with_name("the_build.txt").read_text(), end="")
