#!/usr/bin/env python3
"""Compile, run and test one lesson: Java, Python and Go, or Java, Python and C++ under lessons/dsa/.

Passes only if, in every language, the program prints expected_output.txt exactly
and the set of passing tests is exactly cases.txt with no failures or skips.
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path


def sh(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300)
    # JVMs print this banner when JAVA_TOOL_OPTIONS is set; it is not program output.
    err = "\n".join(l for l in p.stderr.splitlines() if not l.startswith("Picked up JAVA_TOOL_OPTIONS"))
    return p.returncode, p.stdout, err


def run(lesson: Path) -> dict:
    lesson = lesson.resolve()
    cases = sorted(lesson.joinpath("cases.txt").read_text().split())
    expected = lesson.joinpath("expected_output.txt").read_text()
    if not cases or not expected.strip():
        raise SystemExit("cases.txt and expected_output.txt must not be empty")
    res = {}

    def record(lang, build, program, tests, pattern):
        problems = []
        if build[0]:
            problems.append("build failed: " + build[2][-800:])
        if program[0] or program[1] != expected:
            problems.append(f"program output differs from expected_output.txt: {program[1]!r} {program[2][-400:]}")
        passed = sorted(re.findall(pattern, tests[1] + "\n" + tests[2], re.M))
        if tests[0]:
            problems.append("tests failed: " + (tests[1] + tests[2])[-800:])
        if passed != cases:
            problems.append(f"passing tests {passed} != cases.txt {cases}")
        res[lang] = {"ok": not problems, "tests_passed": len(passed), "problems": problems}

    with tempfile.TemporaryDirectory() as out:
        j = lesson / "java"
        src = [str(p) for p in sorted(j.glob("src/**/*.java")) + sorted(j.glob("test/**/*.java"))]
        build = sh(["javac", "-Xlint:all", "-Werror", "-d", out, *src], j)
        tests = [p.stem for p in j.glob("test/**/*Test.java")]
        if len(tests) != 1:
            raise SystemExit("java/test needs exactly one *Test.java")
        record("java", build, sh(["java", "-cp", out, "Main"], j), sh(["java", "-cp", out, tests[0]], j), r"^PASS (\w+)$")
        for before in j.glob("before/*.java"):
            code, out_, err = sh(["java", str(before)], j)
            want = before.parent / "expected_output.txt"  # optional: needed if the video shows this output
            if code or (want.exists() and out_ != want.read_text()):
                res["java"]["ok"] = False
                res["java"]["problems"].append(f"{before.name}: {out_!r} {err[-400:]}")
    p = lesson / "python"
    record("python", (0, "", ""), sh([sys.executable, "-B", "main.py"], p),
           sh([sys.executable, "-B", "-m", "unittest", "-v"], p), r"^test_(\w+) .*ok$")
    if "dsa" in lesson.parts:
        c = lesson / "cpp"
        flags = ["g++", "-std=c++20", "-O1", "-Wall", "-Wextra", "-Werror", "-fsanitize=address,undefined"]
        with tempfile.TemporaryDirectory() as out:
            a = sh([*flags, "main.cpp", "-o", f"{out}/main"], c)
            b = sh([*flags, "test.cpp", "-o", f"{out}/test"], c)
            ok = not (a[0] or b[0])
            record("cpp", (int(not ok), "", a[2] + b[2]), sh([f"{out}/main"], c) if ok else (1, "", ""),
                   sh([f"{out}/test"], c) if ok else (1, "", ""), r"^PASS (\w+)$")
    else:
        g = lesson / "go"
        record("go", sh(["go", "vet", "./..."], g), sh(["go", "run", "."], g),
               sh(["go", "test", "-count=1", "-v", "./..."], g), r"^--- PASS: Test_(\w+) ")
    examples = {}
    for d in sorted(lesson.glob("examples/*/cases.txt")):  # real-life examples follow the same rules
        examples[d.parent.name] = run(d.parent)
        for lang, r in examples[d.parent.name]["languages"].items():
            if not r["ok"]:
                res[lang]["ok"] = False
                res[lang]["problems"].append(f"example {d.parent.name}: " + "; ".join(r["problems"]))
    return {"ok": all(v["ok"] for v in res.values()), "cases": cases, "languages": res,
            "examples": {k: v["ok"] for k, v in examples.items()}}


if __name__ == "__main__":
    r = run(Path(sys.argv[1]))
    print(json.dumps(r, indent=2))
    sys.exit(0 if r["ok"] else 1)
