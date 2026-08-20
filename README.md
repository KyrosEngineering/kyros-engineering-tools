# kyros-engineering-tools

Fifteen browser-based engineering tools. No install, no account, no server — each one is
a single HTML file that runs entirely in your browser, and **none of them send your data
anywhere.**

Live: **[kyrosengineering.com/apps](https://kyrosengineering.com/apps/)**

| Tool | What it does |
|---|---|
| [Power Budget Calculator](tools/power/) | Rail-by-rail current budget, headroom and worst-case totals for a board. |
| [BOM Cost Estimator](tools/bom/) | Build cost across quantity breaks, with the line items that actually move the number. |
| [Architecture Planner](tools/planner/) | Sketch an embedded system's blocks and interfaces before committing to parts. |
| [FirmwareViz](tools/firmwareviz/) | Visualise firmware structure — tasks, states, and how they interact. |
| [Firmware Compliance Checker](tools/compliance/) | Check firmware practice against common regulated-device expectations. |
| [Test Coverage Analyzer](tools/coverage/) | Where the tests are, and more usefully where they aren't. |
| [Protocol Decoder](tools/decoder/) | Decode captured bus traffic into fields you can read. |
| [Timing Diagram Editor](tools/timing/) | Draw and export timing diagrams for a datasheet or a design review. |
| [EE Toolbox](tools/eetoolbox/) | The everyday calculations: dividers, RC, current limits, conversions. |
| [Filter Designer Pro](tools/filter/) | Analogue filter design with the response plotted as you change values. |
| [Sensor Signal Conditioner](tools/sensor/) | Front-end design for a sensor: gain, offset, range, noise. |
| [EMC Pre-Compliance Checker](tools/emc/) | Catch the EMC problems that are cheap now and expensive at the test house. |
| [DFM ScoreCard](tools/dfm/) | Score a design for manufacturability before the fab quotes it. |
| [Wire Harness Designer](tools/harness/) | Lay out a harness: connectors, wire gauge, lengths, labels. |
| [Regulatory Pathway Finder](tools/regulatory/) | Work out which approval route a product is actually on. |

## Run them locally

Every tool is one self-contained file. Open it:

```
git clone https://github.com/KyrosEngineering/kyros-engineering-tools
cd kyros-engineering-tools
python -m http.server 8000
# then open http://localhost:8000/tools/power/
```

Or just double-click `tools/power/index.html`. That works too — there's no build step
and no bundler, on purpose.

They also work offline, on an air-gapped bench, and behind a corporate proxy that blocks
everything interesting. That was a design constraint, not an accident: the moments you
need a power budget or a protocol decode are often the moments you have no network.

## Privacy

Nothing you type leaves your browser. There is no backend, no telemetry, no form post.

The analytics tag that runs on the hosted copies at kyrosengineering.com has been
**stripped from the files in this repository** — so a fork or a self-hosted copy doesn't
report into someone else's property. `scripts/strip_analytics.py --check` enforces that
and can run in CI.

## Contributing

Bug reports and fixes welcome. Two ground rules that come from what these are for:

- **Keep each tool a single file with no dependencies you can't vendor.** The moment one
  needs `npm install`, it stops being the thing you can open on a locked-down laptop at
  a client site.
- **No data leaves the page.** No fetch to a third party, no analytics, no "just for
  error reporting."

## Maintenance scripts

```
python scripts/fetch_tools.py           # re-sync from the live site
python scripts/strip_analytics.py       # remove tracking from repo copies
python scripts/strip_analytics.py --check
```

## License

MIT — see [LICENSE](LICENSE). Use them, fork them, embed them in your own internal tools
page. No attribution required.

Built by [Kyros Engineering](https://kyrosengineering.com), a Cleveland firmware and
hardware consultancy. We built these because we needed them.
