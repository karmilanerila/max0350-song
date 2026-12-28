import os

LINE = "'Lovely Day' by Bill Withers — three years of morning walks trying to hold his eighteen-second note; I still run out of air two lampposts before he lets go."


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
