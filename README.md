# AI model evaluation portfolio
Personal research case study: structured evaluation of AI responses, visual quality and instruction compliance.

## Evaluation principles
Separate acceptance, completion, technical validity, visual quality and runtime. Compare outputs with an explicit rubric and preserve evidence of failures. A model that refuses or cannot complete a task is not assigned a fabricated quality score. Newer models are not assumed superior.

## Example: December 22 visual workflow
One session declined a reference-image task before reading the kit. A later session reported a draft with 116 of 130 layers and a format-check pass. I rejected the visual result. No final export was approved. This is a session observation, not a controlled model comparison or evidence of a global policy change.

The key lesson is that a detailed completion report and format check can coexist with poor output quality. Stop rather than spend resources refining an unacceptable foundation.

## My role and AI involvement
I selected tasks, supplied constraints, reviewed outputs, challenged conclusions and approved stop/go decisions. AI assistants produced implementation and comparison drafts and helped structure evaluation notes. Ratings are collaborative internal judgments, not independently validated professional labels.

## Evidence and limits
See `evaluation-template.md` for a reusable evaluation record. The example is summarized from the project discussion and internal charter; original artwork, personal account details and private conversation logs are not included. No claim of professional annotation experience, model training, or general model ranking is made.

## Archived synthetic evaluation exercise (R6)
[`examples/sandbox_r6.py`](examples/sandbox_r6.py) and its [saved results](examples/sandbox_r6_results.json) are original artifacts from the earlier workflow research, included here because they demonstrate regression evaluation and negative controls. Six synthetic cases cover currency rounding, empty inputs, boundaries, Unicode, negative numbers and dynamic dispatch. Historical results record 4/10 assertions passing before predetermined patches and 10/10 after them; dropping the requirement fails its preservation checks. These are tests of fixed fixtures, **not independent LLM outputs or model performance scores**. The script executes only its hardcoded source fixtures via `exec`; never substitute untrusted code. Running it overwrites the adjacent result file. No rerun was performed for this release. Python standard library only. No open-source license has been assigned.
