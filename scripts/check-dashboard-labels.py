#!/usr/bin/env python3
"""Check that public dashboards work without Giant Swarm-specific labels.

Public dashboards (the ones under a "Shared Org" directory) also ship with the
Standalone Observability Platform, where metrics and logs may not carry Giant
Swarm's `cluster_id` or `installation` labels. They must still show data there.

When a label is missing, a Grafana query variable built from its values has no
options and resolves to "", and in PromQL/LogQL `label=~""` matches series
without the label. So the check looks at every matcher on those labels and
fails when it can't match an empty label:
- a fixed value that requires the label, e.g. cluster_id="deu01" or cluster_id!="";
- a variable whose "All" value requires the label, e.g. allValue ".+";
- a multi-value or "All" variable used with `=` instead of `=~`.

It won't change any files and takes no arguments. Run it from the root of the
repository, then check its logs and return value.

The list of problem dashboards is printed between BEGIN_DASHBOARD_PROBLEMS /
END_DASHBOARD_PROBLEMS markers so CI can extract a concise summary.
"""

import json
import re
import sys
from pathlib import Path

LABELS = ("cluster_id", "installation")

# A matcher on one of LABELS with a double- or single-quoted value.
MATCHER = re.compile(
    r"\b(?P<label>%s)\s*(?P<op>=~|!~|!=|=)\s*(?:\"(?P<dq>[^\"]*)\"|'(?P<sq>[^']*)')"
    % "|".join(LABELS)
)

# A variable reference: $var, ${var}, ${var:format}, [[var]] or [[var:format]].
VAR_REF = re.compile(r"\$\{(\w+)(?::[^}]*)?\}|\$(\w+)|\[\[(\w+)(?::[^\]]*)?\]\]")

# Variable types whose value doesn't come from the data, so it stays the same
# when a label is missing.
FIXED_TYPES = ("constant", "custom", "textbox")


def variables(dashboard):
    """Return the dashboard's variables by name, for both dashboard schemas.

    The classic schema keeps them in .templating.list[] with a `type`; the v2
    schema in .spec.variables[].spec, with the type in the variable's `kind`.
    """
    found = {}
    for variable in (dashboard.get("templating") or {}).get("list") or []:
        if isinstance(variable, dict) and variable.get("name"):
            found[variable["name"]] = {**variable, "type": variable.get("type", "")}
    for variable in (dashboard.get("spec") or {}).get("variables") or []:
        spec = variable.get("spec") if isinstance(variable, dict) else None
        if isinstance(spec, dict) and spec.get("name"):
            kind = variable.get("kind", "").removesuffix("Variable").lower()
            found[spec["name"]] = {**spec, "type": {"text": "textbox"}.get(kind, kind)}
    return found


def is_multi(variable):
    return bool(variable.get("multi") or variable.get("includeAll"))


def current_value(variable):
    """The value a constant, custom or text box variable keeps."""
    if variable["type"] == "constant" or variable["type"] == "textbox":
        query = variable.get("query")
        if isinstance(query, str):
            return query
    value = (variable.get("current") or {}).get("value", "")
    if isinstance(value, list):
        return "|".join(value)
    return value if isinstance(value, str) else ""


def empty_value(name, variables, seen=()):
    """Return the value a variable takes when the label is missing.

    A variable built from the data has no options then, so it is its "All"
    value when it has one, otherwise "". A constant, custom or text box
    variable keeps its value. Variables inside that value are resolved too.
    Unknown variables, such as Grafana's built-in ones, resolve to "".
    """
    variable = variables.get(name)
    if variable is None or name in seen:
        return ""
    if variable["type"] in FIXED_TYPES:
        value = current_value(variable)
    elif variable.get("includeAll") and variable.get("allValue"):
        value = variable["allValue"]
    else:
        value = ""
    return substitute(value, variables, (*seen, name))


def substitute(text, variables, seen=()):
    return VAR_REF.sub(lambda m: empty_value(next(filter(None, m.groups())), variables, seen), text)


def matches_empty(regex):
    try:
        return re.fullmatch(regex, "") is not None
    except re.error:
        return False


def strings(node, in_matcher=False):
    """Yield every string in the dashboard, except field override matchers.

    A field override's `matcher` selects series by their display name, e.g.
    `{cluster_id="x"}`, to style them. It doesn't decide which data appears.
    """
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for item in node:
            yield from strings(item)
    elif isinstance(node, dict):
        for key, value in node.items():
            if key != "matcher":
                yield from strings(value)


def check(dashboard):
    """Return one problem per matcher that doesn't match an empty label."""
    vars_ = variables(dashboard)
    matchers = {
        (m["label"], m["op"], m["dq"] if m["dq"] is not None else m["sq"])
        for text in strings(dashboard)
        for m in MATCHER.finditer(text)
    }
    problems = []
    for label, op, raw in sorted(matchers):
        refs = [next(filter(None, m.groups())) for m in VAR_REF.finditer(raw)]
        value = substitute(raw, vars_)
        matcher = f'{label}{op}"{raw}"'
        if op == "=" and any(is_multi(vars_[r]) for r in refs if r in vars_):
            problems.append(f"{matcher}: multi-value or All variable needs =~")
        elif (
            (op == "=" and value != "")
            or (op == "=~" and not matches_empty(value))
            or (op == "!=" and value == "")
            or (op == "!~" and matches_empty(value))
        ):
            if refs:
                problems.append(
                    f"{matcher}: requires the label when the variable has no values or All is selected"
                )
            else:
                problems.append(f"{matcher}: requires the label")
    return problems


def main():
    log_length = 19
    problems = []

    def record(path, msg):
        print(f"{msg:<{log_length}} {path}")
        problems.append(f"- `{path}`: {msg}")

    for path in sorted(Path("helm/dashboards").rglob("*.json")):
        if "Shared Org" not in path.parts:
            continue
        try:
            dashboard = json.loads(path.read_text())
        except (OSError, ValueError) as err:
            record(path, f"Invalid JSON: {err}")
            continue
        try:
            findings = check(dashboard)
        except Exception as err:  # Report the dashboard instead of stopping the check.
            record(path, f"Check failed: {err!r}")
            continue
        if not findings:
            print(f"{'OK':<{log_length}} {path}")
        for finding in findings:
            record(path, finding)

    if problems:
        print("BEGIN_DASHBOARD_PROBLEMS")
        print("\n".join(problems))
        print("END_DASHBOARD_PROBLEMS")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
