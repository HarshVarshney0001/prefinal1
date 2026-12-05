"""Single entry point: runs every pipeline stage in order."""
from src import s1_collect, s2_classify, s3_label, s4_results

STEPS = [
    ("s1_collect.run", s1_collect.run),
    ("s2_classify.run", s2_classify.run),
    ("s3_label.run", s3_label.run),
    ("s3_label.run_check", s3_label.run_check),
    ("s4_results.run", s4_results.run),
]


def main():
    for name, step in STEPS:
        print(f"==> {name}")
        step()
    print("Done")


if __name__ == "__main__":
    main()
