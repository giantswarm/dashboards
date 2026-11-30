#!/bin/bash
# This script enforces that public dashboards (the ones under a "Shared Org"
# directory) still show data when metrics carry no Giant Swarm-specific
# `cluster_id` or `installation` label, as on the Standalone Observability Platform.
#
# When a label is missing, a Grafana variable built from its values has no
# options and resolves to "", and in PromQL/LogQL `label=~""` matches series
# without the label. So the check looks at every matcher on those labels and
# fails when it can't match an empty label:
# - a fixed value that requires the label, e.g. cluster_id="deu01" or cluster_id!="";
# - a variable whose "All" value requires the label, e.g. allValue ".+";
# - a multi-value or "All" variable used with `=` instead of `=~`.
#
# It won't change any files and takes no arguments. Run it from the root of the
# repository, then check its logs and return value.
#
# The list of problem dashboards is printed between BEGIN_DASHBOARD_PROBLEMS /
# END_DASHBOARD_PROBLEMS markers so CI can extract a concise summary.
set -eu

# Prints one line per matcher that doesn't match an empty label.
# shellcheck disable=SC2016 # $ are jq and Grafana variables, not shell ones.
jq_filter='
# Variables of both schemas: v1 .templating.list[], v2 .spec.variables[].spec.
def variables: [.templating.list[]?] + [.spec.variables[]?.spec | objects];

# Names of the variables a string references: $var, ${var}, ${var:format} or [[var]].
def varRefs: [scan("\\$\\{?(\\w+)|\\[\\[(\\w+)") | map(strings) | .[0]] | unique;

def matchesEmpty: . as $re | try ("" | test("^(?:" + $re + ")$")) catch false;

(variables | map({key: .name, value: .}) | from_entries) as $vars
# Value a variable takes when the label is missing: its "All" value when it
# has one, otherwise "" (it has no options).
| def emptyValue($name):
    $vars[$name] as $v
    | if $v.includeAll == true and (($v.allValue // "") != "") then $v.allValue else "" end;
  def multi($name): $vars[$name] | (.multi == true or .includeAll == true);

# Only queries: expr (panels, annotations), query and definition (variables).
[.. | objects | (.expr, .query, .definition) | strings | scan("\\b(cluster_id|installation)\\s*(=~|!~|!=|=)\\s*(?:\"([^\"]*)\"|'"'"'([^'"'"']*)'"'"')")]
| unique[]
| .[0] as $label | .[1] as $op | (.[2] // .[3]) as $raw
| ($raw | varRefs) as $refs
| (reduce $refs[] as $n ($raw;
    gsub("\\$\\{" + $n + "(:[^}]*)?\\}|\\$" + $n + "\\b|\\[\\[" + $n + "\\]\\]"; emptyValue($n)))
  ) as $value
| "\($label)\($op)\"\($raw)\"" as $matcher
| if $op == "=" and any($refs[]; multi(.)) then
    "\($matcher): multi-value or All variable needs =~"
  elif ($op == "=" and $value != "")
    or ($op == "=~" and ($value | matchesEmpty | not))
    or ($op == "!=" and $value == "")
    or ($op == "!~" and ($value | matchesEmpty)) then
    if $refs == [] then "\($matcher): requires the label"
    else "\($matcher): requires the label when the variable has no values or All is selected"
    end
  else empty end
'

failures=0
problems=()
log_length=19

# Record a problem: print a log line and remember it for the summary.
record() {
    local msg="$1"
    printf "%-${log_length}s %s\n" "$msg" "$dashboardFile"
    problems+=("- \`${dashboardFile#./}\`: ${msg}")
    failures=$((failures+1))
}

# NOTE: a process substitution (not a pipe) is used so that the loop runs in the
# current shell and the "failures" counter survives the loop.
while read -r dashboardFile; do
    if ! findings=$(jq -r "$jq_filter" "$dashboardFile" 2>&1); then
        record "Invalid JSON"
        continue
    fi
    if [ -z "$findings" ]; then
        printf "%-${log_length}s %s\n" "OK" "$dashboardFile"
        continue
    fi
    while read -r finding; do
        record "$finding"
    done <<< "$findings"
done < <(find helm/dashboards/ -path "*/Shared Org/*" -name "*.json" | sort)

if [ "$failures" -gt 0 ]; then
    echo "BEGIN_DASHBOARD_PROBLEMS"
    printf '%s\n' "${problems[@]}"
    echo "END_DASHBOARD_PROBLEMS"
    exit 1
fi
