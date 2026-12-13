# Instacart start-control drafts (apply after the c = 5 block arrives; choose the branch by its category)

Macros available now: \nStartWzeroSatPctUncIc (0.0), \nStartWzeroRawUncIc (0.163), \nStartWzeroSlipUncIc (-0.073),
\nStartWzeroInvUncIc (0.238), \nStartWzeroDeltaZeroUncIcPoint (-0.0253), \nStartWzeroDeltaZeroTsUncIc (-0.0271),
\nStartWzeroRareRecallUncIc (0.14), \nStartTwinRareRecallUncIc (0.06). After the c = 5 file: the same with FiveIc
(\nStartWzeroDeltaZeroFiveIcPoint = N - W0 at c = 5, deployment; \nStartWzeroSlipFiveIc; \nStartWzeroInvFiveIc).
Existing: \nIScapSelTwinGapPoint (+0.036, twin's lead at c = 5, default start, test split), \nINraw (0.131),
\nINplIsoPrior (0.250), \nISslip (+0.088).

## Section 3, end of "The start is part of the configuration" (before [START-CONTROL]); about +2.5 lines

Common part (holds whatever c = 5 says):
  On Instacart the same start removes the saturation as well (W0 \nStartWzeroSatPctUncIc\% of cells at $1.0$ against
  \nIStieCellsExactOne\%) but does not merely keep the promise: uncapped, W0's raw $\mapseven$ is $\nStartWzeroRawUncIc$
  against the twin's $\nINraw$ and the what-if's lower value (slippage $\nStartWzeroSlipUncIc$), the inverse returns
  $\nStartWzeroInvUncIc$, and calibrated W0 leads the twin by $\nStartWzeroDeltaZeroUncIcPoint$ (deployment protocol).
Branch c = 5:
  (twin ahead, R1/R4-like)  At $c=\nIScapSelected$ the twin leads W0 by $\nStartWzeroDeltaZeroFiveIcPoint$
                            against $\nIScapSelTwinGapPoint$ at the default start.
  (within the margin)       At $c=\nIScapSelected$ the two are within the margin ($\nStartWzeroDeltaZeroFiveIcPoint$)
                            against the twin's $\nIScapSelTwinGapPoint$ at the default start.
  (W0 ahead)                At $c=\nIScapSelected$ W0 leads as well ($\nStartWzeroDeltaZeroFiveIcPoint$), reversing
                            the default-start lead of $\nIScapSelTwinGapPoint$; the registered comparison is the
                            default-start one.

## Contribution 3 (replace "calibrated, it then trails the twin by less than the registered margin at the selected cap
## and leads it by slightly more uncapped (single full-data runs)")

  (twin ahead / within at c = 5)  calibrated, it then trails the twin by less than the registered margin at the selected
     caps and leads it uncapped, by slightly more than the margin on Santander and by five times it on Instacart (single
     full-data runs).
  (W0 ahead at c = 5)  calibrated, it then leads the twin uncapped on both datasets and at Instacart's selected cap, and
     trails it by less than the registered margin at Santander's (single full-data runs).

## Recipe (1) (replace "started right a weight moved $\mapseven$ by about the margin either way (... capped, ... uncapped)")

  (twin ahead / within)  started right a weight moved $\mapseven$ by about the margin on Santander
     ($\nStartWzeroDeltaZeroTwoLgbmPoint$ capped, $\nStartWzeroDeltaZeroUncLgbmPoint$ uncapped) and gained
     $\nStartWzeroDeltaZeroUncIcPoint$ uncapped on Instacart
  (W0 ahead at c = 5)  keep the unweighted default only as the candidate that needs no start rule: started right, a
     weight gained on Instacart ($\nStartWzeroDeltaZeroUncIcPoint$ uncapped, $\nStartWzeroDeltaZeroFiveIcPoint$ at
     $c=\nIScapSelected$) and moved $\mapseven$ by about the margin on Santander  [needs the author's decision:
     Recipe (1) may have to become "either arm; the twin decides"]

## Abstract (replace "On Santander the cause is the start, not the weight: started at its weighted prior, the same
## booster keeps the promise, no cell saturates, and the inverse returns close to the twin's score.")

  Both datasets, promise kept on Santander only:
  The cause is the start, not the weight: started at its weighted prior, the same booster saturates no cell on either
  dataset; on Santander it keeps the promise and the inverse returns close to the twin's score, and on Instacart it beats
  the promise and, calibrated, its twin.
  (about +12 words; cut "as LightGBM does by default" earlier in the abstract to stay near 232)

## Conclusion (replace "started at its weighted prior the same booster keeps the promise, and on the Santander LightGBM
## pair that start covered most of the twin's calibrated lead (single full-data runs)")

  started at its weighted prior the same booster saturates no cell on either dataset, keeps the promise on Santander
  and beats it on Instacart, and on the Santander LightGBM pair that start covered most of the twin's calibrated lead
  (single full-data runs)

## Limitations ("the registered primary pairs all started at the unweighted prior, ..., and the moderate weight was not
## run from its own prior")

  add: "; the Instacart control is a single uncapped run [and one at $c=\nIScapSelected$]"

## Supplement S8: one paragraph after "Other caps, other controls and the round budget"

  \paragraph{Instacart.} The same control on workstation A (C40(c), full-data arms only, user bootstrap): uncapped, W0
  saturates \nStartWzeroSatPctUncIc\% of its cells (W: \nIStieCellsExactOne\%), its raw $\mapseven$ is
  $\nStartWzeroRawUncIc$ against the twin's $\nINraw$ (slippage $\nStartWzeroSlipUncIc$ against $\nISslip$ for W), the
  inverse returns $\nStartWzeroInvUncIc$, above the twin's raw score and close to its calibrated $\nINplIsoPrior$, and
  calibrated W0 leads the twin by $\nStartWzeroDeltaZeroUncIc$ (test split $\nStartWzeroDeltaZeroTsUncIc$); its recall@7
  on the rarest third of labels is \nStartWzeroRareRecallUncIc{} against \nStartTwinRareRecallUncIc{}. [c = 5 sentence.]
  On Instacart the twin's own scores are far from calibrated across labels (raw $\nINraw$, calibrated $\nINplIsoPrior$),
  so a what-if built on its raw logits under-states what a correctly started weighted arm reaches.

## Page budget
  Body additions about +4 lines (Section 3 +2.5, C3 +0.5, Recipe +0.5, conclusion +0.5); slack about 1 line.
  Offsets: Section 3 "and the inverse returns it to ... (XGBoost: slippage ..., inverse ...)" -> drop the XGBoost
  parenthetical (-0.7, the supplement has it); Section 6 "(slippage ... from the default start, evaluation split)" -> drop
  ", evaluation split" (-0.2); Limitations "External validity" first sentence -> "On \nnMulan{} public benchmarks ..." (-0.5);
  Related Work "as text categorization does across categories~\cite{Yang2001Thresholding}" (-0.5); Section 5 "(the
  in-sample row: fitted and evaluated on all test rows)" -> "(in-sample row: all test rows)" (-0.3); Fig. 1 caption
  "(the decision reference)" (-0.3); "Two readings need no twin" -> "; both apply where no twin is available" (-0.4).
