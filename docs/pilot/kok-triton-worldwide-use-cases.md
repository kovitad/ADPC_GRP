# Where TRITON has been used: real rivers and lessons for the Kok

**Research date:** 17 November 2026
**Scope:** ORNL's two-dimensional hydraulic flood model TRITON—the model family used in our experiment, not NVIDIA's inference server or the unrelated Triton programming language.

## Short answer

**Yes, there are published applications on real rivers, including in Asia.** Examples include Brays Bayou in Houston, the Conasauga River in the southeastern United States, Taiwan's Gaoping region and the Neuse River in North Carolina.

But there is no worldwide list of rivers on which TRITON automatically works well. Effectiveness depends on the river representation, incoming water, starting/downstream conditions, intended use and evidence used to test the results.

The fair conclusion is:

> TRITON has published evidence of useful flood-modelling applications. That supports investigating it for the Kok; it does not validate our current Kok setup or demonstrate a working warning service.

## 1. Four documented use cases

| River or region | What researchers used TRITON for | Evidence and limitations | Relevance to us |
|---|---|---|---|
| **Brays Bayou, Houston, Texas, USA** | Study rainfall-to-river-flow-to-inundation forecasts for the 2015 Memorial Day flood, 2016 Tax Day flood and 2017 Hurricane Harvey. | Coupled a catchment model, DHSVM, with TRITON; used a 10 m elevation grid and spatially varying flow resistance. Forecast inundation skill was assessed against a rainfall-driven TRITON baseline, which is not the same as independent observed flood-depth validation. [1] | A concrete example of building a forecasting chain, rather than feeding one unreviewed flow series directly into a map. |
| **Conasauga River watershed, Georgia/Tennessee, USA** | Explore future climate-related changes in floodplain extent and electricity-infrastructure exposure. | Used DHSVM-generated flows and ensembles of TRITON simulations. Assessed a 1% annual-probability flood map against FEMA mapping and tested sensitivity to roughness, initial water and riverbed corrections. FEMA mapping is a reference model product, not complete ground truth. [2] | A strong example of planning/scenario analysis, which has different requirements from issuing a live warning. |
| **Gaoping region, southern Taiwan, including the Gaoping and Erren river systems** | Investigate a weather → catchment runoff → inundation forecasting framework for four heavy-rain events, including Typhoons Morakot and Fanapi. | Coupled WRF, WRF-Hydro and TRITON; used conditioned terrain, local cross-section information, land-use data and 126 inflow points. Compared with official flood mapping and coarse historical surveyed extents. No continuous observed flood-water-level record was available for the hydraulic verification; some levee-related flooding differed from surveys. [3] | The most geographically/climatically relevant Asian example among these four, but not proof of transferable Kok accuracy. |
| **Neuse River, North Carolina, USA** | Compare five inundation approaches during Hurricane Matthew in 2016, across rising/falling flood stages and land-cover types. | Compared TRITON, LISFLOOD-FP, HEC-RAS 2D, ARC-Curve2Flood and OWP HAND-FIM using remotely sensed flood maps, hand-labelled points and building footprints. Rankings changed with flood stage and benchmark. [4] | A useful example of evaluating model choice against external flood evidence, instead of assuming one model is always best. |

**None of these papers, by itself, establishes that our Docker build is running an agency-approved, continuously operating early-warning service at those locations.** Research results, planning applications, forecast experiments and operational warning services are different claims.

## 2. How the researchers made these applications more useful

### Brays Bayou: connect the whole water-supply chain

The researchers did not ask TRITON to predict the weather. Their chain was:

```text
Weather-service rainfall forecasts
                |
                v
DHSVM: convert rain into catchment water flows
                |
                v
TRITON: calculate spreading water on the floodplain
                |
                v
Evaluate rainfall, flow and inundation performance
```

They used three historical floods, a 10 m terrain grid, location-dependent roughness and a domain extending downstream beyond the watershed. Their flow inputs covered ten days rather than our six-hour dry-start experiment.

They found that the usefulness of different rainfall-forecast durations depended on the event. This is not a universal promise of 24- or 72-hour accurate flood warnings: those numbers describe rainfall-input durations investigated in that study.

**Important evidence distinction:** their reported forecast-inundation scores used a baseline TRITON simulation driven by observation-based rainfall through DHSVM. A forecast agreeing with that baseline does not, on its own, establish that every calculated water depth agrees with reality.

### Conasauga: use many scenarios for long-term decisions

This study explored questions such as: could the floodplain become larger under future climate conditions, and which electricity assets might be exposed?

Researchers combined climate/hydrology scenarios with TRITON, tested important settings and compared simulated flood mapping with FEMA reference mapping. They explicitly considered channel representation, initial water and flow resistance.

This is a useful application even though it is **not an imminent-flood alert service**. Planning can explore conditional scenarios without claiming exactly what will happen tomorrow.

**Do not copy the study's terrain corrections or roughness values into the Kok.** Those choices were local to that study, and matching a reference map is not independent proof of future forecast accuracy.

### Taiwan: the closest regional lesson is the preparation, not a transferable parameter set

The Taiwan study is especially relevant because it addresses intense rainfall in an Asian region with steep upstream terrain and populated downstream areas.

Compared with our current experiment, its preparation included:

- A weather model linked to a catchment model, then to TRITON.
- Local river cross-section information to improve the terrain representation.
- Land-use-based resistance to flow.
- Multiple river/tributary inflows: 126 inflow points across the region.
- Gauge information for the hydrological modelling.
- Comparison with official design-storm mapping and historical surveyed flood extents.

The study identified flood hotspots, but it also reported important limitations. Historical survey extents were coarse and did not contain flood depths. Some areas disagreed with surveys, with incomplete levee representation identified as a likely reason. Precise depth and peak timing remained uncertain.

**Lesson for us:** an Asian application exists, but even a much richer setup needed careful qualification. We cannot replace those inputs and checks with one GEOGLOWS point and assume equivalent performance.

### Neuse: test several flood stages, not just the best-looking snapshot

The Neuse comparison used 10 m grids, main-channel and tributary hydrographs, a 21-day simulation period and more than ten days of hydraulic spin-up before the flood. Spin-up means allowing the initial water state to settle before judging the event.

Its external evidence included satellite-derived flood maps and hand-labelled observations. The study evaluated different rising and falling stages, not only the maximum flood picture.

The reported rankings were context-dependent: LISFLOOD-FP ranked highest in three of four flood phases, while TRITON led in one rising phase; rankings also changed with the benchmark and land cover.

**Lesson for us:** useful performance in one setting does not mean universal superiority. We should agree the intended task and assess TRITON against evidence, and consider another model where appropriate. The comparison is not a universal ranking of every version or configuration of those tools.

## 3. What kinds of rivers or problems are promising candidates?

The following is a practical suitability guide, not a claim that a particular unstudied river is validated.

### Promising when the data and setup are adequate

- **River overflow spreading across a floodplain:** a natural role for a two-dimensional surface-water model.
- **Historical flood reconstruction:** observations exist to compare calculated flood extent, depth and timing with what happened.
- **Planning scenarios:** investigate changes in incoming water, floodplain exposure or protective measures, with explicit assumptions and uncertainty.
- **Forecast inundation:** potentially useful when tested rainfall/flow forecasts and a validated local hydraulic setup are available, with an operational process around them.

### Needs particular caution or additional representation

- **Very narrow channels:** a coarse grid can miss the river's capacity and banks.
- **Dense urban areas:** drains, culverts, walls and small barriers may control flooding; a surface grid alone may miss them.
- **Levees, dams, gates and other controls:** their effect must be represented and reviewed, not assumed present because a terrain map looks detailed.
- **Tidal/backwater-affected reaches:** downstream conditions matter; a simple freely draining edge can mislead.
- **Debris flows, major sediment/bed changes or strongly three-dimensional flows:** do not assume the water-only, depth-averaged setup we used is adequate.

Changing to another river does not remove these requirements.

## 4. What should we do for the Kok?

### Recommendation: keep TRITON as a candidate, but change the next question

Instead of asking, “Can it produce a flood animation?”, ask:

> Can a reviewed local setup reconstruct a documented Kok flood within accuracy limits agreed before testing?

A practical sequence is:

1. **Choose a documented event and a manageable river corridor with Daniel.** A September 2024 event could be investigated, but only after confirming usable observations and correct event coverage. Radar acquisition listings alone are not observed flood maps.
2. **Verify the river network, study boundary and inflows.** Do not assume our current candidate GEOGLOWS segment or interior source is correct.
3. **Obtain the local hydraulic evidence.** River cross-sections/bed information, important structures, starting water, downstream conditions and other relevant inflows.
4. **Use measured event flows where available to test hydraulics first.** Then test forecast inputs separately; this helps distinguish a hydraulic problem from a flow-forecast problem.
5. **Agree the scorecard before adjusting settings.** Flood extent, water-depth/water-level errors with consistent height references, arrival/peak timing and numerical water balance. Acceptance limits depend on the intended decision.
6. **Calibrate on some evidence and validate on independent evidence.** Test further events and sensitivity to uncertain inputs. Do not treat one fitted flood as proof of general reliability.
7. **Only then evaluate warning use.** Demonstrate useful forecast lead time, fresh/reliable feeds, realistic computing latency, failure monitoring, agreed local triggers and responsible agency communication.

If useful for team training, **Brays Bayou or Neuse could be considered as reference reconstruction exercises**, because published workflows and US observation/terrain resources are available. This is a proposal, not a ready-made reproducible download: exact input access, licensing, versions and author setup files still need checking.

For our actual local goal, securing Kok observations and hydraulic information is more valuable than switching to a famous river merely because it has a published TRITON paper.

## 5. Research sources and how they were checked

These are primary research papers, not product marketing. Full text was inspected for [1]–[4]. The Conasauga article was read as publisher HTML; the others as full papers/manuscripts available through the US Department of Energy's OSTI repository. Quantitative claims are kept to their study context; no overall accuracy percentage or live-warning adoption is inferred.

### [1] Brays Bayou forecasting study

Li and colleagues (2021), *Evaluating precipitation, streamflow, and inundation forecasting skills during extreme weather events: A case study for an urban watershed.* Journal of Hydrology, 603, 127126.

- DOI: <https://doi.org/10.1016/j.jhydrol.2021.127126>
- Public record: <https://www.osti.gov/biblio/1837856>
- Full manuscript: <https://www.osti.gov/servlets/purl/1837856>
- Relevant sections: study area; TRITON setup; inundation evaluation; conclusions. The forecast-inundation evaluation explicitly uses a modelled baseline.

### [2] Conasauga planning study

Dullo and colleagues (2021), *Assessing climate-change-induced flood risk in the Conasauga River watershed: an application of ensemble hydrodynamic inundation modeling.* Natural Hazards and Earth System Sciences, 21, 1739–1757.

- Full publisher article: <https://nhess.copernicus.org/articles/21/1739/2021/>
- DOI: <https://doi.org/10.5194/nhess-21-1739-2021>
- Relevant sections: 3.2 sensitivity analysis and 3.3 flood-model evaluation, including limitations of using FEMA mapping as the reference.

### [3] Taiwan forecasting-framework study

Chi, Chen, Kao and Liu (2025), *Exploring Flood Predictability in Taiwan through Coupled Atmospheric–Hydrological and High-Performance Hydrodynamic Models.* Journal of Hydrometeorology, 26, 801–816.

- DOI: <https://doi.org/10.1175/JHM-D-24-0126.1>
- Public record: <https://www.osti.gov/biblio/3002657>
- Full manuscript: <https://www.osti.gov/servlets/purl/3002657>
- Relevant sections: study region/input data; inundation simulation, including its explicit observation and levee limitations.

### [4] Neuse model-comparison study

Nikrou and colleagues (2026), *Intercomparison of flood inundation models across land use types and hydrological flood stages.* Journal of Hydrology, 673, 135410.

- DOI: <https://doi.org/10.1016/j.jhydrol.2026.135410>
- Public record: <https://www.osti.gov/biblio/3739848>
- Full paper: <https://www.osti.gov/servlets/purl/3739848>
- Relevant sections: observations, boundary inputs and spin-up; context-dependent comparisons across flood phases, land cover and benchmark types.

For the original model description: Morales-Hernández and colleagues (2021), *TRITON: A Multi-GPU open source 2D hydrodynamic flood model*, <https://doi.org/10.1016/j.envsoft.2021.105034>. Its DOI/OSTI abstract was checked; it is background here, not additional site-specific validation evidence.

## Related local guide

[Our Kok experiment explained in plain language](kok-triton-plain-language-guide.md).

This research note does not change the model, rerun our simulation or approve its use for public warnings. Published studies can use different model versions, inputs and hardware from our pinned research build.
