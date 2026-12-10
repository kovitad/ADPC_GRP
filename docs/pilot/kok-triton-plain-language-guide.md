# Our Kok River TRITON experiment: a plain-language guide

**Prepared:** 17 November 2026

**Audience:** Project owners and colleagues reviewing the work with Daniel
**Status:** Working research experiment—not a validated flood forecast or public warning tool

## The short answer

We have made a real flood simulation run on a computer, using real Chiang Rai terrain and saved river-flow estimates. We can display its calculated water depths on a map and watch them change over six simulated hours.

**We have shown that the calculation and map work. We have not yet shown that they correctly predict a real Kok River flood.**

That difference is why we cannot yet say this setup is good enough for early warning. It does not mean TRITON is unsuitable; it means our particular inputs, setup and results still need scientific testing.

## 1. What is TRITON?

TRITON is software that calculates how water moves over a landscape. It uses physical equations to estimate how water spreads, speeds up, slows down and collects.

Think of a digital tray with an uneven bottom. We describe its shape, tell the computer how much water enters, and let it calculate where that water might go.

The important limitation is that **a good calculator can still produce the wrong answer if we give it an incomplete landscape or the wrong starting conditions**. A convincing animation is not proof that the description matches the real river.

TRITON is one component of a possible warning system. It does not, by itself, provide all the measurements, forecast inputs, local warning rules or public communication needed.

## 2. What information does this kind of simulation need?

| Information | Everyday meaning | Why it matters |
|---|---|---|
| Ground and riverbed shape | The shape of the tray, including the channel | Small barriers or an incorrect river depth can send water the wrong way. |
| Incoming flow | How much water enters over time | Too much, too little or wrongly timed water changes the result. |
| Starting water | How full the river already is | An empty channel behaves differently from a river already close to overflowing. |
| Conditions at the edges | Where water can leave, or where downstream water holds it back | Water does not always drain freely out of a real landscape. |
| Resistance to flow | How easily water moves over different surfaces | A channel, trees and built-up areas do not resist flow in the same way. |
| Measurements of real floods | Evidence of what actually happened | Without this, we cannot judge whether the calculation is right. |

A model also needs an appropriate study area. A convenient rectangle around a city is not automatically the right area for understanding its flood mechanisms.

## 3. What we actually built, step by step

### Step 1: Choose an experimental area

We selected a rectangle around Chiang Rai, approximately **21 km by 16.68 km**, for a Kok River research experiment.

This is a starting test area, not a scientifically approved river-model boundary.

### Step 2: Prepare a digital landscape

We used Copernicus elevation data and divided the area into square cells. In the detailed run, each cell is **30 m by 30 m**—389,200 cells in total.

These are surface-height data. They can include the effects of vegetation and buildings and do not give us a surveyed underwater riverbed. We did not add surveyed channel depths or a detailed representation of bridges and other structures.

**A 30 m cell is the calculation size, not a promise of 30 m accuracy.**

### Step 3: Choose a provisional water supply

We used a saved GEOGLOWS forecast. GEOGLOWS estimates river discharge: the volume of water passing a point each second.

For example, **96.7 cubic metres per second** means roughly 96,700 litres each second. It does not mean a river depth of 96.7 metres.

The saved forecast began on **16 November 2026**. Its candidate river segment still needs checking to confirm that it represents the correct Kok inflow. These values are model estimates, not local gauge measurements. This is not a continuously refreshed forecast.

### Step 4: Make explicit simplifying assumptions

To get an initial experiment running, we:

- Started the whole calculation area dry, rather than filling the river with its actual starting water.
- Added the incoming water at **one cell inside the area**, not along a reviewed upstream river boundary.
- Used one assumed resistance-to-flow value across the whole area.
- Allowed simplified outflow at the edges, without measured downstream water levels.
- Did not add other tributary inflows, rainfall runoff, releases or control operations.

These choices let us investigate the software. They are **not a claim about how the Kok River really behaved**.

### Step 5: Run the calculation

We completed three six-hour experiments: two with 120 m cells and one with 30 m cells. The detailed calculation took about **98 seconds** on the local computer and saved a water-depth map every half hour.

“Six hours” is the time represented inside the simulation. “98 seconds” is the computer's run time. Neither establishes how much useful warning time residents would receive.

We also checked that the runs completed and produced the expected number and shape of output maps, with no invalid or negative depth values.

### Step 6: Put the saved results in GRP

GRP displays the saved depth frames as an animation. Hovering or tapping reads the selected simulation cell's depth at the selected time.

The connection is:

```text
Terrain data + saved GEOGLOWS flow estimates
                    |
                    v
       Prepared area and assumptions
                    |
                    v
         Offline TRITON calculation
                    |
                    v
            Saved depth maps
                    |
                    v
          GRP animation and readout
```

An **API** is simply a way for software to request information from other software. In this experiment, GEOGLOWS supplies flow data through an API. TRITON runs as a separate computer program, not as an HTTP model API. GRP's API serves saved results.

**Opening or refreshing the page does not run TRITON again or bring the forecast up to date.**

## 4. What does the map's depth number mean?

A reading such as **3.31 m at +6 hours** means:

> In this experiment, using our chosen inputs and assumptions, this model cell contains approximately 3.31 metres of water above its represented surface at that saved time.

It does **not** mean:

- Someone measured 3.31 m of floodwater there.
- That location will flood to that depth in the next six hours.
- A river gauge reads 3.31 m.
- The result is accurate to the nearest centimetre.
- A nearby building, road or shelter has been assessed as safe or unsafe.

A zero value means the cell is dry **in this calculation**. A blank or outside-area location may have no model value. Neither is evidence that the real location is safe.

The six-hour clock starts from our artificial starting conditions. It is not a countdown to an actual flood.

## 5. What have we demonstrated—and what have we not?

| Demonstrated | Not yet demonstrated |
|---|---|
| TRITON can run with our prepared terrain and flow files. | The terrain and river representation are adequate for Kok flooding. |
| The calculation completes and produces readable depth maps. | The predicted depths, locations or arrival times match real floods. |
| GRP can animate results and read individual model cells. | Those readings are reliable enough for public decisions. |
| We have a starting workflow for further experiments. | We have a continuously operating forecast-and-warning service. |

**A software test asks, “Did the system work as designed?” A scientific test asks, “Did it represent the real flood accurately enough?” We need both.**

## 6. Why we cannot yet call this good for early warning

### We have not checked it against a real Kok flood

We have not used independent Kok water-level records, measured flows, flood depths or observed flood extents to assess these results.

Until we do, we do not know whether the model gets the right answer, a partly right answer or a plausible-looking wrong answer.

### Important parts of the real river are missing or assumed

Riverbed depth, starting water, bridges, embankments, downstream water levels and other inflows can all change flooding. An initially dry model with a single water-injection cell can produce artificial pooling or misleading flow paths.

Real terrain data and a recognised model do not remove these problems.

### We have not established reliability or uncertainty

We need to know how much the answer changes when uncertain inputs change. We also need to check that our settings work beyond one convenient case.

Changing cell size changed the results in our experiments, but it also changed the size of the water-injection cell. That comparison does not tell us which result is more accurate. A finer-looking map is not automatically a better prediction.

### Fast calculation is not the same as useful warning

Useful lead time is the time people actually have to act after a trustworthy warning reaches them. Data arrival, forecast accuracy, processing, review and communication all consume time.

Our 98-second run measured only one local experiment. We have not demonstrated an end-to-end warning service, or shown that the input forecast predicts dangerous conditions far enough ahead.

### A warning requires agreed decisions and responsible people

A calculated depth does not automatically tell us when to issue a warning, who should receive it or what action they should take.

Local thresholds, authority, communication channels, monitoring and procedures for missing data or model failure all need agreement. A wrong warning can cause unnecessary disruption; a missed warning can put lives at risk.

## 7. What should we do next with Daniel?

The next useful goal is **a reviewed reconstruction of a real flood**, not immediate public warning deployment.

| Next step | What we need | What it would establish |
|---|---|---|
| Agree the problem and area | Daniel's review of the river, flood mechanisms, inflow locations and model boundaries | We are modelling the right system. |
| Improve the river description | Suitable terrain, riverbed/cross-section information, important structures and a common height reference | The model landscape is fit for the intended purpose. |
| Set realistic water conditions | Initial water levels, incoming flows, downstream conditions and other relevant inflows or controls | Water enters, starts and leaves in a defensible way. |
| Reconstruct a historical event | Dated observations of river levels, flows and flooding | We can compare calculated results with reality. |
| Agree accuracy requirements in advance | Acceptable errors in depth, flooded area and timing, chosen for the intended use | “Good enough” has a clear meaning, rather than meaning “looks convincing.” |
| Test independently | Further events or observations not used to tune the model, plus sensitivity checks | Performance is not just a fit to one example. |
| Test a future warning workflow separately | Timely feeds, forecast-skill evidence, operational checks, local thresholds and agency procedures | A possible route from research to a dependable service. |

**Calibration** means adjusting justified model settings using evidence from real events. **Validation** means testing performance against independent evidence, rather than simply reusing the same evidence to claim success.

A good historical reconstruction would be progress, but it would not by itself prove future forecast skill. Forecast inputs and the complete warning process still need testing.

## 8. How we can describe the project today

### Wording we can use

> We have built an initial TRITON research simulation for the Chiang Rai/Kok area and connected its saved results to GRP. It demonstrates the calculation and map-viewing workflow. Local hydraulic inputs, observed-event validation and operational warning procedures are still needed before it can support early-warning decisions.

### Wording we should not use yet

- “The model accurately predicts Kok floods.”
- “The map shows what will flood in the next six hours.”
- “This shelter is safe because the model shows zero water.”
- “The system is ready for early warning because it runs quickly.”

**Bottom line: this is a useful working prototype and a starting point for scientific review—not yet a tested basis for warning people.**

## 9. Where to look and read more

- [Real-world TRITON river applications and lessons for the Kok](kok-triton-worldwide-use-cases.md): researched examples from the United States and Taiwan, with primary-paper references and evidence limitations.
- [Our local simulation and technical review page](http://127.0.0.1:8000/api/v1/pilot/kok-research/experiment): requires an authorised Admin session on the computer running GRP. The localhost link is not externally shareable. Its print/PDF option provides a review copy; do not share session cookies.
- [TRITON project](https://triton.ornl.gov/): the hydraulic modelling software.
- [GEOGLOWS data documentation](https://geoglows.readthedocs.io/en/latest/api-documentation/data.html): the modelled river-flow data interface.
- [Copernicus DEM collection](https://registry.opendata.aws/copernicus-dem/): the surface-elevation source.

For the detailed record of this particular experiment, see `docs/pilot/kok-triton-first-experiments.md` **inside the active application worktree** (`.local/latest-app` from the original workspace root). This plain-language guide is also mirrored under the original workspace's `docs/pilot/` for convenient access.
