"""Parse the data tables of Pokemon Showdown's .ts files as plain data.

Nothing is executed: the file is read as text and the object literal after
`export const X ... = {` is parsed. Functions, arrow functions and other code
are skipped and stored as the marker FUNC, which is all this project needs
(it only reads names, numbers, strings, flags and lists).
"""
import re

FUNC = "<function>"
UNDEF = "<undefined>"


class Parser:
    def __init__(self, text):
        self.s = text
        self.i = 0
        self.n = len(text)

    # ---------- low level ----------
    def ws(self):
        s, n = self.s, self.n
        while self.i < n:
            c = s[self.i]
            if c in " \t\r\n,":
                self.i += 1
            elif s.startswith("//", self.i):
                j = s.find("\n", self.i)
                self.i = n if j < 0 else j + 1
            elif s.startswith("/*", self.i):
                j = s.find("*/", self.i + 2)
                self.i = n if j < 0 else j + 2
            else:
                break

    def peek(self):
        self.ws()
        return self.s[self.i] if self.i < self.n else ""

    def string(self):
        q = self.s[self.i]
        self.i += 1
        out = []
        while self.i < self.n:
            c = self.s[self.i]
            if c == "\\":
                nxt = self.s[self.i + 1]
                if nxt == "u" and re.match(r"[0-9a-fA-F]{4}", self.s[self.i + 2:self.i + 6]):
                    out.append(chr(int(self.s[self.i + 2:self.i + 6], 16)))
                    self.i += 6
                    continue
                if nxt == "u" and self.s.startswith("{", self.i + 2):
                    j = self.s.find("}", self.i + 3)
                    out.append(chr(int(self.s[self.i + 3:j], 16)))
                    self.i = j + 1
                    continue
                out.append({"n": "\n", "t": "\t"}.get(nxt, nxt))
                self.i += 2
                continue
            if c == q:
                self.i += 1
                break
            if q == "`" and self.s.startswith("${", self.i):
                # template expression: keep raw
                j = self.skip_balanced(self.i + 1)
                out.append(self.s[self.i:j])
                self.i = j
                continue
            out.append(c)
            self.i += 1
        return "".join(out)

    def skip_balanced(self, j):
        """j points at an opening bracket; return index after its match."""
        s = self.s
        depth = 0
        while j < self.n:
            c = s[j]
            if c in "\"'`":
                save = self.i
                self.i = j
                self.string()
                j = self.i
                self.i = save
                continue
            if s.startswith("//", j):
                k = s.find("\n", j)
                j = self.n if k < 0 else k + 1
                continue
            if s.startswith("/*", j):
                k = s.find("*/", j + 2)
                j = self.n if k < 0 else k + 2
                continue
            if c in "{[(":
                depth += 1
            elif c in "}])":
                depth -= 1
                if depth == 0:
                    return j + 1
            j += 1
        return j

    def skip_expression(self):
        """Skip any expression up to the next top-level , or closing bracket."""
        s = self.s
        while self.i < self.n:
            c = s[self.i]
            if c in ",}]":
                return
            if c in "{[(":
                self.i = self.skip_balanced(self.i)
                continue
            if c in "\"'`":
                self.string()
                continue
            self.i += 1

    # ---------- values ----------
    def value(self):
        c = self.peek()
        if c == "{":
            return self.obj()
        if c == "[":
            return self.arr()
        if c in "\"'`":
            v = self.string()
            return self.maybe_rest(v)
        m = re.compile(r"-?\d+(\.\d+)?").match(self.s, self.i)
        if m:
            self.i = m.end()
            v = float(m.group()) if m.group(1) else int(m.group())
            return self.maybe_rest(v)
        for word, val in (("true", True), ("false", False), ("null", None), ("undefined", UNDEF)):
            if self.s.startswith(word, self.i) and not re.match(r"[\w$]", self.s[self.i + len(word):self.i + len(word) + 1] or " "):
                self.i += len(word)
                return self.maybe_rest(val)
        # anything else (function, arrow, identifier, expression)
        self.skip_expression()
        return FUNC

    def maybe_rest(self, v):
        # a value followed by an operator (e.g. 'a' + b, 5 * 2) -> treat as code
        self.ws_inline()
        if self.i < self.n and self.s[self.i] not in ",}]\n\r\t ":
            self.skip_expression()
            return FUNC
        return v

    def ws_inline(self):
        while self.i < self.n and self.s[self.i] in " \t":
            self.i += 1

    def arr(self):
        self.i += 1
        out = []
        while True:
            c = self.peek()
            if c == "]":
                self.i += 1
                return out
            if c == "":
                return out
            if self.s.startswith("...", self.i):
                self.i += 3
                self.skip_expression()
                continue
            out.append(self.value())

    def key(self):
        c = self.peek()
        if c in "\"'":
            return self.string()
        if c == "[":
            j = self.skip_balanced(self.i)
            k = self.s[self.i:j]
            self.i = j
            return k
        m = re.compile(r"[\w$]+").match(self.s, self.i)
        if not m:
            return None
        self.i = m.end()
        return m.group()

    def obj(self):
        self.i += 1
        out = {}
        while True:
            c = self.peek()
            if c == "}":
                self.i += 1
                return out
            if c == "":
                return out
            if self.s.startswith("...", self.i):
                self.i += 3
                self.skip_expression()
                continue
            start = self.i
            k = self.key()
            if k is None:
                self.i = start + 1
                continue
            # getters/setters/async/methods: name(...) { ... }
            if k in ("get", "set", "async") and re.match(r"\s+[\w$]+\s*\(", self.s[self.i:self.i + 80]):
                self.key()
            c = self.peek()
            if c == "(":
                self.i = self.skip_balanced(self.i)  # params
                self.ws()
                if self.s.startswith(":", self.i):  # return type
                    while self.i < self.n and self.s[self.i] != "{":
                        self.i += 1
                if self.peek() == "{":
                    self.i = self.skip_balanced(self.i)
                out[k] = FUNC
                continue
            if c == ":":
                self.i += 1
                out[k] = self.value()
                continue
            # shorthand property
            out[k] = FUNC


def load_table(path, name=None):
    text = open(path, encoding="utf-8").read()
    pat = r"export const (\w+)\s*(?::[^=]*)?=\s*\{"
    for m in re.finditer(pat, text):
        if name and m.group(1) != name:
            continue
        p = Parser(text)
        p.i = m.end() - 1
        return p.obj()
    raise ValueError(f"table {name} not found in {path}")


def load_formats(path):
    """Return list of format dicts from config/formats.ts."""
    text = open(path, encoding="utf-8").read()
    m = re.search(r"export const Formats[^=]*=\s*\[", text)
    p = Parser(text)
    p.i = m.end() - 1
    return p.arr()
