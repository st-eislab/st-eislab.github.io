<!-- AUTO-GENERATED: edit _data/research.yml, not this file. -->


## Explainable & Human-Centered AI {#explainable-human-centered-ai}

Our methodological core focuses on AI systems whose decisions can be inspected and communicated. Current work includes probabilistic rule extraction from tree ensembles and agentic explanation generation, with an emphasis on useful, grounded explanations.

:::: {.research-card}
![](assets/img/research/rule-extraction.png){.research-fig fig-alt="Rule extraction from tree ensembles"}

::: {.research-body}
### RCProb — Probabilistic Rule Extraction from Tree Ensembles 

RCProb estimates class probabilities for rules extracted from tree ensembles. It uses probabilistic evidence when combining and simplifying rules, then estimates how likely each class is for a new observation. The RuleCOSI package includes the implementation, example notebooks and experiments.

<div class="research-tags"><span class="research-tag">probabilistic rules</span><span class="research-tag">tree ensembles</span><span class="research-tag">calibration</span><span class="research-tag">symbolic explanations</span></div>
<div class="research-links"><a class="research-link" href="https://arxiv.org/abs/2604.25304">Preprint</a><a class="research-link" href="https://github.com/jobregon1212/rulecosi">Code</a><a class="research-link" href="https://jobregon1212.github.io/rulecosi/">Project</a></div>
:::
::::

:::: {.research-card}
![](assets/img/research/trace.png){.research-fig fig-alt="Agentic explainable AI methods"}

::: {.research-body}
### TRACE — Agentic Explanation Generation 

TRACE investigates how AI agents can generate and assess natural-language explanations for manufacturing quality predictions. The research combines symbolic rules with relevant domain knowledge and user context to address different explanation needs. The goal is to produce explanations that remain consistent with predictive evidence and are useful to users with different responsibilities and levels of technical expertise.

<div class="research-tags"><span class="research-tag">agentic AI</span><span class="research-tag">natural-language explanations</span><span class="research-tag">grounded explanations</span><span class="research-tag">XAI</span></div>

:::
::::


## Intelligent & Explainable Smart Manufacturing {#smart-manufacturing-intelligence}

We develop AI methods for manufacturing systems, especially quality prediction and explanation. Current work combines symbolic representations and language models to produce grounded explanations for manufacturing decisions.

:::: {.research-card}
![](assets/img/research/ruleslm.png){.research-fig fig-alt="Symbolic rules and contextual information passed to a small language model to generate a manufacturing quality explanation"}

::: {.research-body}
### RuleSLM — Grounded Natural-Language Explanations for Manufacturing Quality Prediction 

RuleSLM uses small language models to communicate symbolic decision rules as natural-language explanations of manufacturing quality predictions. Our study, published in Processes, examines how contextual knowledge and behavioral guidance influence explanation generation in injection moulding quality prediction. The work connects interpretable rules with accessible explanations and investigates which contextual information to provide when generating them.

<div class="research-tags"><span class="research-tag">small language models</span><span class="research-tag">human-centered XAI</span><span class="research-tag">symbolic rules</span><span class="research-tag">context selection</span><span class="research-tag">smart manufacturing</span></div>
<div class="research-links"><a class="research-link" href="https://www.mdpi.com/2227-9717/14/19/3158">Paper</a><a class="research-link" href="https://doi.org/10.3390/pr14193158">DOI</a></div>
:::
::::


## Sustainable Energy Intelligence {#sustainable-energy-intelligence}

We apply machine learning to renewable-energy forecasting and energy-storage diagnostics. Current work includes battery state-of-health estimation from EIS, multimodal solar-power forecasting, and wind-power generation forecasting.

:::: {.research-card}
![](assets/img/research/soh-pinn.png){.research-fig fig-alt="Battery state-of-health estimation from impedance data"}

::: {.research-body}
### Battery SOH Estimation from Partial-Charge EIS 

We investigate battery state-of-health estimation from electrochemical impedance spectroscopy (EIS) measurements collected under partial-charge conditions. The research combines physical knowledge with data-driven learning to support health assessment when full-charge measurements are unavailable. Building on the lab's earlier EIS-based work, we examine the reliability of estimation across different charging conditions and the value of incorporating physical information into predictive models.

<div class="research-tags"><span class="research-tag">battery SOH</span><span class="research-tag">EIS</span><span class="research-tag">partial charging</span><span class="research-tag">battery diagnostics</span></div>

:::
::::

:::: {.research-card}
![](assets/img/research/multi-modal-pv-forecasting.png){.research-fig fig-alt="Multimodal solar power forecasting"}

::: {.research-body}
### Multimodal Solar Power Forecasting 

We investigate photovoltaic power forecasting using historical generation data, satellite observations, and ground-based sky imagery. These complementary sources provide information about power-generation patterns and atmospheric conditions at different spatial scales. The research explores how combining these modalities can help anticipate changes in solar-power output and examines their contribution to forecasting performance under varying cloud and irradiance conditions.

<div class="research-tags"><span class="research-tag">PV forecasting</span><span class="research-tag">multimodal learning</span><span class="research-tag">satellite imagery</span><span class="research-tag">sky imagery</span></div>

:::
::::

:::: {.research-card}
![](assets/img/research/windpower-forecast.png){.research-fig fig-alt="Conceptual placeholder for wind power generation forecasting"}

::: {.research-body}
### Wind Power Generation Forecasting 

This collaborative research investigates wind-power forecasting across multiple sites and future time steps, with applications to wind farms in Guatemala. We examine how historical generation, meteorological information, and modeling choices influence forecast reliability. The aim is to connect predictive performance with practical needs in wind-farm operation and planning, assessing the usefulness of forecasts across different horizons.

<div class="research-tags"><span class="research-tag">wind power forecasting</span><span class="research-tag">renewable energy</span><span class="research-tag">time-series forecasting</span><span class="research-tag">weather data</span></div>

:::
::::


## Process Mining & Process Intelligence {#process-mining-process-intelligence}

We investigate how event data from connected industrial systems can reveal process behavior, deviations, and opportunities for better monitoring and decision support.

:::: {.research-card}
![](assets/img/research/pm-iiot-smartfactory.png){.research-fig fig-alt="Conceptual placeholder for industrial process mining"}

::: {.research-body}
### Process Mining for Industrial IoT 

This emerging research explores process mining and counterfactual explanations for industrial IoT and smart manufacturing. We investigate how event and sensor information can help users understand process behavior, examine undesirable outcomes, and explore alternative scenarios. The goal is to support root-cause investigation and process improvement through explanations that connect observed outcomes with the processes in which they occur.

<div class="research-tags"><span class="research-tag">process mining</span><span class="research-tag">industrial IoT</span><span class="research-tag">smart manufacturing</span><span class="research-tag">event data</span></div>

:::
::::


## Graph Learning & Explainability {#graph-learning-explainability}

We study learning from dynamic temporal graphs and methods that make graph neural models more interpretable. Current work includes DyG-LA and an emerging XAI-for-GNN research line.

:::: {.research-card}
![](assets/img/research/dygla.png){.research-fig fig-alt="Conceptual placeholder for dynamic graph learning"}

::: {.research-body}
### DyG-LA — Dynamic Graph Learning via Linear Attention and Recurrent Matrix States 

DyG-LA models interactions that unfold over time. It combines linear attention with a matrix memory for each node. We study how well this model predicts new links and classifies nodes, and how the memory represents entities with multiple roles in a financial network.

<div class="research-tags"><span class="research-tag">dynamic graphs</span><span class="research-tag">temporal graphs</span><span class="research-tag">representation learning</span><span class="research-tag">graph neural networks</span></div>
<div class="research-links"><a class="research-link" href="https://arxiv.org/abs/2612.44320">Preprint</a><a class="research-link" href="https://github.com/hayat711/DyG-LA">Code</a></div>
:::
::::

:::: {.research-card}
![](assets/img/research/gnn-xai.png){.research-fig fig-alt="Conceptual placeholder for explainable graph neural networks"}

::: {.research-body}
### Explainable AI for Graph Neural Networks <span class="research-status research-status-emerging">Emerging</span>

This emerging research explores how predictions from graph neural networks can be understood through the surrounding graph information they use. We investigate the relevance of different neighborhoods and the extent of information propagation needed for a prediction. The goal is to make graph-based learning more interpretable by explaining which relational information matters and why it is useful.

<div class="research-tags"><span class="research-tag">XAI for GNNs</span><span class="research-tag">graph explainability</span><span class="research-tag">graph neural networks</span><span class="research-tag">interpretable AI</span></div>

:::
::::
