from importlib import import_module
import sys

suite = {
    "FP01": "negative.fp01",
    "FP02": "negative.fp02",
    "FP03": "negative.fp03",
    "FP04": "negative.fp04",
    "FP05": "negative.fp05",
    "FP06": "negative.fp06",
    "FP07": "negative.fp07",
    "FP08": "negative.fp08",
    "FP09": "negative.fp09",
    "FP10": "negative.fp10",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
