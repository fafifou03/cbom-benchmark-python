from importlib import import_module
import sys

suite = {
    "A001-L08": "level08.a001_l08",
    "A002-L08": "level08.a002_l08",
    "A003-L08": "level08.a003_l08",
    "A004-L08": "level08.a004_l08",
    "A005-L08": "level08.a005_l08",
    "A006-L08": "level08.a006_l08",
    "A007-L08": "level08.a007_l08",
    "A008-L08": "level08.a008_l08",
    "A009-L08": "level08.a009_l08",
    "A010-L08": "level08.a010_l08",
    "A011-L08": "level08.a011_l08",
    "A012-L08": "level08.a012_l08",
    "A013-L08": "level08.a013_l08",
    "A014-L08": "level08.a014_l08",
    "A015-L08": "level08.a015_l08",
    "A016-L08": "level08.a016_l08",
    "A017-L08": "level08.a017_l08",
    "A018-L08": "level08.a018_l08",
    "A019-L08": "level08.a019_l08",
    "A020-L08": "level08.a020_l08",
    "A021-L08": "level08.a021_l08",
    "A022-L08": "level08.a022_l08",
    "A023-L08": "level08.a023_l08",
    "A024-L08": "level08.a024_l08",
    "A025-L08": "level08.a025_l08",
    "A026-L08": "level08.a026_l08",
    "A027-L08": "level08.a027_l08",
    "A028-L08": "level08.a028_l08",
    "A029-L08": "level08.a029_l08",
    "A030-L08": "level08.a030_l08",
    "A031-L08": "level08.a031_l08",
    "A032-L08": "level08.a032_l08",
    "A033-L08": "level08.a033_l08",
    "A034-L08": "level08.a034_l08",
    "A035-L08": "level08.a035_l08",
    "A036-L08": "level08.a036_l08",
    "A037-L08": "level08.a037_l08",
    "A038-L08": "level08.a038_l08",
    "A039-L08": "level08.a039_l08",
    "A040-L08": "level08.a040_l08",
}

if __name__ == "__main__":
    selected = sys.argv[1:] or list(suite)
    for name in selected:
        if name not in suite:
            raise SystemExit("Unknown case ID")
        import_module(suite[name]).run()
        print("PASS", name, flush=True)
