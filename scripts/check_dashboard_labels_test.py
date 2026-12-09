"""Tests for check-dashboard-labels.py. Run: python3 -m unittest discover -s scripts -p '*_test.py'"""

import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "check_dashboard_labels", Path(__file__).with_name("check-dashboard-labels.py")
)
cdl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cdl)


def query_var(name, **kwargs):
    return {"name": name, "type": "query", "query": "label_values(up, cluster_id)", **kwargs}


def v1(expr, *variables):
    """A classic dashboard with one panel query and the given variables."""
    return {
        "schemaVersion": 39,
        "templating": {"list": list(variables)},
        "panels": [{"targets": [{"expr": expr}]}],
    }


class CheckTest(unittest.TestCase):
    def assertOK(self, dashboard):
        self.assertEqual(cdl.check(dashboard), [])

    def assertProblem(self, dashboard, text):
        problems = cdl.check(dashboard)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(text, problems[0])

    # Matchers that work without the label.

    def test_single_value_variable(self):
        self.assertOK(v1('up{cluster_id="$cluster"}', query_var("cluster")))
        self.assertOK(v1('up{cluster_id=~"$cluster"}', query_var("cluster")))

    def test_multi_value_variable_with_regex(self):
        self.assertOK(v1('up{cluster_id=~"$cluster"}', query_var("cluster", multi=True)))

    def test_all_without_custom_value(self):
        self.assertOK(v1('up{cluster_id=~"$cluster"}', query_var("cluster", includeAll=True)))

    def test_all_value_matching_empty(self):
        self.assertOK(v1('up{cluster_id=~"$cluster"}', query_var("cluster", includeAll=True, allValue=".*")))

    def test_variable_syntaxes(self):
        for ref in ("${cluster}", "${cluster:regex}", "[[cluster]]", "[[cluster:regex]]", "($cluster)|$^"):
            with self.subTest(ref=ref):
                self.assertOK(v1(f'up{{cluster_id=~"{ref}"}}', query_var("cluster")))

    def test_single_quotes(self):
        self.assertOK(v1("up{cluster_id=~'$cluster'}", query_var("cluster")))

    def test_other_labels_ignored(self):
        self.assertOK(v1('up{namespace="kube-system", cluster="deu01"}'))

    def test_field_override_matcher_ignored(self):
        dashboard = v1('up{cluster_id=~"$cluster"}', query_var("cluster"))
        dashboard["panels"][0]["fieldConfig"] = {
            "overrides": [{"matcher": {"id": "byName", "options": '{cluster_id="deu01"}'}}]
        }
        self.assertOK(dashboard)

    def test_variable_without_name(self):
        self.assertOK(v1('up{cluster_id=~"$cluster"}', query_var("cluster"), {"type": "query"}))

    # Matchers that require the label.

    def test_fixed_value(self):
        self.assertProblem(v1('up{cluster_id="deu01"}'), "requires the label")
        self.assertProblem(v1('up{installation=~"deu.+"}'), "requires the label")
        self.assertProblem(v1('up{cluster_id!=""}'), "requires the label")
        self.assertProblem(v1('up{cluster_id!~""}'), "requires the label")

    def test_all_value_requiring_label(self):
        self.assertProblem(
            v1('up{cluster_id=~"$cluster"}', query_var("cluster", includeAll=True, allValue=".+")),
            "when the variable has no values or All is selected",
        )

    def test_all_value_from_another_variable(self):
        self.assertProblem(
            v1(
                'up{cluster_id=~"$cluster"}',
                query_var("cluster", includeAll=True, allValue="$any"),
                {"name": "any", "type": "constant", "query": ".+"},
            ),
            "when the variable has no values or All is selected",
        )
        self.assertOK(
            v1(
                'up{cluster_id=~"$cluster"}',
                query_var("cluster", includeAll=True, allValue="$any"),
                {"name": "any", "type": "constant", "query": ".*"},
            )
        )

    def test_multi_value_variable_with_equality(self):
        self.assertProblem(v1('up{cluster_id="$cluster"}', query_var("cluster", multi=True)), "needs =~")
        self.assertProblem(v1('up{cluster_id="$cluster"}', query_var("cluster", includeAll=True)), "needs =~")

    def test_constant_and_custom_variables_keep_their_value(self):
        self.assertProblem(
            v1('up{cluster_id="$c"}', {"name": "c", "type": "constant", "query": "deu01"}),
            "requires the label",
        )
        self.assertProblem(
            v1('up{cluster_id=~"$c"}', {"name": "c", "type": "custom", "current": {"value": "deu01"}}),
            "requires the label",
        )

    def test_matchers_outside_queries(self):
        dashboard = v1('up{cluster_id=~"$cluster"}', query_var("cluster"))
        dashboard["panels"].append({"options": {"alertInstanceLabelFilter": 'cluster_id="deu01"'}})
        self.assertProblem(dashboard, "requires the label")

    def test_v2_dashboard(self):
        dashboard = {
            "apiVersion": "dashboard.grafana.app/v2beta1",
            "spec": {
                "variables": [
                    {"kind": "QueryVariable", "spec": {"name": "cluster", "includeAll": True, "allValue": ".+"}},
                    {"kind": "ConstantVariable", "spec": {"name": "c", "query": "deu01"}},
                ],
                "elements": {
                    "p": {"spec": {"data": {"spec": {"queries": [{"spec": {"query": {"spec": {
                        "expr": 'up{cluster_id=~"$cluster", installation="$c"}'
                    }}}}]}}}}
                },
            },
        }
        problems = cdl.check(dashboard)
        self.assertEqual(len(problems), 2, problems)


if __name__ == "__main__":
    unittest.main()
