# Midterm swing map — cells for Observable

Paste these into a new observablehq.com notebook **in this order**, one cell each.
Copy only the code inside each grey block (not the note above it).
First attach `midterms.csv` to the notebook (Files pane, the paperclip icon, then add the file), or the `data` cell will error.

## 1. `topojson`

Loads topojson-client, which turns the US atlas TopoJSON into GeoJSON shapes. (d3 and Inputs are built in; topojson is required explicitly to be safe.)

```js
topojson = require("topojson-client@3")
```

## 2. `data`

Loads the attached county results CSV. Built by build_midterms.py. One row per county, House district and midterm year: fips, county, state, year, district, dem_votes, rep_votes, other_votes, total_votes, source. `typed: true` turns numbers into numbers.

```js
data = FileAttachment("midterms.csv").csv({typed: true})
```

## 3. `us`

Loads the pre-projected US counties map (us-atlas, Albers USA projection already applied).

```js
us = d3.json("https://cdn.jsdelivr.net/npm/us-atlas@3/counties-albers-10m.json")
```

## 4. `presidents`

Which president was in office for each midterm on the timeline. These years become the timeline options.

```js
presidents = new Map([
  [2006, {name: "George W. Bush", party: "R"}],
  [2010, {name: "Barack Obama", party: "D"}],
  [2014, {name: "Barack Obama", party: "D"}],
  [2018, {name: "Donald Trump", party: "R"}],
  [2022, {name: "Joe Biden", party: "D"}],
  [2026, {name: "Donald Trump", party: "R"}]
])
```

## 5. `path`

Path generator. No projection is needed because the atlas is already projected (from the original notebook).

```js
path = d3.geoPath()
```

## 6. `features`

County shapes keyed by 5-digit FIPS code (from the original notebook).

```js
features = new Map(topojson.feature(us, us.objects.counties).features.map(d => [d.id, d]))
```

## 7. `spike`

Draws one spike shape of a given length (from the original notebook).

```js
spike = (length, width = 7) => `M${-width / 2},0L0,${-length}L${width / 2},0`
```

## 8. `bar`

Draws one flat-topped bar of a given length, used in Bars mode. The path is left open so the outline runs up the left, across the top and down the right, with no line along the bottom.

```js
bar = (length, width = 5.5) => `M${-width / 2},0V${-length}H${width / 2}V0`
```

## 9. `padding`

Padding around the yellow state-name label shown when you click a state (from the original notebook).

```js
padding = 2
```

## 10. `results`

Adds up each county's House votes (a county can span several districts) and works out, per county and midterm: D−R margin, swing since the previous midterm, swing toward the president's party, total votes and turnout change. A county is marked uncontested if any of its districts had no Democrat or no Republican (under 1% of the two-party vote, so stray write-ins don't count); its values are then left empty so the map greys it out. Change metrics also need the previous midterm to be contested. FIPS codes are re-padded to 5 digits because typed parsing drops the leading zero.

```js
results = {
  const fips = d => String(d.fips).padStart(5, "0");
  const districtKey = d => `${d.state}|${d.district}|${d.year}`;

  // A district is uncontested in a year if Democrats or Republicans got under 1% of its two-party vote
  // (no candidate on the ballot; at most a few write-ins labelled with that party)
  const districts = d3.rollup(data, v => ({dem: d3.sum(v, d => d.dem_votes), rep: d3.sum(v, d => d.rep_votes)}), districtKey);
  const isUncontested = d => {
    const t = districts.get(districtKey(d));
    return Math.min(t.dem, t.rep) < 0.01 * (t.dem + t.rep);
  };

  // Add up all House votes in each county and year (a county can be split across districts)
  const counties = d3.rollup(data, v => ({
    county: v[0].county,
    state: v[0].state,
    dem: d3.sum(v, d => d.dem_votes),
    rep: d3.sum(v, d => d.rep_votes),
    total: d3.sum(v, d => d.total_votes),
    uncontested: v.some(isUncontested),
    source: v[0].source ?? "PLACEHOLDER"
  }), fips, d => d.year);

  const margin = c => (c.dem - c.rep) / c.total;
  const out = [];
  for (const [f, years] of counties) {
    for (const [year, c] of years) {
      if (!presidents.has(year)) continue;
      const before = years.get(year - 4);
      const uncontestedBefore = before ? before.uncontested : false;
      // Change metrics need a contested race in both this midterm and the previous one
      const comparable = before && !c.uncontested && !uncontestedBefore;
      const swing = comparable ? margin(c) - margin(before) : null;
      const presidentSign = presidents.get(year).party === "D" ? 1 : -1;
      out.push({
        fips: f,
        county: c.county,
        state: c.state,
        year,
        uncontested: c.uncontested,
        uncontestedBefore,
        margin: c.uncontested ? null : margin(c),
        swing,
        presidentSwing: swing === null ? null : swing * presidentSign,
        totalVotes: c.uncontested ? null : c.total,
        turnoutChange: comparable ? c.total / before.total - 1 : null,
        weight: c.total,
        source: c.source
      });
    }
  }
  return out;
}
```

## 11. `nationalSwing`

The nationwide swing for each midterm (vote-weighted, contested counties only), used in the chart subtitle.

```js
nationalSwing = new Map([...presidents.keys()].map(year => {
  // vote-weighted average swing, using only counties contested in both midterms
  const rows = results.filter(d => d.year === year && d.swing !== null);
  return [year, rows.length ? d3.sum(rows, d => d.swing * d.weight) / d3.sum(rows, d => d.weight) : null];
}))
```

## 12. `viewof electionYear`

The timeline: pick which midterm to show (only years that are in the data). Labels include the sitting president.

```js
viewof electionYear = Inputs.radio([...presidents.keys()].filter(year => results.some(d => d.year === year)), {
  label: "Midterm",
  value: d3.max(results, d => d.year),
  format: year => `${year} · ${presidents.get(year).name}`
})
```

## 13. `viewof mapMode`

Choose spikes, bars, or filled (choropleth) counties.

```js
viewof mapMode = Inputs.radio(["Spikes", "Bars", "Filled counties"], {label: "Show as", value: "Spikes"})
```

## 14. `metrics`

The metrics in the dropdown. Each names its value in `results` (`field`) and says how big a county's spike or shade is, which of two colours it gets, and its legend text. Add a new entry here to add a metric.

```js
metrics = {
  const pts = v => `${Math.round(v * 100)}`;
  const pct = v => `${Math.round(v * 100)}%`;
  const dem = {color: "#0000ff", scheme: d3.schemeBlues[5]};
  const gop = {color: "#ff0803", scheme: d3.schemeReds[5]};
  return new Map([
    ["Swing since previous midterm", {
      field: "swing",
      size: d => Math.abs(d.swing),
      positive: d => d.swing >= 0,
      length: [0.3, 35],
      shade: d3.scaleQuantize([0, 0.2], [0, 1, 2, 3, 4]),
      tickFormat: pts,
      shadeLabels: ["0", "20+"],
      unit: "Swing in points",
      note: "Swing = change in the D−R vote margin since the previous midterm.",
      pos: {...dem, name: "BLUE", text: "Swung Democratic"},
      neg: {...gop, name: "RED", text: "Swung Republican"}
    }],
    ["Swing toward president's party", {
      field: "presidentSwing",
      size: d => Math.abs(d.presidentSwing),
      positive: d => d.presidentSwing >= 0,
      length: [0.3, 35],
      shade: d3.scaleQuantize([0, 0.2], [0, 1, 2, 3, 4]),
      tickFormat: pts,
      shadeLabels: ["0", "20+"],
      unit: "Swing in points",
      note: "Swing in the president's party's vote margin since the previous midterm, so every president is on the same scale.",
      pos: {name: "GREEN", text: "Toward president", color: "#1b7837", scheme: d3.schemeGreens[5]},
      neg: {name: "PURPLE", text: "Away from president", color: "#762a83", scheme: d3.schemePurples[5]}
    }],
    ["Winner and margin", {
      field: "margin",
      size: d => Math.abs(d.margin),
      positive: d => d.margin >= 0,
      length: [0.8, 35],
      shade: d3.scaleQuantize([0, 0.6], [0, 1, 2, 3, 4]),
      tickFormat: pts,
      shadeLabels: ["0", "60+"],
      unit: "Margin in points",
      note: "Margin = Democratic minus Republican share of all votes cast in the county.",
      pos: {...dem, name: "BLUE", text: "Democrat won"},
      neg: {...gop, name: "RED", text: "Republican won"}
    }],
    ["Total votes", {
      field: "totalVotes",
      size: d => d.totalVotes,
      positive: d => d.margin >= 0,
      length: [d3.max(results, d => d.totalVotes), 200],
      shade: d3.scaleQuantile(results.filter(d => d.totalVotes !== null).map(d => d.totalVotes), [0, 1, 2, 3, 4]),
      tickFormat: d3.format(".1s"),
      shadeLabels: ["fewer", "more"],
      unit: "Total county votes",
      note: "Total votes cast in the county; colour shows which party won it.",
      pos: {...dem, name: "BLUE", text: "Democrat won"},
      neg: {...gop, name: "RED", text: "Republican won"}
    }],
    ["Change in turnout", {
      field: "turnoutChange",
      size: d => Math.abs(d.turnoutChange),
      positive: d => d.turnoutChange >= 0,
      length: [0.5, 35],
      shade: d3.scaleQuantize([0, 0.3], [0, 1, 2, 3, 4]),
      tickFormat: pct,
      shadeLabels: ["0%", "30%+"],
      unit: "Change in votes",
      note: "Turnout change = total votes compared with the previous midterm.",
      pos: {name: "TEAL", text: "More voters", color: "#01665e", scheme: d3.schemeBuGn[5]},
      neg: {name: "ORANGE", text: "Fewer voters", color: "#d95f0e", scheme: d3.schemeOranges[5]}
    }]
  ]);
}
```

## 15. `viewof metric`

The metric dropdown.

```js
viewof metric = Inputs.select(metrics, {label: "Metric"})
```

## 16. `selected`

Just the counties for the chosen midterm, with each county's centre point for placing spikes.

```js
selected = results
  .filter(d => d.year === electionYear)
  .map(d => ({...d, position: features.has(d.fips) ? path.centroid(features.get(d.fips)) : null}))
```

## 17. `length`

Spike length scale for the chosen metric. Fixed across years so midterms are comparable.

```js
length = d3.scaleLinear([0, metric.length[0]], [0, metric.length[1]]).clamp(true)
```

## 18. `chart`

The map, adapted from the original notebook's D3 code: same colours, borders, spike style, legend and click-a-state-to-zoom. Spikes mode: blue/red spikes, length = size of swing. Filled counties mode: counties shaded by swing.

```js
chart = {
  const width = 975;
  const height = 660;
  const nationalStroke = 0.5;
  const countyStroke = .2;
  const statePathColor = "black";
  const stateStroke = .5;
  const stateFillColor = "white";
  const spikes = mapMode !== "Filled counties"; // true for both Spikes and Bars
  const shape = mapMode === "Bars" ? bar : spike;
  const shapeName = mapMode === "Bars" ? "BAR" : "SPIKE";
  const side = d => (metric.positive(d) ? metric.pos : metric.neg);
  const uncontestedColor = "#b0b0b0";
  const noDataColor = "#eee";
  const hasValue = d => d[metric.field] !== null;
  // greyed out because of an uncontested race (this year, or the previous midterm for change metrics)
  const greyedOut = d => !hasValue(d) && (d.uncontested || d.uncontestedBefore);

  const president = presidents.get(electionYear);
  const national = nationalSwing.get(electionYear);
  const towardPresident = national === null ? null : national * (president.party === "D" ? 1 : -1);
  const sourceLabels = {
    MEDSL: "Source: MIT Election Data + Science Lab precinct returns, summed to counties.",
    OpenElections: "Source: OpenElections (official results collected by volunteers), summed to counties.",
    PLACEHOLDER: "PLACEHOLDER DATA, not real results."
  };
  const statesWithData = new Set(selected.map(d => d.state)).size;
  const sourceText = [...new Set(selected.map(d => d.source))].map(s => sourceLabels[s] ?? `Source: ${s}.`).join(" ")
    + ` ${statesWithData} of 50 states have data for ${electionYear}.`;
  const pts = x => `${(Math.abs(x) * 100).toFixed(1)} pts`;
  const swingByFips = new Map(selected.map(d => [d.fips, d]));
  const tipText = d => [
    `${d.county} County, ${d.state}`,
    d.uncontested
      ? `Uncontested House race in ${d.year} (no Democrat or no Republican)`
      : `Winner in ${d.year}: ${d.margin >= 0 ? "D" : "R"} by ${pts(d.margin)}`,
    d.uncontestedBefore && !d.uncontested ? `Uncontested House race in ${d.year - 4}, so no swing` : null,
    d.swing !== null ? `Swing since ${d.year - 4}: ${pts(d.swing)} toward ${d.swing >= 0 ? "Democrats" : "Republicans"}` : null,
    d.presidentSwing !== null ? `Swing toward president's party: ${d.presidentSwing >= 0 ? "+" : "−"}${pts(d.presidentSwing)}` : null,
    d.totalVotes !== null ? `Total votes: ${d3.format(",")(d.totalVotes)}` +
      (d.turnoutChange !== null ? ` (${d.turnoutChange >= 0 ? "+" : "−"}${Math.abs(Math.round(d.turnoutChange * 100))}% vs ${d.year - 4})` : "") : null
  ].filter(line => line !== null).join("\n");

  const zoom = d3.zoom()
      .scaleExtent([1, 8])
      .on("zoom", zoomed);

  const svg = d3.create("svg")
      .attr("viewBox", [0, 0, width, height])
      .on("click", reset);

  //BACKGROUND MADE WHITE
  svg.append("rect")
    .attr("width", "100%")
    .attr("height", "100%")
    .attr("fill", "white")
    .attr("fill-opacity", 1);

  const g = svg.append("g");

  const statesView = g.append("g")
      .attr("fill", stateFillColor)
      .attr("fill-opacity", 0.2)
      .attr("cursor", "pointer")
    .selectAll("path")
    .data(topojson.feature(us, us.objects.states).features)
    .join("path")
      .on("click", clicked)
      .attr("d", path);

  //DISPLAY STATE NAME
  statesView.append("title")
      .text(d => d.properties.name);

  // COUNTY FILLS: every county in "Filled counties" mode; only the greyed-out uncontested ones with spikes or bars
  {
    g.append("g")
      .attr("cursor", "pointer")
    .selectAll("path")
    .data([...features.values()].filter(f => !spikes || (swingByFips.has(f.id) && greyedOut(swingByFips.get(f.id)))))
    .join("path")
      .attr("d", path)
      .attr("fill", f => {
        const d = swingByFips.get(f.id);
        if (!d) return noDataColor;
        if (greyedOut(d)) return uncontestedColor;
        if (!hasValue(d)) return noDataColor;
        return side(d).scheme[metric.shade(metric.size(d))];
      })
      .on("click", function(event, f) {
        const state = statesView.filter(s => s.id === f.id.slice(0, 2));
        clicked.call(state.node(), event, state.datum());
      })
    .append("title")
      .text(f => (swingByFips.has(f.id) ? tipText(swingByFips.get(f.id)) : `${f.properties.name}: no data`));
  }

  // STATE LEVEL PATH
  g.append("path")
      .attr("fill", "none")
      .attr("stroke", statePathColor)
      .attr("stroke-opacity", .5)
      .attr("stroke-linejoin", "round")
      .attr("stroke-width", stateStroke)
      .attr("d", path(topojson.mesh(us, us.objects.states, (a, b) => a !== b)));

  // COUNTY LEVEL SPIKES OR BARS (not in "Filled counties" mode)
  if (spikes) {
    g.append("g")
      .attr("fill-opacity", 0.3)
      .attr("stroke-opacity", 1)
    .selectAll("path")
    .data(selected
        .filter(d => d.position && hasValue(d))
        .sort((a, b) => d3.ascending(a.position[1], b.position[1])
            || d3.ascending(a.position[0], b.position[0])))
    .join("path")
      .attr("transform", d => `translate(${d.position})`)
      .attr("d", d => shape(length(metric.size(d))))
      .attr("fill", d => side(d).color)
      .attr("stroke", d => side(d).color)
    .append("title")
      .text(tipText);
  }

  //NATION LEVEL PATH
  g.append("path")
      .datum(topojson.feature(us, us.objects.nation))
      .attr("fill", "none")
      .attr("stroke", "#444")
      .attr("fill-opacity", 1)
      .attr("stroke-linejoin", "round")
      .attr("stroke-width", nationalStroke)
      .attr("d", path);

  //COUNTY LEVEL PATH
  g.append("path")
      .datum(topojson.mesh(us, us.objects.counties, (a, b) => a !== b))
      .attr("fill", "none")
      .attr("stroke", "gray")
      .attr("fill-opacity", .2)
      .attr("stroke-linejoin", "round")
      .attr("stroke-width", countyStroke)
      .attr("d", path);

  //Defining label here for use within zoom at state level function for visibility
  const label = g.insert("rect", "text");

  // STATE TEXT
  const stateText = g.append("text")
    .attr("x", 20)
    .attr("y", 20)
    .attr("font-family", "Helvetica")
    .attr("font-size", 32)
    .attr("font-weight", "bold")
    .attr("fill", "black")
    .text("State")
    .attr("visibility", "hidden");

  //LEGEND
  if (spikes) {
    const legend = g.append("g")
        .attr("fill", "#777")
        .attr("text-anchor", "middle")
        .attr("font-family", "sans-serif")
        .attr("font-size", 8)
        .style("fill", "black")
      .selectAll("g")
      .data(length.ticks(3).slice(1).reverse())
      .join("g")
        .attr("transform", (d, i) => `translate(${width - (i + 2) * 24}, 475)`);

    legend.append("path")
        .attr("fill", "black")
        .attr("fill-opacity", 0.3)
        .attr("stroke", "black")
        .attr("d", d => shape(length(d)));

    legend.append("text")
        .attr("dy", "1.3em")
        .attr("font-size", 9)
        .text(metric.tickFormat);
  } else {
    const swatches = g.append("g")
        .attr("transform", `translate(${width - (3.5 + 2) * 24}, 440)`);
    [metric.pos.scheme, metric.neg.scheme].forEach((scheme, row) => {
      swatches.selectAll(null)
        .data(scheme)
        .join("rect")
          .attr("x", (d, i) => i * 22)
          .attr("y", row * 14)
          .attr("width", 20)
          .attr("height", 12)
          .attr("fill", d => d);
    });
    swatches.append("text")
        .attr("y", 40)
        .attr("font-family", "sans-serif")
        .attr("font-size", 9)
        .text(metric.shadeLabels[0]);
    swatches.append("text")
        .attr("x", 5 * 22 - 2)
        .attr("y", 40)
        .attr("text-anchor", "end")
        .attr("font-family", "sans-serif")
        .attr("font-size", 9)
        .text(metric.shadeLabels[1]);
  }

  // TEXT FOR SPIKE LENGTH / SHADE EXPLANATION
  const spikeText = g.append("text")
    .text(spikes ? `${shapeName} LENGTH = ` : "SHADE = ")
    .attr("y", 475 + 35)
    .attr("x", width - (3.5 + 2) * 24)
    .style("font-family", "monospace")
    .style("font-size", 12)
    .attr("font-weight", 600)
    .style("fill", "#444");

  spikeText.append("tspan")
    .text(metric.unit)
    .attr("dy", "1.3em")
    .attr("x", width - (3.5 + 2) * 24)
    .style("font-family", "monospace")
    .style("font-size", 12)
    .attr("font-weight", 300)
    .style("fill", "#444");

  // LEGEND FOR UNCONTESTED (GREY) COUNTIES
  g.append("rect")
    .attr("x", width - (3.5 + 2) * 24)
    .attr("y", 475 + 64)
    .attr("width", 12)
    .attr("height", 12)
    .attr("fill", uncontestedColor);

  const uncontestedText = g.append("text")
    .text("UNCONTESTED")
    .attr("x", width - (3.5 + 2) * 24 + 18)
    .attr("y", 475 + 74)
    .style("font-family", "monospace")
    .style("font-size", 12)
    .attr("font-weight", 600)
    .style("fill", "#444");

  uncontestedText.append("tspan")
    .text("No D or no R running")
    .attr("x", width - (3.5 + 2) * 24)
    .attr("dy", "1.3em")
    .attr("font-weight", 300);

  // TITLE: WHICH MIDTERM AND WHICH PRESIDENT (replaces the candidate photos)
  const titleText = svg.append("text")
    .text(`${electionYear} MIDTERM`)
    .attr("x", 20)
    .attr("y", 28)
    .style("font-family", "monospace")
    .style("font-size", 20)
    .attr("font-weight", 600)
    .style("fill", "#222")
    .attr("stroke", "white")
    .attr("stroke-width", 4)
    .attr("paint-order", "stroke");

  titleText.append("tspan")
    .text(towardPresident === null
      ? `${president.name} (${president.party}): no ${electionYear - 4} results in the data to compare with yet`
      : `${president.name} (${president.party}): ${pts(towardPresident)} ${towardPresident >= 0 ? "toward" : "away from"} his party vs ${electionYear - 4} (contested counties)`)
    .attr("x", 20)
    .attr("dy", "1.4em")
    .style("font-size", 12)
    .attr("font-weight", 300)
    .style("fill", "#444");

  // TEXTS FOR THE TWO COLOURS --- TOP
  const posText = g.append("text")
    .text(`${metric.pos.name} ${spikes ? `${shapeName}S` : "COUNTIES"}`)
    .attr("y", 25)
    .attr("x", 600)
    .style("font-family", "monospace")
    .style("font-size", 15)
    .attr("font-weight", 600)
    .style("fill", metric.pos.color);

  posText.append("tspan")
    .text(metric.pos.text)
    .attr("dy", "1.3em")
    .attr("x", 600)
    .attr("font-weight", 300)
    .style("fill", "#444");

  const negText = g.append("text")
    .text(`${metric.neg.name} ${spikes ? `${shapeName}S` : "COUNTIES"}`)
    .attr("y", 25)
    .attr("x", 600 + 190)
    .style("font-family", "monospace")
    .style("font-size", 15)
    .attr("font-weight", 600)
    .style("fill", metric.neg.color);

  negText.append("tspan")
    .text(metric.neg.text)
    .attr("dy", "1.3em")
    .attr("x", 600 + 190)
    .attr("font-weight", 300)
    .style("fill", "#444");

  // MESSAGE WHEN THERE IS NOTHING TO SHOW (e.g. a swing metric for the first year in the data)
  if (!selected.some(hasValue)) {
    svg.append("text")
      .text(["swing", "presidentSwing", "turnoutChange"].includes(metric.field)
        ? `This metric compares with ${electionYear - 4}, which is not in the data yet.`
        : `No data for this metric in ${electionYear}.`)
      .attr("x", width / 2)
      .attr("y", height / 2)
      .attr("text-anchor", "middle")
      .style("font-family", "monospace")
      .style("font-size", 16)
      .attr("font-weight", 600)
      .style("fill", "#444")
      .attr("stroke", "white")
      .attr("stroke-width", 4)
      .attr("paint-order", "stroke");
  }

  // FOOTNOTE: data source, then what the metric means
  const footnote = svg.append("text")
    .attr("y", height - 24)
    .style("font-family", "monospace")
    .style("font-size", 10)
    .style("fill", "#777");
  footnote.append("tspan").attr("x", 20).text(sourceText);
  footnote.append("tspan").attr("x", 20).attr("dy", "1.3em").text(`${metric.note} Click a state to zoom.`);

  svg.call(zoom);

  function reset() {
    statesView.transition().style("fill", null);
    svg.transition().duration(750).call(
      zoom.transform,
      d3.zoomIdentity,
      d3.zoomTransform(svg.node()).invert([width / 2, height / 2])
    );
    stateText.attr("visibility", "hidden");
    label.attr("visibility", "hidden");
  }

  function clicked(event, d) {
    const [[x0, y0], [x1, y1]] = path.bounds(d);
    event.stopPropagation();
    statesView.transition().style("fill", "gray");
    d3.select(this).transition().style("fill", "white");
    svg.transition().duration(750).call(
      zoom.transform,
      d3.zoomIdentity
        .translate(width / 2, height / 2)
        .scale(Math.min(8, 0.9 / Math.max((x1 - x0) / width, (y1 - y0) / height)))
        .translate(-(x0 + x1) / 2, -(y0 + y1) / 2),
      d3.pointer(event, svg.node())
    );

    const bbox = d3.select(this).node().getBBox();

    stateText
      .attr("visibility", "visible")
      .attr("x", bbox.x)
      .attr("y", bbox.y)
      .attr("font-size", bbox.height / 20)
      .text(d.properties.name);

    const bboxT = stateText.node().getBBox();

    label
      .attr("visibility", "visible")
      .attr("x", bboxT.x - padding)
      .attr("y", bboxT.y - padding)
      .attr("height", bboxT.height + 2 * padding)
      .attr("width", bboxT.width + 2 * padding)
      .attr("fill", "yellow")
      .attr("fill-opacity", 0.3);
  }

  function zoomed(event) {
    const {transform} = event;
    g.attr("transform", transform);
    g.attr("stroke-width", 1 / transform.k);
  }

  return svg.node();
}
```
