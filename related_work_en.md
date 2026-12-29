# Related Work (draft v0.4, 2026-11-15)

> **Draft status (Turkish notes for the team):**
> - Every claim is mapped to our reading notes in [related_work_kaynak_haritasi.md](related_work_kaynak_haritasi.md).
> - Citations use bibkeys from `kaynaklar.bib` only (all verified).
> - Numbers were checked against full texts during guided reading (2026-10-22/25); locations are in the map file.
> - Counts from our coding refer to **the studies we coded so far**: our core set (54 works; 30 learning-based handover studies, full notes) plus 71 candidate studies coded from full text for the RQ2 fields only (single coder; inter-coder agreement not yet measured). They must be reported as such. Source: `sentez/rq2_sayim_2026-11.txt` (`python3 scripts/rq2_say_birlesik.py`).
> - v0.2 (2026-10-27): five works from the IEEE Xplore check search added (farooq2024holistic, temelli2025supervised, kim2025cooperative, cai2020parameter, liu2024practice).
> - v0.3 (2026-11-15): correction of the tuned-fixed-baseline sentence in Section B (review report A1, A2).
> - v0.4 (2026-11-15): Section B recounted with the extended denominator (core 30 + candidates 71); the old counts ("2 of 30", "1 of 17") are no longer valid. New citations only to candidates whose bib entries were added with `kaynak.py bib`. Section E: note on operational-network studies among the candidates.
- Research note only; not to be copied into the paper (the paper text is written by the team).
- Section F (positioning) depends on our own experiments and is a placeholder.

---

## A. Learning-based handover optimization: two families

Learning-based approaches to handover (HO) optimization fall into two broad families.

**Direct decision.** In the first family, the learner replaces the standard event-triggered procedure and decides directly on the target cell or on whether to hand over at all. Learners used for this include:
- contextual bandits \cite{yajnanarayana20205g, busacca2026low},
- deep RL agents \cite{voigt2025deep, dai2024intelligent, badshah2026decision},
- offline RL xApps \cite{lacava2024programmable},
- online learning with regret guarantees \cite{kalntis2025smooth, kalntis2026meta},
- supervised or federated predictors \cite{vilhena2024enhancing, akdogan2026flexho}.

**Parameter tuning.** In the second family, the 3GPP mechanism is kept, and the learner adjusts its control parameters instead. These parameters include:
- the A3 offset or hysteresis and the time-to-trigger (TTT) \cite{karmakar2023mobility, shi2026speed, yue2026handover, he2023reinforcement, istiaque2025adaptive, palas2021multi, cai2020parameter}, in one case jointly with A2 and A5 parameters \cite{farooq2024holistic},
- cell individual offsets (CIOs), usually for load balancing \cite{alsuhli2021mobility, asghari2021reinforcement, salvatori2026dual, kim2025cooperative}, or for mobility robustness \cite{alizadeh2025offline},
- cell-pair-specific handover margins, configured with supervised learning \cite{temelli2025supervised},
- cell range expansion (CRE) offsets in HetNets, learned per base station with bandit-type methods \cite{simsek2015mobility},
- related measurement thresholds \cite{colin2018parallel}.

This second family builds on a long line of rule-based self-organizing network (SON) and mobility robustness optimization (MRO) schemes:
- threshold-driven adjustment of hysteresis and TTT \cite{jansen2010handover},
- speed-dependent TTT scaling based on mobility state estimation (MSE) \cite{nie2015enhanced, alhammadi2020velocity},
- fuzzy-logic controllers \cite{munoz2013potential},
- SINR-dependent adaptive TTT \cite{gannapathy2023adaptive}.

A recent systematic mapping finds reinforcement learning to be the most common learning paradigm for HO optimization, and TTT to be the most frequently targeted parameter \cite{parragavillamar2025systematic}.

The two families differ in deployability. Parameter tuning keeps the standardized trigger logic and changes only configuration, which can be applied through RRC reconfiguration or, prospectively, an O-RAN controller. Direct decision requires the controller to issue handover commands itself. Our work belongs to the parameter-tuning family.

## B. Baselines and evaluation rigor

Both recent reviews note that reported gains are hard to compare:
- RL "is often implemented without rigorous comparative baselines or ablation studies", so it is unclear whether gains stem from learning or from scenario and parameter choices \cite{parragavillamar2025systematic};
- improvements are reported against paper-specific baselines, which prevents quantitative synthesis \cite{ankome2026reactive}.

To quantify this, we coded the baselines of 101 learning-based HO studies: 30 in our core set and 71 further candidates whose RQ2 fields we coded from the full text (single coder; inter-coder agreement not yet measured):
- **Tuned fixed baseline:** Only five compare the proposed method against a fixed configuration tuned for the same scenario \cite{benzaghta2026data, farooq2024holistic, diasakos2026deep, parameswaran2022cognitive, khan2026reinforcement}; seven more use partially tuned fixed references \cite{alsuhli2021mobility, kalntis2026meta, alizadeh2025offline, simsek2015mobility, temelli2025supervised, mwanje2016cognitive, tiwana2010statistical}.
- **Within the parameter-tuning family:** Among the 80 parameter-tuning studies we coded, only 4 compare against a fixed configuration tuned for the evaluated scenario, and 6 more against a partially tuned one; none of them shows a statistically supported advantage of the learner, and none of the ten reports a significance test. In the four tuned comparisons:
 - PPO performs comparably to the Bayesian-optimized configuration (slightly better at 30 km/h, slightly worse at 3 km/h, without statistics) at a much higher sample cost \cite{benzaghta2026data};
 - soft actor-critic itself outputs a single configuration that approaches, but by construction cannot exceed, the exhaustive-search optimum \cite{farooq2024holistic};
 - DQN and PPO converge to the same low-hysteresis policy as the best of the fixed hysteresis settings that also form their action set, with comparable results \cite{diasakos2026deep};
 - a learner improves a composite KPI by 3.7% over the best configuration found during random exploration, while its ping-pong rate increases \cite{parameswaran2022cognitive}.
 In three of the ten studies, the learner effectively acts as a calibration method that outputs a single configuration; excluding all such calibration-type studies, only two compare a time-adapting learner with a fully tuned fixed configuration \cite{benzaghta2026data, parameswaran2022cognitive}.
- **Direct-decision family:** One study reports a statistically tested gain over a grid-tuned A3-TTT configuration (30 paired runs, Wilcoxon signed-rank with Holm correction). Its ablation shows that a rule-only variant without RL is not worse in latency, energy and signaling, so most of that gain comes from added protocol mechanisms rather than from learning; the selected TTT also lies at the edge of the tuning grid, and the scenario is a single UE on a one-dimensional path \cite{khan2026reinforcement}.
- **Other baselines:** Most compare against a single default, literature or unspecified configuration (69 of 101), and 20 have no fixed-configuration baseline at all; in 9, all baselines are other learners or an oracle.
- **3GPP MSE:** None of the learning-based studies we coded uses 3GPP speed-dependent TTT scaling as a baseline. The only velocity-class TTT baseline we found lengthens TTT for fast users, the opposite direction of the 3GPP scaling factors \cite{klein2013fuzzy}.
- **Statistics:**
 - 21 of 101 studies state the number of independent runs or seeds; in the parameter-tuning family, 62 of 80 give no information on runs or seeds.
 - 12 report any measure of uncertainty.
 - Only three combine a strong baseline with repeated runs and uncertainty estimates \cite{alsuhli2021mobility, alizadeh2025offline, khan2026reinforcement}.
 - With five seeds, the smallest attainable Wilcoxon p-value is 0.0625, which one study explicitly acknowledges \cite{yue2026handover}.
- **Rule-based studies:** Non-learning adaptive schemes in our core set more often compare against tuned fixed settings or MSE (5 of 6).

Where stronger references are used, the margin of learning-based control often shrinks:
- In an industrial-style MRO comparison, offline RL improves on a rule-based MRO baseline by about 1.2% on average over the training scenarios, and the two converge to nearly the same CIO operating point \cite{alizadeh2025offline}.
- In a synthetic load-balancing scenario with a known optimal fixed CIO, a DQN agent converges to that fixed setting \cite{alsuhli2021mobility}.
- In a heterogeneous network study, most of the failure-rate reduction of an enhanced MSE scheme is already obtained by standard 3GPP MSE \cite{nie2015enhanced}.
- In a HetNet study that separates its components, learning the CRE offset alone yields a modest gain in average throughput (12% for the bandit variant), with similar cell-edge throughput to the classical scheme. Most of the reported gain comes from a non-learning, information-sharing scheduler \cite{simsek2015mobility}.
- Against an exhaustive search over A2, A3 and A5 parameters, a soft actor-critic agent converges to a slightly worse configuration, with its advantage limited to fewer evaluations \cite{farooq2024holistic}.
- In a Q-learning MRO study, the learner becomes equivalent to the best static setting from a parameter sweep, and is better only at 120 km/h, where user speeds are widely spread (no numbers or statistics) \cite{mwanje2016cognitive}.

Several further issues recur in our core set:
- **Information asymmetry:** the learner observes load, position or beam information that the baseline does not use \cite{lacava2024programmable, yajnanarayana20205g, vilhena2024enhancing}.
- **Circular evaluation:** on logged drive-test data, the reward encodes the very criteria used for evaluation, and the effect of an action on future measurements cannot be observed \cite{shafi2025handover, istiaque2025adaptive}.
- **Composite metrics:** scores that reward fewer handovers can favor configurations that almost never hand over \cite{alraih2022effectiveness}.

## C. When does adaptation pay off?

Static sensitivity studies show that the best A3 offset and TTT depend on the scenario. Fixed settings trade ping-pong handovers against radio link failures \cite{alraih2022effectiveness}. The best combination of offset, TTT and L3 filtering also changes with UE speed \cite{legg2010simulation}.

Analytical and simulation studies relate the role of TTT and L3 filtering to fast fading \cite{vasudeva2017analysis}. They also derive geometry-based ranges of optimal offsets \cite{nguyen2020geometry}. One RL study conditions hysteresis and TTT on the fading level, arguing that stronger fading calls for more conservative settings \cite{he2023reinforcement}.

The value of speed adaptation has been measured directly with Bayesian optimization. When parameters are already tuned per cell, adapting them to UE speed adds only a few percentage points; under a single global configuration, the benefit is much larger \cite{benzaghta2026data}. Spatial calibration matters in other settings too: cell-pair-specific handover margins clearly reduce handovers to wrong cells compared with the best of three network-wide settings \cite{temelli2025supervised}.

Measurements in operational networks show that operators configure A3 parameters very heterogeneously across and within carriers:
- A3 offsets from −1 to 15 dB in one US carrier and 0 to 5 dB in another;
- TTT values between 40 and 1280 ms \cite{deng2018mobility}.

A more recent measurement campaign extends this to 5G deployments \cite{ghoshal2025handover}. Such heterogeneity indicates per-cell calibration; it does not by itself show that time-varying adaptation is beneficial.

## D. Calibration and lighter-weight alternatives to deep RL

Several works treat handover parameter selection as calibration, that is, as finding the best fixed configuration with few evaluations:
- multi-objective Bayesian optimization of an HO threshold \cite{decarvalhorodrigues2023mobility},
- high-dimensional Bayesian optimization with transfer learning across sites \cite{benzaghta2025data},
- surrogate models combined with simulated annealing \cite{farooq2022machine},
- supervised prediction of cell-pair-specific initial handover margins, which matches a well-initialized rule-based MRO without online adjustment \cite{temelli2025supervised}.

When compared directly, PPO matches the performance of Bayesian optimization but needs far more iterations (about 14,000 versus 60 at 30 km/h) \cite{benzaghta2026data}.

Bandit and online-learning formulations offer further alternatives:
- UCB-type bandit and satisfaction-based learning of CRE offsets per base station \cite{simsek2015mobility}.
- Thompson sampling for per-cell parameter selection \cite{colin2018parallel}.
- A multi-armed bandit that outperforms an offline deep RL xApp in the same O-RAN setting \cite{busacca2026low}.
- Smoothed online learning and meta-learning with dynamic-regret guarantees \cite{kalntis2025smooth, kalntis2026meta}. In one of these studies, REINFORCE, DQN and PPO baselines reach only 52.6–76.6% of the proposed learner's performance \cite{kalntis2026meta}.

On the RL side, design choices such as the discount factor and the decision timescale strongly affect agent performance on a real software stack \cite{tsampazi2025pandora}. Benchmarking RL against offline-optimized configurations has also been proposed as a general methodology for RAN parameter control \cite{edvardsen2022forlorn}.

## E. Evaluation platforms

The large majority of learning-based HO studies rely on simulated data \cite{parragavillamar2025systematic}. In our core set, platforms range across three groups:
1. **Custom system-level simulators:** e.g., \cite{alraih2022effectiveness, alhammadi2020velocity, shi2026speed}.
2. **ns-3-based environments:** \cite{alsuhli2021mobility, salvatori2026dual, dai2024intelligent}, including ns-O-RAN, which couples a simulated RAN with a production-grade near-real-time RIC \cite{lacava2024programmable, vilhena2024enhancing}.
3. **Real software stacks:**
 - srsRAN-based stacks with SDR and channel emulation in Colosseum \cite{tsampazi2025pandora, polese2023colo};
 - a single-host srsRAN deployment with ZMQ radio emulation \cite{barker2025real};
 - an OpenAirInterface-based end-to-end testbed with FlexRIC \cite{akdogan2026flexho};
 - a commercial multi-vendor O-RAN deployment \cite{dzaferagic2025ml};
 - a commercial 5G RAN with a near-RT RIC, where a connection-management xApp selects the handover target \cite{liu2024practice}.

The control timescale differs across these platforms. A commercial near-RT RIC reported UE measurements at 1 s granularity \cite{dzaferagic2025ml}, whereas a FlexRIC-based testbed collected KPIs every 100 ms \cite{akdogan2026flexho}. The gap between simulation and over-the-air behavior has also been measured explicitly \cite{mcmanus2024effects}.

Within this platform landscape, the HO studies on real stacks that we identified \cite{akdogan2026flexho, liu2024practice} make handover decisions directly; the other platforms address other control problems. None of them tunes the parameters of the standard A3 procedure. *(Scope note: this statement refers to our core set and the searches logged in `aramalar/arama_kaydi.md` (OpenAlex, Semantic Scholar, two snowballing rounds, and an IEEE Xplore check with Boolean queries, October 2026); it must not be phrased as "no prior work" without that qualification.)* Beyond the core set, the candidates we coded include automated handover-parameter tuning in operational networks: a supervised classifier recommends per-cell A3 offsets that were applied in a live commercial 4G network, with a reported handover-success gain of about 0.3% \cite{elmahdy2021novel}; a learned reward model drives daily closed-loop CIO updates in 2100 cells of an operator network \cite{yang2022graphho}; and a rule-based, data-driven CIO adjustment was deployed in a commercial LTE network \cite{joseph2020big}. All three are evaluated with before/after comparisons without control groups, and none runs on an open software stack.

## F. Positioning of this work (placeholder)

*To be written after our experiments. Planned content:*
- RL-based A3 offset and TTT tuning on a real srsRAN stack.
- Comparison against tuned fixed configurations, MSE, a rule-based MRO baseline and a bandit / BO alternative.
- Repeated runs with confidence intervals.
- A discount-factor ablation.
- Explicit reporting of headroom.
