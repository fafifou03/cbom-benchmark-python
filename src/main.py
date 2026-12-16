from importlib import import_module
import sys

suite = {
    "CT01": "extra.ct01",
    "CT02": "extra.ct02",
    "CT03": "extra.ct03",
    "CT04": "extra.ct04",
    "CT05": "extra.ct05",
    "CT06": "extra.ct06",
    "CT07": "extra.ct07",
    "CT08": "extra.ct08",
    "CT09": "extra.ct09",
    "CT10": "extra.ct10",
    "CT11": "extra.ct11",
    "CT12": "extra.ct12",
    "CT13": "extra.ct13",
    "CT14": "extra.ct14",
    "CT15": "extra.ct15",
    "CT16": "extra.ct16",
    "CT17": "extra.ct17",
    "CT18": "extra.ct18",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
