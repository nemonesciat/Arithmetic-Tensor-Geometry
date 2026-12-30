# Frozen Qwen pilot · Which distinctions survive a record?

The unit of scoring is a request with an A/B label order. The primary target is the sign of the original history. Every representation received the same inference budget. This is an exploratory test of external records. It cannot establish an improvement in internal reasoning.

| Record | Order /24 | Grouping /24 | Mixed /24 | Original /72 | Displayed /72 | Exact evaluator vs original /72 | Both menus /36 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bag |12|12|12|36|56|36|10|
| Repeat bag |12|12|12|36|56|36|10|
| Ordered list |19|12|15|46|50|48|12|
| Original tree |19|17|18|54|54|72|18|
| Signed |17|19|20|56|56|72|22|

The repeated bag gave identical choices. All 36 histories come in pairs whose original answers have opposite signs. In the bag condition both members are shown identically for a given menu, forcing 50% for deterministic readers. The 56 displayed answers correct in that condition illustrate how local accuracy can mask record loss.

Relative to the list, keeping the tree fixed eight answers, spoiled zero, preserved 46 and left 18 incorrect. On the 48 left-associated requests this repeats the identical prompt. On 24 right-nested requests it changes the displayed calculation to the correct one. In ten of those 24 requests Qwen had already produced the correct original sign while being wrong about the displayed list expression.

Relative to the tree, signed expressions fixed 13 answers and spoiled 11, retaining 43 correct and five incorrect. This two-request margin is weak evidence. The signed record gained eight and lost eleven on the 48 faithful list cases. All 24 right-nested cases in the panel have a positive original sign. The presence of a plus sign therefore leaks a shortcut. The deliberately reversed numbers and repeated menu orders further limit inference.

A post-hoc selector that keeps the exact left-associated expression and expands only right-nested ones would score 59/72 on these same observations. It is a replay chosen after seeing the results. Do not treat it as a tested policy. A fresh evaluation should balance answer signs within each syntax, include longer expressions, test retention under further edits and freeze the policy before scoring. For these three-leaf tasks an exact evaluator on a faithful record already solves all 72.

## Method

The model was Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with its existing Repair LoRA. No training, weight edits, hidden-state injection, retrieval, tools at inference, or updates to the user's running chat. A private llama.cpp b13710 server ran with CPU computation, four threads, 1,536 context and one slot. We used single-token A/B probabilities, biasing both labels by +60 with top two post-sampling probabilities, seed 739 and temperature 1. The reported answer is the larger of those two probabilities. The prompt closes the thinking block. This measures forced choice.

An earlier partial-GPU attempt disconnected at 193 calls. Its continuation timed out. We excluded that entire attempt and started the same panel from scratch on CPU. Each condition has 72 requests, 44 evaluated tokens per request plus one output token, with prefix caching disabled. Shorter prompts have one more period of padding, a possible nuisance. There are only 168 distinct prompts among 360 calls. The independent material consists of 18 designed pairs with some overlapping numbers. Both A/B orders repeat each member.

### What the model received

Each history is a three-leaf subtraction. All conditions show a concrete expression. The scorer compares its answer with the sign of the original history. Lossy formats can change the question. The task is deliberately adversarial and no evaluator downstream can recover distinctions absent from the record in general.

* **Bag** sorts the three numbers and left-associates them. **Repeat** sends that same prompt again.
* **List** preserves order and always left-associates.
* **Tree** preserves the exact parentheses.
* **Signed** writes x−y−z or x−y+z as appropriate. This deterministic compilation uses the structure before it is lost. It does not evaluate the sign.

The order pairs differ by reversal. The grouping pairs differ only by parentheses. A third family called control in the code changes both order and grouping. Inspection shows that the list also changes the second member's answer there. We report it as mixed and make no claim that it is a protected control. A separate post-hoc preservation analysis splits the 48 left-associated requests from the 24 right-associated ones. These are selected cases in which every right-nested answer flips under left association. They do not estimate everyday frequencies.

### What this tests

The interventions act on the input record outside Qwen. The signed rule is the three-leaf instance of sign propagation. This panel does not query later edits or exercise the longer-tree probe algorithm. Direct exact evaluation is sufficient for these problems. The [record interface](record.py) matters when an agent still needs to handle a future edit. A stronger follow-up would compare the tree and signed record plus endpoint hints on longer held-out histories with genuinely delayed edits, against an exact evaluator and a literal cache at equal serialized cost.

Related work includes Gallant and Okaywe on [binding and sequence representation](https://arxiv.org/abs/1501.07627) and Csákány and Waldhauser on [subtraction spectra](https://www.math.u-szeged.hu/~twaldha/cikkek/2000_2.pdf). No neural binding mechanism is inferred here.

## Audit and reproduction

Run `python audit.py` here with Python 3.12 to regenerate the seeded panel and rescore the compact [choices](choices.csv). Rows are aligned to `panel()` in pilot.py. Columns store probability B, evaluated tokens and added padding characters.

A fresh Windows run requires your own local model and compatible adapter. Set ATG_LLAMA_BIN to the directory with llama-server.exe, ATG_GGUF to the first model shard, and ATG_ADAPTER to the adapter. Use `python -I pilot.py cpu fresh-run` from this directory. Use a new output directory when changing any setting. The supplied CPU launcher is a portable extraction of the local harness with paths parameterized and unused modes removed. Numerical results may vary across implementations. No server or model is needed for the saved audit.
