import sys

from scoreloom.loop import evaluate_and_store


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help", "eval"):
        summary = evaluate_and_store()
        print("%d passed, %d failed" % (summary["passed"], summary["failed"]))
        for case in summary["cases"]:
            mark = "ok" if case["passed"] else "FAIL"
            print("%s  %-12s  f1=%.3f  %s" % (mark, case["id"], case["f1"], ",".join(case["missing"])))
        return 0
    print("unknown command", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
