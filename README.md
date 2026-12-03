# When should a seawater CO₂ extractor stop extracting?

**Research note | 3 December 2026 | Mathematical screen and synthetic examples, not a performance claim**

An electrochemical direct ocean capture (DOC) unit can move dissolved inorganic carbon out of seawater. That is not the same as removing carbon from the atmosphere: atmospheric replacement, durable storage, and all attributable emissions still matter. A bench study can nevertheless rule out some operating points before an expensive field study.

**Result.** The correct cutoff for a fixed water intake is based on the *next* increment of carbon versus the *next* increment of electricity. Ranking by percentage of dissolved carbon extracted or by average kWh per kilogram can select the wrong operating point. In a transparent synthetic example, 90% extraction produces 83 g CO₂ per m³ of feed but yields **−5.8 g net CO₂e**; 50% extraction yields **+10.3 g** under the same assumptions. Even though the 25% setting has the best electrical energy per kg of gross product, it achieves less net removal per m³ than the 50% setting.

## The rule

Fix one cubic meter of identical feed, the same usable product specification and a common accounting horizon. At setting i, define:

- Qᵢ: kg CO₂ from original feed reliably recovered into a measured, metered product per m³. Do not include purchased CO₂, electrochemical by-products, or additional alkalinity as part of the gas recovery.
- Aᵢ: kg of atmospheric removal attributable to this setting and its specified permanent fate, before energy and nonpower emissions. Estimate separately with a site counterfactual. For the simplified gas-only case use Aᵢ = ρᵢ Qᵢ, where ρᵢ is a justified joint effective realization factor, not a claim that storage and ocean processes are independent. This screen caps ρ at one for the gas-only pathway; do not apply it to additional, independently verified alkalinity effects. Negative downstream effects belong as costs rather than quietly setting them to zero.
- Eᵢ: full incremental electricity use, kWh per m³ at comparable steady throughput, including rectification, pumping, gas extraction and conditioning, final compression, and other attributable electrically driven balance of plant. Use cycle-integrated power and account for startup or shared equipment on a declared basis.
- Nᵢ: nonpower emissions per m³, including consumables, process gases not already counted, cleanings, transport, and disposal/storage pathway emissions not included elsewhere.
- g: applicable electricity emissions in kg CO₂e/kWh, or a sensitivity range. If energy use occurs at different times, meter emissions by time and replace gEᵢ with the integral of power times marginal intensity.

Net climate benefit is Bᵢ = Aᵢ − Nᵢ − gEᵢ. Skip the high-extraction setting h for lower setting l when its increment is not positive. For Eₕ > Eₗ, its grid threshold is:

    g* = [(Aₕ − Aₗ) − (Nₕ − Nₗ)] / (Eₕ − Eₗ).

Above this threshold, the higher-energy mode loses to the lower mode even if the higher mode is independently net-negative in an emissions ledger (positive climate benefit). If the numerator is nonpositive, it never improves on the lower mode at nonnegative g. For equal or lower electricity compare net scores directly. Evaluate all discrete candidates and include off, with a zero incremental ledger relative to no project. An adjacent-mode stopping rule is valid only under a decreasing incremental slope with ordered E; the code instead compares all modes. For independently dispatchable batches at fixed conditions, mixing modes cannot beat the best score under a pure per-m³ objective. A different bottleneck such as plant area, power, or storage capacity needs its own objective.

### Synthetic case, not a reactor curve

Feed = 2.1 mol of dissolved inorganic carbon/m³ (2.1 mM). To isolate the comparison, set ρ = 0.70 and N = 0 across all four example modes. Electricity values are chosen to show the consequence of increasing marginal energy, not fitted to seawater data.

| Extraction | Electricity, kWh/m³ | Gross recovered, g/m³ | Net at g = 0.40, g CO₂e/m³ |
| ---: | ---: | ---: | ---: |
| 25% | 0.020 | 23.1 | +8.2 |
| 50% | 0.055 | 46.2 | +10.3 |
| 75% | 0.100 | 69.3 | +8.5 |
| 90% | 0.160 | 83.2 | −5.8 |

In this example the 50→75% step has g* = **0.359 kg CO₂e/kWh**. At 0.40, it loses even though **both modes** have positive standalone scores versus off. At 0.19 the 75% mode wins among the tested candidates. This is a useful target for a paired test rather than a prediction of optimal extraction in a real unit.

## Bench falsification, not a license to discharge

1. Run blinded or randomized paired settings on split feed from multiple batches at controlled throughput and equivalent final product conditions. Sweep enough settings to validate any assumed diminishing returns. Report instrument uncertainty, all loads, and integrated performance through fouling, cleaning, startup and shutdown. Check recovered gas against a dry-product molar flow meter and the measured liquid DIC mass balance, not pH or current alone. Condition both branches to the same eventual storage specification; if costs are estimated rather than metered, supply bounds.
2. For each mode, calculate the most favorable physically credible score using an upper bound on gross removal and lower bounds on electricity use, carbon intensity and other climate costs. If those bounds are defensible and even this score is nonpositive, the mode cannot be positive within that declared scenario set. This remains valid with correlated inputs as an outer bound; positive results do not show joint feasibility or prove removal. Paired confidence intervals for Aₕ−Aₗ and Eₕ−Eₗ can reject a more aggressive mode even when uncertainty in absolute benefit remains large.
3. Use a closed lab system. Validate emissions and losses separately from ocean replacement. Any proposed field intake/discharge would require independent scientific and environmental review and applicable authorization. Air–sea exchange, alkalinity restoration, mixing, environmental side effects, and durable storage need separate evidence. A passing bench screen is only permission to investigate further, not a field performance or offset claim.

## Literature anchors

- [Digdaya et al., electrochemical capture and conversion](https://doi.org/10.1038/s41467-020-18232-y) reports 155.4 kJ/mol (about 0.98 kWh/kg CO₂) electrochemical consumption and 71% extraction for its proof of concept.
- [Al Yafiee et al., hydrogen looping](https://doi.org/10.1039/D4GC05943C) reports 100.8 kJ/mol (about 0.64 kWh/kg CO₂) for realistic seawater in its experimental analysis; this is not full-system energy or atmospheric removal. Do not join different papers' points into a single reactor curve.
- [Coastal Baltic Sea gas-exchange study](https://doi.org/10.1029/2025JC023324) offers site-specific physical context for equilibration. [Seawater carbonate chemistry MRV principles](https://doi.org/10.3389/fclim.2025.1487138) discusses attribution, subduction, and other downstream considerations.

Marginal analysis and life-cycle assessment are well known. The contribution here is a reproducible, falsifiable *paired extraction-depth decision test* with a stated water-throughput denominator and a separate ocean/storage ledger. No priority claim.

## Reproduce

Python 3.10+, standard library only:

    python3 cutoff.py
    python3 -m unittest -v

[scenarios.csv](scenarios.csv) and [crossovers.csv](crossovers.csv) are entirely synthetic.
