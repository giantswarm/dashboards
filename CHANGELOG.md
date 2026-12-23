# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Link the per-node panels of the "Nodes Overview" dashboard and the Node column of the "Cluster Overview" table to the "Kubernetes / Compute Resources / Node (Pods)" dashboard, passing the datasource, cluster, node and time range.

### Changed

- Tag the dashboards of the dissolved teams Cabbage, Honey Badger, Phoenix, Rocket and Tenet with `owner:team-octopus`, and the ones for cluster-autoscaler, Karpenter, net-exporter, network latency, k6 test results, etcd resource counts and the API audit with `owner:team-moose`. The old owner tags no longer pass the dashboard validation.
- Set the `io.giantswarm.application.team` annotation of the `app_platform`, `cloud`, `kubernetes` and `networking` sub-charts to `octopus`.

## [4.37.1] - 2026-12-17

### Added

- Add README instructions to change a dashboard that Grafana shows as managed by the observability-operator.

### Fixed

- Fix the "Kubernetes / Kube Proxy" dashboard: show the kube-proxy metrics of EKS clusters, apply the cluster and instance filters to every panel, show the 99th percentile latency of POST and GET requests to the Kubernetes API, and list only the kube-proxy pods of the selected clusters in the instance filter.

## [4.37.0] - 2026-12-10

### Changed

- Tag the dashboards Team Atlas owned with `owner:team-moose`, as Team Moose took over Team Atlas's work. The `owner:team-atlas` tag no longer passes the dashboard validation.
- Set the `io.giantswarm.application.team` annotation of the `dashboards` chart and its `observability` sub-chart to `moose`.

### Fixed

- Make the dashboard validation accept only exact team names in `owner:` tags, so `owner:moose` or `owner:team-moo` no longer pass, name the invalid teams in quotes in the error, and stop with a clear error when no team files are found.
- Report a dashboard validation that fails before it can list problems on the pull request, instead of removing the checks comment as if everything passed.

## [4.36.1] - 2026-12-09

### Added

- Show ServiceMonitors without a scrape pool and scrape pools without targets in the Alloy Metrics Targets dashboard.
- Show a summary of missing and down targets at the top of the Alloy Metrics Targets dashboard.

### Fixed

- Import the dashboards into Grafana when this chart is a subchart of a chart with its own `labels.common` template, such as the Observability Platform chart.
- Show the cluster and the number of targets up for every job in the Targets status table of the Alloy Metrics Targets dashboard.
- SLOs / Reporting dashboard: draw the uptime charts from the SLOs' recorded 30-day error ratio so they no longer time out on large installations, compute the uptime tiles over the selected time range, show four decimals instead of rounding to 100.00%, and name the Kubernetes API Server series correctly.

## [4.36.0] - 2026-12-02

### Fixed

- Show data on public dashboards when metrics carry no `cluster_id` or `installation` label, as on the Standalone Observability Platform.

### Changed

- Envoy Gateway control plane dashboard: drop the `watchable_depth` panel and build the variables from `watchable_subscribe_total`, as the metric was removed in Envoy Gateway v1.10.
- Update actions/create-github-app-token to v3.4.0 (giantswarm/dashboards#1051)

## [4.35.0] - 2026-11-17

### Added

- Add `<capability>.enabled` values to toggle each dashboard capability.
- Add `global.organizations.include` and `global.organizationMap` values to filter and rename dashboard organizations.

### Fixed

- Loki dashboards: fix distributed mode compatibility.

## [4.34.0] - 2026-11-04

### Changed

- `Kubernetes` and `AWS cluster info` dashboards: CPU and network rate panels now use `$__rate_interval` instead of a fixed 3m window, so they stay smooth whatever the cAdvisor scrape interval.

### Fixed

- `validate-dashboards` reads the team list from giantswarm/github with a read-only token of the heraldbot App instead of architectbot's expired `ISSUE_AUTOMATION` token, and runs on changes to its own workflow file (the path filter missed the leading dot).
- Fix Grafana Cloud dashboard backup scripts failing with newer curl versions.

### Removed

- Remove Kong dashboards.

## [4.33.0] - 2026-10-22

### Added

- Add `SBOM Advisories` dashboard to the Giant Swarm Security organization: images still failing an sbom-advisory-operator advisory (eMudhra CA compromise by default), grouped by the fix.

## [4.32.0] - 2026-10-13

### Added

- Add `AWS NLB Metrics` dashboard to the Envoy Gateway folder.
- Add `Log export` dashboard to the Observability folder.

## [4.31.0] - 2026-09-23

### Removed

- Remove the `agent_platform` sub-chart and its `LLM usage` dashboard.

## [4.30.0] - 2026-09-09

### Added

- Add an `agent_platform` sub-chart (Team Bumblebee) and its first dashboard,
  `Giant Swarm / Agent Platform / LLM usage`: tokens, estimated cost and
  latency for every model call that goes through the Agent Platform's
  agentgateway LLM listener, broken down by agent, agent namespace and model.
  It reads the GenAI metrics the agentgateway data plane emits. Empty until an
  installation enables `llmRouting` in the Agent Platform values and points its
  agents at the listener.
- Add a `Cost accounting` row to the `LLM usage` dashboard, for attributing
  spend rather than watching it: totals for the selected time range, cost per
  bucket stacked by agent and by model over a selectable `Cost bucket` period,
  and per-model and per-agent-and-model tables with column totals.

### Changed

- Move the private Falco dashboard to the new `Giant Swarm Security`
  organization and rename it to `Anomaly Detection`, to include other data sources.

### Removed

- Drop the `Security: Falco Dashboard` and `Falco public dashboard` boards, so
  no Falco dashboards remain outside the `Giant Swarm Security` organization.

## [4.29.1] - 2026-08-06

### Added

- Add a nav bar between the four Envoy Gateway dashboards, like the Cilium ones
  have.

### Changed

- Give `Envoy Gateway | Clusters` a readable uid. Links to its old random uid
  stop resolving.
- Rename the cluster variable on `Cilium Agent logs` to `cluster_id`, matching
  the other Cilium dashboards so the selection carries across links.
- Rename `workload_cluster` to `cluster_id` on the Envoy Gateway dashboards, so
  the selection carries when moving between them. On `Clusters` its label is
  `K8s Cluster`, to tell it apart from the Envoy cluster selector.
- Hide the datasource selector on the Cilium and Envoy Gateway dashboards and
  point it at the default datasource, instead of the exported uids that only
  resolved in the Grafana a board came from.

### Removed

- Drop the `Cluster` selector from `Envoy Gateway | Clusters`. Every panel also
  matched on the namespace, resource and rule selectors, which compose the same
  Envoy cluster name.

### Fixed

- Give `Cilium | Agent` its own uid instead of reusing the retired Cilium
  metrics dashboard's, which kept it from being created.
- Give `Envoy Gateway | Control Plane` its own uid instead of reusing the
  retired Global dashboard's, which kept it from being created.

## [4.29.0] - 2026-08-05

### Added

- Add the `Envoy Gateway | Overview` dashboard: a lean single-pane health view
  (traffic, latency, error rate, saturation) that avoids duplicating the detail
  boards.
- Add a downstream request-latency heatmap to `Envoy Gateway | Clusters`.
- Add an Envoy Gateway controller logs panel to the Control Plane dashboard.

- Publish the `Flux Logs` dashboard to `Shared Org / GitOps`. It covers the Flux
  controllers on the management cluster; workload-cluster Flux logs are not
  ingested yet, because the `flux-system` namespace there has no tenant
  assignment and Alloy drops untenanted pod logs.
- Add `scripts/update-flux-dashboards.sh` (`make update-flux-dashboards`), which
  syncs the Flux dashboards from
  [fluxcd/flux2-monitoring-example](https://github.com/fluxcd/flux2-monitoring-example)
  and re-applies our patches. It runs in the monthly dashboard-update workflow
  and fails loudly if a patch stops applying.
- Add `Organization` and `Cluster` selectors to both Flux dashboards. They are
  deployed to the management cluster's Grafana, whose Mimir holds metrics for
  every workload cluster, so until now every panel aggregated across a
  customer's whole fleet.
- Replace the Cilium dashboards with a set of four: `Cilium | Overview` for
  triage, `Cilium | Agent`, `Cilium | Datapath & Policy` and `Cilium | Operator`.
  Rows load collapsed and the per-agent panels use `topk`, so the entry point is
  no longer a 355 kB dashboard that fires 75 queries at once.
- Add `Cilium | Operator`. The cilium-operator PodMonitor has always been
  enabled, but none of its metrics were graphed: identity garbage collection,
  workqueues, unmanaged pods and LB-IPAM.

### Changed

- Consolidate the Envoy / Gateway API dashboards down to four: `Overview`,
  `Clusters`, `Access Logs` and `Control Plane`. The `Control Plane` board
  (formerly `Global`) absorbs the config push status panels, and `Logs` is
  renamed to `Access Logs`.
- Synced Flux dashboards from [fluxcd/flux2-monitoring-example@7ab65dc](https://github.com/fluxcd/flux2-monitoring-example/tree/7ab65dc8b90f7a6751d88f18bbb4e1bee33bf334/monitoring/configs/dashboards).
- Anchor the `etcd-health` dashboard cluster selector to `etcd_server_id` instead of `up`, so clusters with a managed control plane (aks, eks) no longer appear as empty options.

### Removed

- Remove the redundant `Envoy Gateway | Proxy Global` and
  `Envoy Gateway | Configuration` dashboards, folded into the boards above.

### Fixed

- Fix the `Flux Cluster Stats` dashboard, which showed no data at all: every
  panel queried `gotk_reconcile_condition`, a metric the Flux controllers no
  longer expose. It now uses `gotk_resource_info`, the same metric our Flux
  alerting rules use, and gains upstream's `Suspended Objects` panel.
- De-duplicate `gotk_resource_info` on the `Flux Cluster Stats` dashboard. On
  management clusters both `flux-ksm` and `kube-state-metrics` export identical
  series, so the resource counts read exactly double.
- Scope the `Flux Control Plane` dashboard to the Flux namespace. Its
  `controller_runtime_*` panels matched any operator exposing the same
  `controller` label values (for example `controller="helmrelease"` is also
  emitted by `dex-operator` and `team-stamper`).
- Widen the `Flux Control Plane` range windows from `[1m]` to
  `[$__rate_interval]`. With our 60s scrape interval a one-minute window cannot
  hold two samples, so the reconciliation and API-request panels were empty. The
  `ops/min` panels use `rate(...) * 60` so they stay per-minute rather than
  reporting the count over the whole (range-dependent) window.
- Point the `Flux Cluster Stats` targets at the `$datasource` variable. Seven of
  them were pinned to a `prometheus` datasource uid that does not exist here,
  and the target-level datasource overrides the panel.
- Restrict the `Flux namespace` selector on `Flux Control Plane` to the Flux
  controller pods. It was derived from a generic controller-runtime metric, so on
  a management cluster it also offered `external-secrets`, `giantswarm` and
  `kube-system`, and the dashboard could open on another operator's data.
- Fix the worker count expression on the `Nodes Overview` dashboard.
- Fix the monthly dashboard-update workflow, which called a `make update-mixin`
  target that no longer exists (it was renamed to `update-all-mixin`), so the
  automation failed instead of opening a PR.

### Removed

- Remove the `Cilium Metrics` and `Cilium performance` dashboards, replaced by
  the set above. 16 of their panels queried metrics Cilium no longer exposes
  (the kvstore and BPF syscall sections, the L7 proxy counters and the policy
  trigger panels), and `Cilium performance` duplicated the Overview.

## [4.28.0] - 2026-07-01

### Changed

- Update Kafka dashboards to reload variable on time range changes and use shared crosshair.

## [4.27.0] - 2026-07-01

### Added

- Add new Audit Volume dashboard to observe size of audit logs by cluster.

## [4.26.0] - 2026-06-25

### Added

- Add CODEOWNERS for each team sub chart

### Changed

- Rename team sub-charts to the capability they represent (`team_atlas` → `observability`, `team_tenet` → `kubernetes`, `team_phoenix` → `cloud`, `team_shield` → `security`, `team_cabbage` → `networking`, `team_honeybadger` → `app_platform`)

## [4.25.1] - 2026-06-23

### Added

- Add Teleport dashboard for Teleport (on EKS), deployed only when `provider.kind` is `teleport`.

## [4.25.0] - 2026-06-22

### Added

- Add CI checks to validate dashboards supported version (v1 or v2)
- Add CI checks to validate dashboards have an "owner" tag
- Make Observability dashboards public
- Move Observability related dashboards under Observability folder

### Changed

- Update Cluster Overview dashboard with organization selector
- Update generated configmap names to use the same pattern
- Rename Cloud folder to Cloud Provider
- Improved dashboard validation scripts
- Replace "Shared Org/Kubernetes" dashboards copy with a symlink
- Move dashboards from public_dashboards to their respective team under the "Shared Org" organization folder
- Move dashboards from private_dashboards to their respective team under the "Giant Swarm" organization folder
  - Replace "Giant Swarm/Kubernetes" with "Giant Swarm/Kubernetes-dev" folder
- Fixed `owner` tag for all dashboards
- Add Envoy Logs dashboard to Team Cabbage

### Fixed

- Fixed Alloy Metrics Targets datasource
- Fixed broken `folder` annotation for organization-root dashboards

## [4.24.0] - 2026-06-04

### Added

- feat: Add Kubernetes mixins dashboard to the public Shared Org (#900)

## [4.23.0] - 2026-05-26

### Added

- Add `K6 Tests Results` dashboard to the `Shared Org` Grafana organization.

## [4.22.0] - 2026-05-19

### Added

- Add Strimzi Kafka operator dashboards to the `Shared Org` Grafana organization under the `Kafka` folder

## [4.21.3] - 2026-04-27

### Added

- Add `envoy-vs-nginx-loadtesting` and `envoy-vs-kong-loadtesting` dashboards to public org, split from the former `envoy-gateway-loadtesting` private dashboard

### Fixed

- Fix metric comparability in `envoy-vs-nginx-loadtesting`: align downstream RPS (rate/aggregation), success rate window ([2m]→[5m]), and replace wrong Nginx upstream RPS metric; fix Nginx downstream latency unit (seconds→ms)
- Fix metric comparability in `envoy-vs-kong-loadtesting`: align downstream RPS (rate/aggregation), fix success rate regex to correctly exclude 4xx/5xx codes

## [4.21.2] - 2026-04-22

### Fixed

- Removed hardcoded label in one of `envoy-gateway-loadtesting` dashboard's graph.

## [4.21.1] - 2026-04-20

### Changed

- Update `envoy-gateway-loadtesting` dashboard with added kong graphs

## [4.21.0] - 2026-04-08

### Added

- Add `envoy-gateway-loadtesting` dashboard

### Changed

- Reorganize Grafana Cloud directories: `dashboards/` → `grafana-cloud/sources/`, `grafana-cloud/` → `grafana-cloud/backup/`, GC API scripts → `grafana-cloud/scripts/`
- Update backup workflow and README to reflect new paths

## [4.20.0] - 2026-04-07

### Added

- Add monthly GitHub Actions workflow to auto-update Tempo, Mimir, Loki, and Alloy mixin dashboards
- Add Monitoring Landscape / Customer Audit dashboard to audit monitoring tools across workload clusters and compare resource consumption with the GiantSwarm observability platform

### Changed

- Move Tempo dashboards from `private_dashboards_mz` to `team_atlas` under `Giant Swarm/Observability/Tempo`
- Move Loki dashboards from `private_dashboards_al` to `team_atlas` under `Giant Swarm/Observability/Loki`
- Refresh Loki dashboards from latest upstream mixin
- Move Mimir dashboards from `private_dashboards_mz` to `team_atlas` under `Giant Swarm/Observability/Mimir`
- Refresh Mimir mixin dashboards from upstream `mimir-2.17.6`
- Move Alloy dashboards from `private_dashboards_al` to `team_atlas` under `Giant Swarm/Observability/Alloy`
- Refresh Alloy mixin dashboards from upstream `v1.15.0`
  - Adds `alloy-loki` and `alloy-otel-engine-overview` dashboards

## [4.19.0] - 2026-03-31

### Changed

- Updated Tempo dashboards to mixins v2.10
- bugfixes in Tempo operational dashboard
- Update Network Traffic Analysis Overview dashboard
  - Replace average network traffic gauges with total data transfer bar chart
  - Add a time period selector for data transfer periods
  - Make total visible in all panels
  - Remove datasource variable
  - Simplify traffic rate queries

### Removed

- Remove the `object-storage-operator`

## [4.18.0] - 2026-03-03

### Fixed

- Fix memory usage calculation in `nodes-overview` and `cluster-overview` dashboards by using `node_memory_MemAvailable_bytes` instead of `node_memory_MemFree_bytes`, which incorrectly excluded cached/buffered memory from free memory

### Changed

- Update DNS dashboard
  - Add new node and pod filters
  - Update variables description and query to use coredns_build_info as label source
  - Remove cache prefetch panel since the metric is gone
  - Fix DNS dashboard log panels
- `Kube-Builder Operators` dashboard: add a logs datasource selector

## [4.17.0] - 2026-02-23

### Added

- Add missing `team-atlas` labels

### Changed

- Rename `team-turtles` to `team-tenet`

## [4.16.1] - 2026-02-13

### Fixed

- fix configmap names overlap between public and private dashboards

## [4.16.0] - 2026-02-13

### Added

- memcached dashboard (private)

## [4.15.1] - 2026-02-12

### Changed

- Use `Chart.AppVersion` instead of `Chart.Version` for Kubernetes labels to support Flux OCI automatic upgrades.
- Update team annotation to OpenContainers format (`io.giantswarm.application.team`).

## [4.15.0] - 2026-02-05

### Changed

- Update Network Traffic Analysis dashboards
  - Set variables to refresh on time window change
  - Change queries to user avg_over_time to have a smoothened graph over longer time ranges
  - Sort by Mean rather than Last in graps to match what's shown on the tables
  - Use 7 days as default time window on overview dashboard
  - Add Mean column next to Last on graphs
  - Add cluster variable description

## [4.14.0] - 2026-02-05

### Changed

- Bump kube-mixins to 1.4.1

### Removed

- Remove the unused home dashboard

## [4.13.0] - 2026-02-02

### Added

- Add Network Traffic Analysis Overview dashboard

### Changed

- Improve Network Traffic Analysis Dashboard Performance
  - [performance] Re-use panel queries, which gladly reduces the number of queries made to the backend, and ease maintenance
  - [performance] Change Pie Charts query types from range to instant
  - [performance] Set maximum datapoints to 500 and minimal interval to 2mn
  - [ux] Change destination pie charts to only show top 10 destinations
  - [ux] Change the top list panels to use pagination rather than only showing top 10 elements
  - [ux] Change bottom graphs to use stacked lines and added list of values + total count
  - [ux] Remove the per-namespace section which was merely a duplicate of the top one with additional namespace filter. All panels now have a namespace filter which default to all namespace, therefore keeping the old behavior of the top panels and also allowing behavior of the bottom ones at the same time.
  - [ux] Add links between both Network Traffic Analysis dashboards
  - [ux] Add `Include non-namespaced` toggle to filter/include non-namespaced network traffic
  - [ux] Improve documentation panel
  - [ux] Add annotations for CiliumNetworkPolicies events
  - [ux] Change Legend set to "unknown" when no value is found
  - [ux] Show percentage and all values in tooltip on destination panels
  - [maintenance] Move subnets regex to a constant
- NGINX Ingress controller dashboard: reworked variables
  - removed `app` selector
  - removed `namespace` selector
  - added `ingress namespace` selector

### Removed

- Remove `logging-operator` related data as it is now deprecated.

## [4.12.0] - 2026-01-20

### Added

- Add "Envoy Gateway | Configuration" dashboard.

## [4.11.1] - 2026-01-19

### Fixed

- Made node utilization dashboard work again with all nodes
- Network Traffic Analysis dashboard: consider 100.64.0.0/16 private

## [4.11.0] - 2026-01-05

### Changed

- Add cluster_id to Envoy Gateway dashboards

## [4.10.0] - 2026-01-05

### Added

- Add Alloy Metrics Targets dashboard
- Add beyla-based Network Traffic Analysis

### Changed

- Update Envoy Gateway dashboards and make them public.

### Removed

- Remove the `alertmanager-overview` dashboard in favor of the better `Mimir / Alertmanager` dashboard
- Clean up alertmanager-mixin auto-update scripts
- Remove dashboards about deprecated components (Prometheus, Promxy, Prometheus-agent, Promtail)

## [4.9.1] - 2025-10-07

### Changed

- Improve Unschedulable pods dashboard: better count

## [4.9.0] - 2025-10-06

### Added

- Add Tempo mixin dashboards.
- Loki and Mimir ressource efficiency dashboards.
- Unschedulable pods dashboard.

### Fixed

- Updates in `servicemonitor overview` to comply with alloy.

## [4.8.2] - 2025-09-17

### Fixed

- Fixed `cluster` variable filter for Falco private dashboard.

## [4.8.1] - 2025-09-17

### Added

- Add Falco dashboards.

## [4.8.0] - 2025-09-11

### Changed

- Switch aws dashboards to be deployed in CAPA, plus some cleanup of unused dashboards.

## [4.7.1] - 2025-08-28

### Fixed

- "storage lock" graph was displaying wrong data in the zot dashboard

## [4.7.0] - 2025-08-26

### Added

- Add dashboard "Deprecated container registries in use"

## [4.6.0] - 2025-08-25

### Added

- Grafana Cloud Dashboard Backup Workflow
- Update Cilium Agent logs dashboard and show cluster info
- Mimir Rate Control dashboard
- Mimir cardinality management dashboards

### Changed

- Add failed netpols panel to Cilium Agent logs dashboard

## [4.5.0] - 2025-05-07

### Added

- Add Konfigure Operator dashboard

## [4.4.3] - 2025-04-29

### Fixed

- dns dashboard: fixed logs row

## [4.4.2] - 2025-04-28

### Changed

- Cluster Overview dashboard: improve alerts links

## [4.4.1] - 2025-04-28

### Changed

- alerts timeline dashboard:
  - fix silences count
  - add links to silences, alerts, notifications
  - fix consistency between alerts timeline and alerts list
  - update title
- alertmanager overview update to mimir alertmanager

## [4.4.0] - 2025-03-24

### Added

- Add Cilium Agent logs dashboard.

## [4.3.1] - 2025-03-20

### Fixed

- Mimir Continuous Tests: fix datasource selector

## [4.3.0] - 2025-03-12

### Added

- Add **Observability Resource Usage** dashboard
- Add **Backstage** dashboard

## [4.2.0] - 2025-03-05

### Added

- Add Envoy Gateway dashboards

## [4.1.0] - 2025-02-25

### Added

- Add Loki log volume dashboard

### Changed

- Update the home dashboard
  - Change Alerts link to point to Alerting > Active notifications
  - Add grafana organization link
  - Add new data ingestion link
  - Replace Node overview with Cluster overview dashboard
  - Fix broken Custom dashboards link

### Fixed

- Fix Cluster overview dashboard to consistently open links in new tabs.

## [4.0.0] - 2025-02-13

### Changed

- Update Cilium Performance BPF map pressure panel datasource.
- Dashboard labels for observability-operator provisioning.

## [3.30.0] - 2025-02-05

### Changed

- Add team label to karpenter dashboard.
- Add grafana organization label to public dashboards

### Removed

- Remove `CAPI Overview` dashboard.

## [3.29.1] - 2025-01-22

### Fixed

- Fix datasource for the new `Cluster Overview` dashboard.

## [3.29.0] - 2025-01-22

### Changed

- Update DNS dashboard to include memory requests.
- Added `Cluster Overview`dashboard.

### Fixed

- fix alloy mixins generation
- fix alloy mixins
- fix Alloy / Logs Overview dashboard.

## [3.28.0] - 2025-01-13

### Added

- Add `Promtail overview` dashboard.

### Changed

- Updated DNS dashboard and show memory usage using cAdvisor metrics.

## [3.27.0] - 2025-01-10

### Changed

- Fixed nodes overview dashboard to avoid master duplicating numbers.
- Add observability organization label to GS private dashboards.

## [3.26.1] - 2024-11-12

### Added

- Add `Mimir / Continuous test` dashboard.

### Fixed

- Fixed "Management cluster Overview" dashboard

## [3.26.0] - 2024-10-30

### Changed

- Resync alloy, loki and mimir mixins from upstream.

## [3.25.0] - 2024-10-14

### Added

- Added "Loki - Slow Queries" dashboard

### Changed

- Change ownership from BigMac to Shield

## [3.24.0] - 2024-09-23

### Changed

- Updated alertmanager dashboard to show related logs
- Add loki mixins dashboards update script.
- Update mimir mixins dashboards via script.

### Fixed

- Fix Alloy mixins tags.

## [3.23.0] - 2024-08-22

### Added

- Added Alloy mixin dashboards
- Added Makefile.custom.mk to group scripts usage
  - Added `make update-mixin` to update mixin dasbhboards
  - Added `make lint-dashboards` to dashboards linting
  - Added `make install-tools` to install required tools
- Added `scripts/update-alloy-mixin.sh` to update the Alloy mixin dashboards
- Added `update-alertmanager-mixin` and `update-kubernetes-mixin` Makefile targets

### Changed

- Updated all dashboars using `decbytes` unit to use `bytes` (IEC units) instead.

### Fixed

- Fix dashboards destination path in `update-monitoring-mixin-dashboards.sh` script

## [3.22.0] - 2024-08-01

### Added

- mimir query stats dashboard

### Changed

- Fixed etcd count dashboard replacing the namespace to expoted_namespace.

### Removed

- Remove Linkerd Control Plane dashboard

## [3.21.0] - 2024-07-03

### Changed

- Get rid of the `app` label in Phoenix dashboards.

## [3.20.0] - 2024-07-01

### Added

- Add "BPF map pressure" graph to "Cilium performance" dashboard.
- Add kube-builder logs in "Kube-Builder Operators" dashboard.

### Changed

- fluentbit dashboard: cluster selection

### Fixed

- Mimir Cost Estimation: fix RAM usage

### Removed

- Removed the dashboard 'Webhook Health'.

## [3.19.0] - 2024-06-13

### Changed

- Make `Certificate Details` dashboard public
- Migrate deprecated angular panels.

## [3.18.0] - 2024-06-12

### Added

- Added missing datasource to all dashboards and panels.

### Removed

- Ger rid the of useless analytics panels.

## [3.17.0] - 2024-06-07

### Added

- Add script to update all mimir dashboards from mixins.

### Changed

- Replace Cluster ID with cluster in dashboard labels.
- remotewrite: improve legends
- remotewrite: add count of agent replicas
- Reviewed labels used in turtles dashboards
- servicemonitors-overview: add info about agent pods

### Fixed

- Add missing datasource to api-security dashboard.
- Add missing datasource to api-performance dashboard and fix tags.
- Add missing datasource to `api-performance` dashboard and fix tags.
- Add missing datasource to `certificate` dashboard and fix tags.
- Lint the capi and capa aggregated-error-logs dashboards to have proper datasource variables.

### Removed

- Remove vintage azure dashboards.

## [3.16.1] - 2024-06-04

### Changed

- Get rid of the `app` label in Atlas dashboards.

## [3.16.0] - 2024-05-30

### Changed

- Move SLO reporting dashboard to be public.

### Fixed

- Add missing data source to atlas dashboards.
- Fix missing provider specific dashboards.
- Fix prometheus-cost-estimation dashboard.
- Update alertmanager-overview dashboard (angular deprecation).
- Update fluentbit dashboard (angular deprecation).
- Update operatorkit dashboard (angular deprecation).
- Update prometheus-overview dashboard (angular deprecation).
- Update prometheus-remote-write dashboard (angular deprecation).

### Removed

- Remove prometheus benchmark dashboard.
- Remove EFK dashboards.
- Removed KVM dashboards.

## [3.15.1] - 2024-05-29

### Fixed

- Fix missing ingress slo in slo reporting.

## [3.15.0] - 2024-05-23

### Added

- Add datasource variable to Prometheus dashboard

### Fixed

- Adjust panel positions to fill width and move Mimir related panel under related section

## [3.14.2] - 2024-05-20

### Changed

- ServiceMonitors Overview dashboard: add RAM usage estimation

## [3.14.1] - 2024-05-15

### Changed

- Change "Node utilization" dashboard to use allocatable over capacity, to better reflect the available
  resources of the nodes.

## [3.14.0] - 2024-05-15

### Fixed

- Fix loki and mimir mixins recording rules
- Fix atlas dashboard tags.
- Fix storage related panes on zot's dashboards
- prometheus: scraping info can now be filtered by cluster
- add some basic linting configuration so we can track down issues in dashboards.

### Added

- ServiceMonitors overview dashboard
- ServiceMonitors details dashboard

## [3.13.0] - 2024-04-24

### Changed

- Change "Worker node utilization" dashboard to "Node utilization", also allowing to analyze data for control
  plane nodes.

## [3.12.0] - 2024-04-23

### Added

- Add dashboard "Worker node utilization".

## [3.11.4] - 2024-04-17

### Changed

- Updated "In-cluster container registry (Zot)" dashboard to use metric `kubelet_volume_stats_used_bytes` for
  storage used.

## [3.11.3] - 2024-04-17

### Changed

- Move `node-problem-detector` to be aws only.

### Fixed

- Fix Grafana Cloud service-level dashboard in case we have duplicate clusrer names in different
  installations.
- Invalid datasource variable name in mimir cost estimate dashboard.

## [3.11.2] - 2024-04-16

### Fixed

- Fix `Mimir / writes resources` disk usage related graphs.

## [3.11.1] - 2024-04-16

### Changed

- Improved many details on the dashboard "In-cluster container registry (Zot)".
- Change `net-exporter` dashboard ownership from turtles to cabbage.
- Change `cluster-total.json` dashboard ownership from turtles to cabbage.
- Change `namespace-by-pod.json` dashboard ownership from turtles to cabbage.
- Change `namespace-by-workload.json` dashboard ownership from turtles to cabbage.
- Change `pod-total.json` dashboard ownership from turtles to cabbage.
- Change `workload-total.json` dashboard ownership from turtles to cabbage.
- Update "Ingress NGINX Controller Connection Distribution" dashboard file to schema version 39.
- Update "Giant Swarm / Kubernetes Persistent Volumes" dashboard file to replace old graph panels with new
  time series panels.
- Update "Security: Falco Dashboard" dashboard file to replace old graph panel with new time series panel, old
  table with new table panel.

### Fixed

- Fix `Mimir / Reads resources` Disk usage graphs.

### Removed

- Remove "Microstorage" dashboard.

## [3.11.0] - 2024-04-11

### Added

- Add a CAPA aggregated error logs dashboard.

## [3.10.4] - 2024-04-10

### Fixed

- Fixes "All Dex requests" panel showing "No data" by increasing query interval to 2m.

## [3.10.3] - 2024-04-10

### Changed

- Remove `app` and `namespace` labels from the prometheus - remotewrite's nginx graphs.

### Fixed

- Fix cpu throttling panel in prometheus dashboard

## [3.10.2] - 2024-04-10

### Fixed

- Fix and update Flux Control Plane dashboard in various ways.

### Changed

- The private Zot dashboard is updated because of a namespace change, and some minor fixes are applied.

## [3.10.1] - 2024-04-08

### Fixed

- Fix Mimir / Compactor / Overview dashboard.

## [3.10.0] - 2024-04-03

### Added

- Add private dashboard about in-cluster container image registry (Zot)

### Fixed

- Fix `Mimir / Overview resources` dashboard

## [3.9.0] - 2024-03-27

### Added

- Add dashboard for loki-canary (private for now)

### Changed

- Migrate panels from graph to timeseries in DNS dashboard.
- Add promxy cpu and memory graphs to prometheus cost dashboard.
- Add promxy cpu and memory graphs to mimir cost dashboard.

## [3.8.5] - 2024-03-26

### Added

- Add public Cilium performance dashboard.

### Fixed

- Fix all dashboards that were only supporting only role=master to now support role=~control-plane|master.
- Fix Mimir - Prometheus cost dashboard to compare over real data (not missing on data from old prometheus
  instances)

## [3.8.4] - 2024-03-11

### Added

- Add mimir overview mixins dashboard.

## [3.8.3] - 2024-03-11

### Added

- Add mimir mixins dashboard for compactor.

## [3.8.2] - 2024-03-07

### Added

- Add mimir mixins dashboard for ruler.

## [3.8.1] - 2024-03-05

### Added

- Add mimir mixins dashboards for read.

## [3.8.0] - 2024-02-29

### Added

- Add mimir mixins dashboards for write.

### Changed

- Change `managed-apps-efk-stack-app` dashboard owner to Atlas.
- Updated `k8s-resources-node` dashboard.

## [3.7.1] - 2024-02-27

### Fixed

- Fix Prometheus - Mimir Cost Comparison dashboard.
- Moved Dashboards from deprecated ludacris team to turtles team tags.
- Removed Dashboards with deprecated data sources.

## [3.7.0] - 2024-01-31

### Added

- Create `Policy Enforcement (PSS) Status` workload cluster compliance overview dashboard.
- Add first draft of the SLA reporting dashboard.

### Fixed

- Fix query in API server dashboard for CAPI clusters

## [3.6.2] - 2024-01-18

### Fixed

- Fix name and query for API server dashboard

## [3.6.1] - 2024-01-18

### Changed

- Fixed API server dashboard and made it public

## [3.6.0] - 2024-01-15

### Added

- Kube-Builder operators dashboard
- Add Linkerd Control Plane dashboard

### Changed

- Better description and small spacing fixes in etcd-backup dashboard

## [3.5.0] - 2023-11-24

### Changed

- Loki Operational dashboard improvements:
  - Added a `Backend Path` panel
  - Added `disk usage` to Write and Backend path panel
  - Added `total pods` to Write, Read and Backend panels

### Fixed

- Loki cost estimation: update legends to name tenants

## [3.4.2] - 2023-11-21

### Changed

- Add three stat panels to "Container images from docker.io" dashboard

## [3.4.1] - 2023-11-20

### Fixed

- Fix queries in "Container images from docker.io" dashboard to use the `image_spec` label instead of `image`.

## [3.4.0] - 2023-11-20

### Added

- Public dashboard: Container images from docker.io

## [3.3.0] - 2023-11-09

### Added

- Add Nginx admission controller dashboard.
- Add Node Problem Detector dashboard.

## [3.2.4] - 2023-11-06

### Added

- Add KEDA dashboard.

## [3.2.3] - 2023-10-26

### Fixed

- Fix `Kubernetes Events & Resources Count` dashboard.

## [3.2.2] - 2023-10-20

### Changed

- Added rate limit graphs to cilium

## [3.2.1] - 2023-10-19

### Fixed

- Fixed nginx panel in remote-writes dashboard

## [3.2.0] - 2023-10-19

### Changed

- Prometheus remote-writes: add nginx stats

## [3.1.0] - 2023-10-13

### Changed

- prometheus remote-writes: filter on URL

## [3.0.0] - 2023-10-11

### Changed

- Update Loki Cost Estimation dashboard.
- [BREAKING] Split the chart in sub-chart to get around chart size limitation - all values are moved to a
  `global` section.

## [2.47.0] - 2023-10-11

### Changed

- Update Loki Cost Estimation dashboard.

## [2.46.0] - 2023-10-09

### Fixed

- Prometheus dashboard: fix node RAM

### Added

- Add custom dashboards documentation link into home panel.
- Loki dashboards from mixins

### Changed

- Cilium: migrate to Timeseries and change rate timeframe.

## [2.45.0] - 2023-09-21

### Changed

- Improve DNS logs with filtering options.

### Fixed

- Alerts dashboard: show alerts with missing fields

## [2.44.0] - 2023-09-19

### Changed

- Alerts dashboard:
  - new filters: team, severity, alertname
  - removed "inhibitions" graph as it was not reliable
  - changed visualization for alerts from graph to timeline
  - added a table listing alerts that have previously fired
  - minor changes to global stat numbers

## [2.43.0] - 2023-09-19

### Added

- Add internal links between all Prometheus Dashboards.

## [2.42.0] - 2023-08-31

### Changed

- DNS Dashboard: add logs panel for CoreDNS
- Kong Connection Distribution: Make public

## [2.41.0] - 2023-08-30

### Changed

- Prometheus dashboard: logs panel and restart logs annotation

## [2.40.0] - 2023-08-24

### Added

- Added dashboard showing AWS Load Balancer Controller errors
- Added Karpenter dashboard

## [2.39.0] - 2023-08-22

### Changed

- Align owner tags in Grafana cloud dashboards to format `owner:TEAM-NAME`.

## [2.38.0] - 2023-08-21

### Fixed

- Added promtail to cpu & memory graphs

## [2.37.0] - 2023-08-18

### Fixed

- Fixed issues from `Loki Cost Estimate` dashboard
- Fixed cluster id in `Cilium Metrics` dashboard

### Changed

- Update Kyverno health dashboard to be compatible with Kyverno 1.10.
- Add modified "Kong (official)" dashboard
- Update Kong-Connection-Distribution dashboard to work with new kong-app versions

## [2.36.0] - 2023-07-27

### Added

- Add `External DNS` dashboard.
- Add Cache panes to DNS dashboard.

## [2.35.0] - 2023-07-13

### Changed

- Dashboards: Rename `nginx-ingress-controller` to `ingress-nginx`.
  ([#331](https://github.com/giantswarm/dashboards/pull/331))
- Allow filtering by DNS zone in the `DNS` dashboard.

## [2.34.0] - 2023-07-12

### Changed

- Add MC data into DNS dashboard.

## [2.33.0] - 2023-07-11

### Changed

- Add per-node brakedown of latency in DNS dashboard.

## [2.32.1] - 2023-07-11

### Fixed

- Set correct filter in DNS Latency graph for node-local DNS cache.

## [2.32.0] - 2023-07-10

### Changed

- Improved the DNS dashboard in order to be quicker and richer, especially considering node-local DNS cache
  and coredns as separate components.

## [2.31.2] - 2023-07-10

### Fixed

- Fix broken panels in `DNS` dashboard.

## [2.31.1] - 2023-06-28

### Removed

- Remove broken managed app sli dashboard.

## [2.31.0] - 2023-06-23

### Added

- Add `CAPI Overview` dashboard.
- Add `Mimir Cost Estimate` dashboard.
- Add `Prometheus - Mimir Comparative` dashboard.
- Add `Kyverno Health` dashboard.

## [2.30.0] - 2023-06-20

### Changed

- Update team label of dashboards related to bigmac components.

## [2.29.0] - 2023-06-13

### Changed

- Update "Persistent Volume Usage" dashboard.

## [2.28.4] - 2023-06-06

### Added

- Add Helm charts to Flux cluster dashboard.
- Add `Prometheus Cost Estimate` dashboard.

### Removed

- Stop pushing to `openstack-app-collection`.

## [2.28.3] - 2023-05-04

### Fixed

- Make `Nodes Overview` dashboard work for Workload Clusters and assign to team phoenix.

### Changed

- Adjusted the ENA dashboard to have an overview of the data across time

## [2.28.2] - 2023-05-03

### Changed

- added link from prometheus to prometheus/availability dashboard
- added link from prometheus/availability to prometheus dashboard

## [2.28.1] - 2023-05-02

### Fixed

- prometheus availability over period

## [2.28.0] - 2023-04-20

### Added

- Add Loki cost estimation dashboard

### Changed

- rework of requests vs usage to use the same metrics as kube-mixins and change filtering options
- requests vs usage dashboard made public

## [2.27.0] - 2023-04-17

### Changed

- Move cilium dashboard to public dashboards.

## [2.26.0] - 2023-04-06

### Changed

- Add AWS ENA Performance
- Updated team labels for team-rocket
- Add graph in Node Overview to identify emptydir growth
- Update kube-mixins to 0.12
- Added Etcd health for monitoring the Etcd key space status
- Adjusted the K8s Api Perfomance master nodes memory dashoboard and using `node_memory_MemAvailable_bytes`
  instead of `node_memory_MemFree_bytes`

## [2.25.0] - 2023-03-24

### Added

- Prometheus availability dashboard

### Changed

- Small improvements for Prometheus dashboard

## [2.24.1] - 2023-03-09

### Changed

- Change the name of metric `ETCD Backend Quota Low Space` to `ETCD Keyspace usage`.

## [2.24.0] - 2023-03-03

### Added

- Prometheus - opsrecipe dashboard
- Prometheus Overview dashboards - from prometheus-mixins
- Add `ETCD Backend Quota Low Space` to K8s API Performance Dashboard.

### Changed

- Make main prometheus dashboard public

## [2.23.0] - 2023-02-28

### Added

- Alertmanager / Overview Dashboard

### Changed

- Monitoring Dashboard Updated

  ```
  ?? helm/dashboards/dashboards/shared/public/alertmanager-overview.json
  ```
- Prometheus dashboard improvements: available node resources, scraped metrics info and rules info.

## [2.22.0] - 2023-02-23

### Changed

- Prometheus dashboard improvements: add volume usage, add memory and cpu limits.
- README updates
- Update cimg/go Docker tag from v1.20.0 to v1.20.1
- Move prometheus-remote-write dashboard to public

## [2.21.0] - 2023-02-20

### Changed

- updates of Prometheus dashboard
- updates of Pod request vs usage dashboard

### Fixed

- Datasource for kong-config-reload dashboard

### Removed

- What is presumed to be a debug matcher from upstream

## [2.20.0] - 2023-01-18

### Added

- Add private dashboard for External Secrets.

## [2.19.3] - 2023-01-12

### Fixed

- Fix hardcoded interval in the DNS dashboard.

## [2.19.2] - 2023-01-11

### Changed

- Fix efk-stack-app dashboard

## [2.19.1] - 2023-01-10

### Changed

- Add dashboards to gcp.

## [2.19.0] - 2023-01-05

### Added

- Add official kong ingress controller dashboard rev 2 from
  https://grafana.com/grafana/dashboards/15662-kong-ingress-controller/
- TESTING guidelines

### Changed

- Added uid for some dashboards when missing (etcd, managed-apps-efk-stack-app, management-cluster-kubernetes,
  microstorage, prometheus-remote-write, workload-cluster-kubernetes)

## [2.18.0] - 2022-11-22

### Changed

- Add namespace to the Flux reconciliation duration graph.

### Added

- Add user metrics for API audit logs.
- Add private dashboard for Crossplane.

## [2.17.0] - 2022-10-20

### Added

- Add dashboard to display Cilium agents' metrics.

### Changed

- Make `API Audit` dashboard work with management clusters.
- Move nginx Ingress Controller to public dashboards

## [2.16.0] - 2022-09-12

### Added

- Add NGINX Ingress Controller Connection Distribution dashboard.
- Add Kong Connection Distribution dashboard.

## [2.15.0] - 2022-09-06

### Added

- Add new dashboard for CertificateRequests

### Changed

- Use `app` label instead of `service` label to identify metrics in `dex` dashboard.
- Add variable `app` and upgrade panel types for the "NGINX Ingress controller" dashboard.
- Metrics dashboard: replace Prometheus total memory with time series per cluster
- Metrics dashboard: change Prometheus total time series to stat panel type

## [2.14.0] - 2022-08-12

### Added

- operatorkit dashboard

### Changed

- Deprecated cert-operator dashboard, superceded by operatorkit dashboard

## [2.13.3] - 2022-07-27

### Changed

- Certificates expiration details file name

## [2.13.2] - 2022-07-27

### Added

- Certificates expiration details

## [2.13.1] - 2022-07-26

### Added

- Webhooks performance dashboard

## [2.13.0] - 2022-07-18

### Changed

- Move ownership of dashboards from Celestial and Firecracker to Phoenix.
- Set Team Shield as owner of Falco and Starboard dashboards.
- Split the "Rate of API requests" chart by instance in the "K8s API performance" private dashboard.

## [2.12.1] - 2022-06-29

### Fixed

- Fix datasource using UID.

## [2.12.0] - 2022-06-13

### Added

- Add sync mixin scripts.
- Add Organization filter to shared and AWS public dashboards.

## [2.11.2] - 2022-05-31

### Fixed

- Yet another fix for the Fairness and Priority charts in the `K8s API Performance` dashboard.

## [2.11.1] - 2022-05-30

### Fixed

- Fixed query for the Fairness and Priority charts in the `K8s API Performance` dashboard.

## [2.11.0] - 2022-05-30

### Changed

- Add Fairness and Priority charts in the `K8s API Performance` dashboard.

## [2.10.0] - 2022-05-26

### Changed

- Updated mixin dashboards

## [2.9.2] - 2022-05-26

### Added

- Add etcd response times histogram.

### Changed

- Improve `Etcd k8s events and resources` dashboard
- Fix KVM usage dashboard

## [2.9.1] - 2022-05-23

### Added

- Update `etcd-k8s-resources-count` to `etcd-k8s-events-and-resources-count`

## [2.9.0] - 2022-05-18

### Added

- Add dashboard for Fluentbit.

## [2.8.0] - 2022-05-17

### Added

- Add new dashboard 'Webhook Health'.
- Add dashboard for Fluentbit.

### Changed

- Fixes and updates to `grafana` dashboard.
- Improve `K8s API performance` dashboard.

## [2.7.0] - 2022-05-12

### Changed

- Improve `K8s API performance` dashboard.

## [2.6.0] - 2022-05-10

### Changed

- Improve `K8s API performance` dashboard.

## [2.5.0] - 2022-05-09

### Changed

- Improve `K8s API performance` dashboard.

## [2.4.2] - 2022-05-05

### Fixed

- Fix query in `K8s API performance` dashboard to make it more reliable.

## [2.4.1] - 2022-05-05

### Fixed

- Only display master nodes metrics in `K8s API performance` dashboard.

## [2.4.0] - 2022-05-04

### Added

- Add new dashboard 'K8s API performance'.

## [2.3.0] - 2022-04-28

### Changed

- Make DNS dasbhoard public.

## [2.2.0] - 2022-04-21

### Changed

- Improved DNS dashboard to visualize data about node-local DNS cache.

## [2.1.1] - 2022-04-19

### Changed

- Make `kube-proxy` dashboard UX compliant.
- Fix `ceph-cluster` dashboard datasource.

## [2.1.0] - 2022-04-05

### Changed

- Split each dashboards into specific configmaps
- Make mixin dashboard private

## [2.0.0] - 2022-04-04

### Added

- Add all dashboards from g8s-grafana.
- Add grafana sidecar annotation to all configmaps.
- Add a dashboard for `ceph cluster usage in KVM`.

## [1.11.0] - 2022-03-29

### Added

- Add a dashboard for `kube-proxy`.

## [1.10.2] - 2022-03-18

### Fixed

- Fix query in `AWS Cluster Status` dashboard.

## [1.10.1] - 2022-02-28

### Fixed

- Fix `kube_node_status_capacity_` metrics.

## [1.10.0] - 2022-02-23

### Added

- Add support for arbitrary providers instead of hardcoding dashboard settings per provider.

## [1.9.1] - 2022-01-20

### Changed

- Dex dashboard:
  - Add new panel to show requests with more details.
  - Exclude health check requests (handler `/healthz`) from the successful requests graph.

## [1.9.0] - 2022-01-13

### Added

- Add a new dashboard showing success and error responses for SSO via `dex`.

## [1.8.1] - 2021-12-02

### Fixed

- Fix metrics dashboard showing incorrect values for number of time series per installation and customer.

## [1.8.0] - 2021-12-01

### Removed

- Delete Azure Load Balancer Backend Nodes dashboard.

## [1.7.0] - 2021-11-24

### Added

- Add new dashboard to visualize API audit metrics

## [1.6.0] - 2021-11-09

### Added

- Add FluxCD dashboards.

## [1.5.1] - 2021-10-20

### Changed

- Update description and icon

## [1.5.0] - 2021-09-17

### Added

- Add AWS Cluster Status Dashboard
- Add Managed Apps dashboard.

## [1.4.0] - 2021-09-06

### Added

- Add Grafana Analytics dashboard.
- Add Azure Load Balancer Instances dashboard.

## [1.3.0] - 2021-08-18

### Added

- Added macropower-analytics-panel to public dashboards.

## [1.2.0] - 2021-08-13

### Changed

- Migrate to configuration management.
- Update `architect-orb` to v4.0.0.

## [1.1.0] - 2021-08-05

### Added

- Add KVM Resource Usage dashboard link to the home page for KVM only.
- Allow templating in dashboards.

## [1.0.5] - 2021-07-27

### Changed

- Several updates to the KVM Resource Usage dashboard:
  - Change graph (old) to Grafana 8 time series panels
  - Change graphs for CPUs and memory left from absolute numbers to percentage

## [1.0.4] - 2021-07-26

### Changed

- Moved KVM dashboard to a provider dedicated folder.

## [0.1.3] - 2021-07-23

### Added

- New dashboard to expose KVM information, helping with capacity planning and observability.

### Fixed

- Updated the link to the source repo of the Prometheus rules and alerts in the Alerts dashboard.

## [0.1.2] - 2021-06-29

### Changed

- Update the Nodes Overview dashboard to use Grafana 8 time series instead of graph panels.
- Update the Alerts dashboard to use Grafana 8 time series instead of graph panels.
- Update Home dashboard to only show release notes related to dashboards.

### Fixed

- A typo in the alerts dashboard.

## [0.1.1] - 2021-06-25

### Fixed

- Fix CI build

## [0.1.0] - 2021-06-25

### Added

- Add public grafana dashboards.

[Unreleased]: https://github.com/giantswarm/dashboards/compare/v4.37.1...HEAD
[4.37.1]: https://github.com/giantswarm/dashboards/compare/v4.37.0...v4.37.1
[4.37.0]: https://github.com/giantswarm/dashboards/compare/v4.36.1...v4.37.0
[4.36.1]: https://github.com/giantswarm/dashboards/compare/v4.36.0...v4.36.1
[4.36.0]: https://github.com/giantswarm/dashboards/compare/v4.35.0...v4.36.0
[4.35.0]: https://github.com/giantswarm/dashboards/compare/v4.34.0...v4.35.0
[4.34.0]: https://github.com/giantswarm/dashboards/compare/v4.33.0...v4.34.0
[4.33.0]: https://github.com/giantswarm/dashboards/compare/v4.32.0...v4.33.0
[4.32.0]: https://github.com/giantswarm/dashboards/compare/v4.31.0...v4.32.0
[4.31.0]: https://github.com/giantswarm/dashboards/compare/v4.31.0...v4.31.0
[4.31.0]: https://github.com/giantswarm/dashboards/compare/v4.30.0...v4.31.0
[4.30.0]: https://github.com/giantswarm/dashboards/compare/v4.29.1...v4.30.0
[4.29.1]: https://github.com/giantswarm/dashboards/compare/v4.29.0...v4.29.1
[4.29.0]: https://github.com/giantswarm/dashboards/compare/v4.28.0...v4.29.0
[4.28.0]: https://github.com/giantswarm/dashboards/compare/v4.27.0...v4.28.0
[4.27.0]: https://github.com/giantswarm/dashboards/compare/v4.26.0...v4.27.0
[4.26.0]: https://github.com/giantswarm/dashboards/compare/v4.25.1...v4.26.0
[4.25.1]: https://github.com/giantswarm/dashboards/compare/v4.25.0...v4.25.1
[4.25.0]: https://github.com/giantswarm/dashboards/compare/v4.24.0...v4.25.0
[4.24.0]: https://github.com/giantswarm/dashboards/compare/v4.23.0...v4.24.0
[4.23.0]: https://github.com/giantswarm/dashboards/compare/v4.22.0...v4.23.0
[4.22.0]: https://github.com/giantswarm/dashboards/compare/v4.21.3...v4.22.0
[4.21.3]: https://github.com/giantswarm/dashboards/compare/v4.21.2...v4.21.3
[4.21.2]: https://github.com/giantswarm/dashboards/compare/v4.21.1...v4.21.2
[4.21.1]: https://github.com/giantswarm/dashboards/compare/v4.21.0...v4.21.1
[4.21.0]: https://github.com/giantswarm/dashboards/compare/v4.20.0...v4.21.0
[4.20.0]: https://github.com/giantswarm/dashboards/compare/v4.19.0...v4.20.0
[4.19.0]: https://github.com/giantswarm/dashboards/compare/v4.18.0...v4.19.0
[4.18.0]: https://github.com/giantswarm/dashboards/compare/v4.17.0...v4.18.0
[4.17.0]: https://github.com/giantswarm/dashboards/compare/v4.16.1...v4.17.0
[4.16.1]: https://github.com/giantswarm/dashboards/compare/v4.16.0...v4.16.1
[4.16.0]: https://github.com/giantswarm/dashboards/compare/v4.15.1...v4.16.0
[4.15.1]: https://github.com/giantswarm/dashboards/compare/v4.15.0...v4.15.1
[4.15.0]: https://github.com/giantswarm/dashboards/compare/v4.14.0...v4.15.0
[4.14.0]: https://github.com/giantswarm/dashboards/compare/v4.13.0...v4.14.0
[4.13.0]: https://github.com/giantswarm/dashboards/compare/v4.12.0...v4.13.0
[4.12.0]: https://github.com/giantswarm/dashboards/compare/v4.11.1...v4.12.0
[4.11.1]: https://github.com/giantswarm/dashboards/compare/v4.11.0...v4.11.1
[4.11.0]: https://github.com/giantswarm/dashboards/compare/v4.10.0...v4.11.0
[4.10.0]: https://github.com/giantswarm/dashboards/compare/v4.9.1...v4.10.0
[4.9.1]: https://github.com/giantswarm/dashboards/compare/v4.9.0...v4.9.1
[4.9.0]: https://github.com/giantswarm/dashboards/compare/v4.8.2...v4.9.0
[4.8.2]: https://github.com/giantswarm/dashboards/compare/v4.8.1...v4.8.2
[4.8.1]: https://github.com/giantswarm/dashboards/compare/v4.8.0...v4.8.1
[4.8.0]: https://github.com/giantswarm/dashboards/compare/v4.7.1...v4.8.0
[4.7.1]: https://github.com/giantswarm/dashboards/compare/v4.7.0...v4.7.1
[4.7.0]: https://github.com/giantswarm/dashboards/compare/v4.6.0...v4.7.0
[4.6.0]: https://github.com/giantswarm/dashboards/compare/v4.5.0...v4.6.0
[4.5.0]: https://github.com/giantswarm/dashboards/compare/v4.4.3...v4.5.0
[4.4.3]: https://github.com/giantswarm/dashboards/compare/v4.4.2...v4.4.3
[4.4.2]: https://github.com/giantswarm/dashboards/compare/v4.4.1...v4.4.2
[4.4.1]: https://github.com/giantswarm/dashboards/compare/v4.4.0...v4.4.1
[4.4.0]: https://github.com/giantswarm/dashboards/compare/v4.3.1...v4.4.0
[4.3.1]: https://github.com/giantswarm/dashboards/compare/v4.3.0...v4.3.1
[4.3.0]: https://github.com/giantswarm/dashboards/compare/v4.2.0...v4.3.0
[4.2.0]: https://github.com/giantswarm/dashboards/compare/v4.1.0...v4.2.0
[4.1.0]: https://github.com/giantswarm/dashboards/compare/v4.0.0...v4.1.0
[4.0.0]: https://github.com/giantswarm/dashboards/compare/v3.30.0...v4.0.0
[3.30.0]: https://github.com/giantswarm/dashboards/compare/v3.29.1...v3.30.0
[3.29.1]: https://github.com/giantswarm/dashboards/compare/v3.29.0...v3.29.1
[3.29.0]: https://github.com/giantswarm/dashboards/compare/v3.28.0...v3.29.0
[3.28.0]: https://github.com/giantswarm/dashboards/compare/v3.27.0...v3.28.0
[3.27.0]: https://github.com/giantswarm/dashboards/compare/v3.26.1...v3.27.0
[3.26.1]: https://github.com/giantswarm/dashboards/compare/v3.26.0...v3.26.1
[3.26.0]: https://github.com/giantswarm/dashboards/compare/v3.25.0...v3.26.0
[3.25.0]: https://github.com/giantswarm/dashboards/compare/v3.24.0...v3.25.0
[3.24.0]: https://github.com/giantswarm/dashboards/compare/v3.23.0...v3.24.0
[3.23.0]: https://github.com/giantswarm/dashboards/compare/v3.22.0...v3.23.0
[3.22.0]: https://github.com/giantswarm/dashboards/compare/v3.21.0...v3.22.0
[3.21.0]: https://github.com/giantswarm/dashboards/compare/v3.20.0...v3.21.0
[3.20.0]: https://github.com/giantswarm/dashboards/compare/v3.19.0...v3.20.0
[3.19.0]: https://github.com/giantswarm/dashboards/compare/v3.18.0...v3.19.0
[3.18.0]: https://github.com/giantswarm/dashboards/compare/v3.17.0...v3.18.0
[3.17.0]: https://github.com/giantswarm/dashboards/compare/v3.16.1...v3.17.0
[3.16.1]: https://github.com/giantswarm/dashboards/compare/v3.16.0...v3.16.1
[3.16.0]: https://github.com/giantswarm/dashboards/compare/v3.15.1...v3.16.0
[3.15.1]: https://github.com/giantswarm/dashboards/compare/v3.15.0...v3.15.1
[3.15.0]: https://github.com/giantswarm/dashboards/compare/v3.14.2...v3.15.0
[3.14.2]: https://github.com/giantswarm/dashboards/compare/v3.14.1...v3.14.2
[3.14.1]: https://github.com/giantswarm/dashboards/compare/v3.14.0...v3.14.1
[3.14.0]: https://github.com/giantswarm/dashboards/compare/v3.13.0...v3.14.0
[3.13.0]: https://github.com/giantswarm/dashboards/compare/v3.12.0...v3.13.0
[3.12.0]: https://github.com/giantswarm/dashboards/compare/v3.11.4...v3.12.0
[3.11.4]: https://github.com/giantswarm/dashboards/compare/v3.11.3...v3.11.4
[3.11.3]: https://github.com/giantswarm/dashboards/compare/v3.11.2...v3.11.3
[3.11.2]: https://github.com/giantswarm/dashboards/compare/v3.11.1...v3.11.2
[3.11.1]: https://github.com/giantswarm/dashboards/compare/v3.11.0...v3.11.1
[3.11.0]: https://github.com/giantswarm/dashboards/compare/v3.10.4...v3.11.0
[3.10.4]: https://github.com/giantswarm/dashboards/compare/v3.10.3...v3.10.4
[3.10.3]: https://github.com/giantswarm/dashboards/compare/v3.10.2...v3.10.3
[3.10.2]: https://github.com/giantswarm/dashboards/compare/v3.10.1...v3.10.2
[3.10.1]: https://github.com/giantswarm/dashboards/compare/v3.10.0...v3.10.1
[3.10.0]: https://github.com/giantswarm/dashboards/compare/v3.9.0...v3.10.0
[3.9.0]: https://github.com/giantswarm/dashboards/compare/v3.8.5...v3.9.0
[3.8.5]: https://github.com/giantswarm/dashboards/compare/v3.8.4...v3.8.5
[3.8.4]: https://github.com/giantswarm/dashboards/compare/v3.8.3...v3.8.4
[3.8.3]: https://github.com/giantswarm/dashboards/compare/v3.8.2...v3.8.3
[3.8.2]: https://github.com/giantswarm/dashboards/compare/v3.8.1...v3.8.2
[3.8.1]: https://github.com/giantswarm/dashboards/compare/v3.8.0...v3.8.1
[3.8.0]: https://github.com/giantswarm/dashboards/compare/v3.7.1...v3.8.0
[3.7.1]: https://github.com/giantswarm/dashboards/compare/v3.7.0...v3.7.1
[3.7.0]: https://github.com/giantswarm/dashboards/compare/v3.6.2...v3.7.0
[3.6.2]: https://github.com/giantswarm/dashboards/compare/v3.6.1...v3.6.2
[3.6.1]: https://github.com/giantswarm/dashboards/compare/v3.6.0...v3.6.1
[3.6.0]: https://github.com/giantswarm/dashboards/compare/v3.5.0...v3.6.0
[3.5.0]: https://github.com/giantswarm/dashboards/compare/v3.4.2...v3.5.0
[3.4.2]: https://github.com/giantswarm/dashboards/compare/v3.4.1...v3.4.2
[3.4.1]: https://github.com/giantswarm/dashboards/compare/v3.4.0...v3.4.1
[3.4.0]: https://github.com/giantswarm/dashboards/compare/v3.3.0...v3.4.0
[3.3.0]: https://github.com/giantswarm/dashboards/compare/v3.2.4...v3.3.0
[3.2.4]: https://github.com/giantswarm/dashboards/compare/v3.2.3...v3.2.4
[3.2.3]: https://github.com/giantswarm/dashboards/compare/v3.2.2...v3.2.3
[3.2.2]: https://github.com/giantswarm/dashboards/compare/v3.2.1...v3.2.2
[3.2.1]: https://github.com/giantswarm/dashboards/compare/v3.2.0...v3.2.1
[3.2.0]: https://github.com/giantswarm/dashboards/compare/v3.1.0...v3.2.0
[3.1.0]: https://github.com/giantswarm/dashboards/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/giantswarm/dashboards/compare/v2.47.0...v3.0.0
[2.47.0]: https://github.com/giantswarm/dashboards/compare/v2.46.0...v2.47.0
[2.46.0]: https://github.com/giantswarm/dashboards/compare/v2.45.0...v2.46.0
[2.45.0]: https://github.com/giantswarm/dashboards/compare/v2.44.0...v2.45.0
[2.44.0]: https://github.com/giantswarm/dashboards/compare/v2.43.0...v2.44.0
[2.43.0]: https://github.com/giantswarm/dashboards/compare/v2.42.0...v2.43.0
[2.42.0]: https://github.com/giantswarm/dashboards/compare/v2.41.0...v2.42.0
[2.41.0]: https://github.com/giantswarm/dashboards/compare/v2.40.0...v2.41.0
[2.40.0]: https://github.com/giantswarm/dashboards/compare/v2.39.0...v2.40.0
[2.39.0]: https://github.com/giantswarm/dashboards/compare/v2.38.0...v2.39.0
[2.38.0]: https://github.com/giantswarm/dashboards/compare/v2.37.0...v2.38.0
[2.37.0]: https://github.com/giantswarm/dashboards/compare/v2.36.0...v2.37.0
[2.36.0]: https://github.com/giantswarm/dashboards/compare/v2.35.0...v2.36.0
[2.35.0]: https://github.com/giantswarm/dashboards/compare/v2.34.0...v2.35.0
[2.34.0]: https://github.com/giantswarm/dashboards/compare/v2.33.0...v2.34.0
[2.33.0]: https://github.com/giantswarm/dashboards/compare/v2.32.1...v2.33.0
[2.32.1]: https://github.com/giantswarm/dashboards/compare/v2.32.0...v2.32.1
[2.32.0]: https://github.com/giantswarm/dashboards/compare/v2.31.2...v2.32.0
[2.31.2]: https://github.com/giantswarm/dashboards/compare/v2.31.1...v2.31.2
[2.31.1]: https://github.com/giantswarm/dashboards/compare/v2.31.0...v2.31.1
[2.31.0]: https://github.com/giantswarm/dashboards/compare/v2.30.0...v2.31.0
[2.30.0]: https://github.com/giantswarm/dashboards/compare/v2.29.0...v2.30.0
[2.29.0]: https://github.com/giantswarm/dashboards/compare/v2.28.4...v2.29.0
[2.28.4]: https://github.com/giantswarm/dashboards/compare/v2.28.3...v2.28.4
[2.28.3]: https://github.com/giantswarm/dashboards/compare/v2.28.2...v2.28.3
[2.28.2]: https://github.com/giantswarm/dashboards/compare/v2.28.1...v2.28.2
[2.28.1]: https://github.com/giantswarm/dashboards/compare/v2.28.0...v2.28.1
[2.28.0]: https://github.com/giantswarm/dashboards/compare/v2.27.0...v2.28.0
[2.27.0]: https://github.com/giantswarm/dashboards/compare/v2.26.0...v2.27.0
[2.26.0]: https://github.com/giantswarm/dashboards/compare/v2.25.0...v2.26.0
[2.25.0]: https://github.com/giantswarm/dashboards/compare/v2.24.1...v2.25.0
[2.24.1]: https://github.com/giantswarm/dashboards/compare/v2.24.0...v2.24.1
[2.24.0]: https://github.com/giantswarm/dashboards/compare/v2.23.0...v2.24.0
[2.23.0]: https://github.com/giantswarm/dashboards/compare/v2.22.0...v2.23.0
[2.22.0]: https://github.com/giantswarm/dashboards/compare/v2.21.0...v2.22.0
[2.21.0]: https://github.com/giantswarm/dashboards/compare/v2.20.0...v2.21.0
[2.20.0]: https://github.com/giantswarm/dashboards/compare/v2.19.3...v2.20.0
[2.19.3]: https://github.com/giantswarm/dashboards/compare/v2.19.2...v2.19.3
[2.19.2]: https://github.com/giantswarm/dashboards/compare/v2.19.1...v2.19.2
[2.19.1]: https://github.com/giantswarm/dashboards/compare/v2.19.0...v2.19.1
[2.19.0]: https://github.com/giantswarm/dashboards/compare/v2.18.0...v2.19.0
[2.18.0]: https://github.com/giantswarm/dashboards/compare/v2.17.0...v2.18.0
[2.17.0]: https://github.com/giantswarm/dashboards/compare/v2.16.0...v2.17.0
[2.16.0]: https://github.com/giantswarm/dashboards/compare/v2.15.0...v2.16.0
[2.15.0]: https://github.com/giantswarm/dashboards/compare/v2.14.0...v2.15.0
[2.14.0]: https://github.com/giantswarm/dashboards/compare/v2.13.3...v2.14.0
[2.13.3]: https://github.com/giantswarm/dashboards/compare/v2.13.2...v2.13.3
[2.13.2]: https://github.com/giantswarm/dashboards/compare/v2.13.1...v2.13.2
[2.13.1]: https://github.com/giantswarm/dashboards/compare/v2.13.0...v2.13.1
[2.13.0]: https://github.com/giantswarm/dashboards/compare/v2.12.1...v2.13.0
[2.12.1]: https://github.com/giantswarm/dashboards/compare/v2.12.0...v2.12.1
[2.12.0]: https://github.com/giantswarm/dashboards/compare/v2.11.2...v2.12.0
[2.11.2]: https://github.com/giantswarm/dashboards/compare/v2.11.1...v2.11.2
[2.11.1]: https://github.com/giantswarm/dashboards/compare/v2.11.0...v2.11.1
[2.11.0]: https://github.com/giantswarm/dashboards/compare/v2.10.0...v2.11.0
[2.10.0]: https://github.com/giantswarm/dashboards/compare/v2.9.2...v2.10.0
[2.9.2]: https://github.com/giantswarm/dashboards/compare/v2.9.1...v2.9.2
[2.9.1]: https://github.com/giantswarm/dashboards/compare/v2.9.0...v2.9.1
[2.9.0]: https://github.com/giantswarm/dashboards/compare/v2.8.0...v2.9.0
[2.8.0]: https://github.com/giantswarm/dashboards/compare/v2.7.0...v2.8.0
[2.7.0]: https://github.com/giantswarm/dashboards/compare/v2.6.0...v2.7.0
[2.6.0]: https://github.com/giantswarm/dashboards/compare/v2.5.0...v2.6.0
[2.5.0]: https://github.com/giantswarm/dashboards/compare/v2.4.2...v2.5.0
[2.4.2]: https://github.com/giantswarm/dashboards/compare/v2.4.1...v2.4.2
[2.4.1]: https://github.com/giantswarm/dashboards/compare/v2.4.0...v2.4.1
[2.4.0]: https://github.com/giantswarm/dashboards/compare/v2.3.0...v2.4.0
[2.3.0]: https://github.com/giantswarm/dashboards/compare/v2.2.0...v2.3.0
[2.2.0]: https://github.com/giantswarm/dashboards/compare/v2.1.1...v2.2.0
[2.1.1]: https://github.com/giantswarm/dashboards/compare/v2.1.0...v2.1.1
[2.1.0]: https://github.com/giantswarm/dashboards/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/giantswarm/dashboards/compare/v1.11.0...v2.0.0
[1.11.0]: https://github.com/giantswarm/dashboards/compare/v1.10.2...v1.11.0
[1.10.2]: https://github.com/giantswarm/dashboards/compare/v1.10.1...v1.10.2
[1.10.1]: https://github.com/giantswarm/dashboards/compare/v1.10.0...v1.10.1
[1.10.0]: https://github.com/giantswarm/dashboards/compare/v1.9.1...v1.10.0
[1.9.1]: https://github.com/giantswarm/dashboards/compare/v1.9.0...v1.9.1
[1.9.0]: https://github.com/giantswarm/dashboards/compare/v1.8.1...v1.9.0
[1.8.1]: https://github.com/giantswarm/dashboards/compare/v1.8.0...v1.8.1
[1.8.0]: https://github.com/giantswarm/dashboards/compare/v1.7.0...v1.8.0
[1.7.0]: https://github.com/giantswarm/dashboards/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/giantswarm/dashboards/compare/v1.5.1...v1.6.0
[1.5.1]: https://github.com/giantswarm/dashboards/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/giantswarm/dashboards/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/giantswarm/dashboards/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/giantswarm/dashboards/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/giantswarm/dashboards/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/giantswarm/dashboards/compare/v1.0.5...v1.1.0
[1.0.5]: https://github.com/giantswarm/dashboards/compare/v1.0.4...v1.0.5
[1.0.4]: https://github.com/giantswarm/dashboards/compare/v0.1.3...v1.0.4
[0.1.3]: https://github.com/giantswarm/dashboards/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/giantswarm/dashboards/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/giantswarm/dashboards/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/giantswarm/dashboards/releases/tag/v0.1.0
