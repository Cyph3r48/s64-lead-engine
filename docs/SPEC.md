<!-- Generated from S64_Lead_Engine_Software_Specification.docx (v2.0, 21 Sep 2026).
     The .docx is the owner's source; this file exists so every factory agent can read it.
     Regenerate rather than hand-editing. -->

# S64 Lead Engine Software Specification

Jev integration and factory implementation requirements

Prepared for Structured64 and Forge  |  Version 2.0  |  21 September 2026

Status  Revised build specification with pilot acceptance pending

Build the evidence-backed lead engine with an optional TypeSafe Jev decision service. Begin with review classification, retain deterministic scoring, and require measured quality and cost results before active rollout.

# Jev assessment and integration decision

Recommendation: add a provider-neutral decision service with a TypeSafe Jev adapter. Implement review classification first, run it in shadow mode, and promote only the tasks that meet the quality and economic gates below. This is an architectural improvement with a testable efficiency hypothesis; no S64 live benchmark or paid API test was performed for this revision.

The product described as JEV from Type Space is Jev from TypeSafe AI. TypeSafe describes it as a System One model that evaluates supplied context and returns typed decisions rather than prose. It complements the current extraction and generative components. [J1]

| <w:tcPr><w:tcW w:type="dxa" w:w="1152"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Primitive | <w:tcPr><w:tcW w:type="dxa" w:w="3456"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Vendor output | <w:tcPr><w:tcW w:type="dxa" w:w="5472"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Proposed S64 use |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="1152"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Noul | <w:tcPr><w:tcW w:type="dxa" w:w="3456"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Probability that a proposition is true | <w:tcPr><w:tcW w:type="dxa" w:w="5472"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Independent complaint tags on each review |
| <w:tcPr><w:tcW w:type="dxa" w:w="1152"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Choice | <w:tcPr><w:tcW w:type="dxa" w:w="3456"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Selected option, distribution and confidence | <w:tcPr><w:tcW w:type="dxa" w:w="5472"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Page purpose or evidence route with an unknown option |
| <w:tcPr><w:tcW w:type="dxa" w:w="1152"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Score | <w:tcPr><w:tcW w:type="dxa" w:w="3456"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Position on an ordered rubric, distribution and confidence | <w:tcPr><w:tcW w:type="dxa" w:w="5472"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Optional complaint severity experiment; excluded from MVP lead points |

The three question forms are documented by TypeSafe. Multiple questions can share one state, but their answers do not feed one another within the request. S64 must compose outcomes in code. [J2]

## Why the specification improves

The existing specification already uses deterministic detectors and scoring correctly. Its repeated semantic review calls are the best candidate for Jev. A distinct decision interface avoids forcing a decision model into the text-generation contract, preserves a local-only deployment path, and makes model cost and classification accuracy measurable per task. Jev must not add extra calls where existing code already resolves the question.

| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Task | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Version 2 approach | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Release scope |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Review complaint classification | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Jev Noul per tag and review; baseline classifier retained | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>First pilot |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Ambiguous page purpose | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Choice over booking, contact, information and unknown | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>After review pilot |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Claim and evidence consistency | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Advisory check against supplied evidence | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Shadow initially |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Identity resolution and primary qualifier | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Existing corroboration rules; ambiguous cases reviewed | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>No model override |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Lead score and service mapping | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Existing fixed rules and reason templates | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Deterministic |
| <w:tcPr><w:tcW w:type="dxa" w:w="2520"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Campaign drafting and irregular extraction | <w:tcPr><w:tcW w:type="dxa" w:w="5688"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Existing LLM and extraction adapters | <w:tcPr><w:tcW w:type="dxa" w:w="1872"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retained |

## Verified capability and cost snapshot

As checked on 21 September 2026, the model page lists jev-1.13.0 at $0.042 per million input tokens with free output tokens. It is text-only. Published limits are 64k tokens overall, 32k for state plus the longest question, 250,000 tokens per second and 1,200 requests per minute; TypeSafe says rate limits can change. Pin the tested version, because aliases can move. [J3]

Illustration only: 10,000 review evaluations averaging 2,000 billed input tokens total 20 million tokens, or $0.84 at that listed rate. This excludes collection, retries, fallback calls, storage, infrastructure, manual review and implementation. Actual billed usage must drive the comparison. The vendor’s speed and cost comparisons are not S64 performance promises.

Adoption is justified only when reviewed lead quality is preserved and the measured saving exceeds integration and operating overhead. At low volume, savings may be small because discovery and browser work can dominate campaign cost. Keep Jev optional so the engine can launch without vendor access.

## Revision scope

This version replaces specification 1.1 dated 17 September 2026. It preserves the modular monolith, Structured64 first release, MCA roadmap, evidence model, one primary qualifier, REST and MCP interfaces, original point weights and publication threshold. It adds decision contracts, task-specific policies, persistence, evaluation gates and rollout controls throughout. New thresholds are proposed engineering defaults, not validated accuracy claims. Production acceptance remains pending.

# Specification map

| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Area | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Sections |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Product | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Purpose, goals, users, principles and product boundary |
| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Implementation | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Architecture, agents, packs, schemas, evidence and provider contracts |
| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Jev | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Decision service, policies, evidence binding, fallbacks and evaluation |
| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Delivery | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>REST, MCP, persistence, workers, scoring and vertical packs |
| <w:tcPr><w:tcW w:type="dxa" w:w="1944"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Acceptance | <w:tcPr><w:tcW w:type="dxa" w:w="8136"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Quality, tests, security, operations, phases and work packages |

# Document purpose

This document defines the first production version of the S64 Lead Engine. Forge should use it as the product and engineering contract for estimation, implementation, testing, and acceptance. The system will turn a campaign objective into evidence-backed business leads that can be consumed through a REST API, an MCP server, or export files.

The recommended first release is a modular monolith with separate worker processes, PostgreSQL, object storage, and a provider-neutral model gateway. It will ship one complete Lead Pack for Structured64. The MCA Lead Pack will follow after the core pipeline has produced reliable evidence and disposition feedback in production. Version 2.0 adds a separate decision gateway with optional Jev support and explicit baseline operation.

# Executive summary

S64 Lead Engine is a configurable lead intelligence service. A user describes the businesses they want and why those businesses may be a fit. The system converts that request into a versioned campaign specification, discovers candidate businesses, resolves duplicates, examines permitted public sources, records evidence, derives signals, scores the candidates, and delivers explainable lead records.

The operating method is buyer first and evidence driven. The strategist defines who should receive the lead, identifies one observable primary qualifier for the campaign, names the permitted source that can prove it, and sends only qualifying candidates into deeper analysis. Additional observations improve ranking and service matching; they do not become hidden eligibility gates. Borderline evidence goes to review instead of being guessed into a positive or negative result.

The product must separate observed facts from business interpretations. A scraper may establish that a website publishes closing time at 5 PM or that no supported chat widget was detected during a bounded crawl. A Lead Pack may interpret those observations as an after-hours lead-capture opportunity. The system must never present an inference as a sourced fact.

The first Lead Pack targets prospects for Structured64's AI automation services. Each accepted lead includes the business name, address, phone, website, published opening hours when available, selected dated public reviews when permitted, website capability observations, evidence, a score, and reason codes. Initial signals include missing chat, missing online booking, weak contact flow, mobile usability problems, and reviews that describe missed calls, scheduling problems, slow response, or poor follow-up. Review semantics may use Jev after task evaluation; collected facts and final lead scores remain independently controlled.

The same engine will later support MCA prospect research. That pack will look for public business activity signals such as hiring, expansion, new locations, permits, large projects, and selected financing filings. It will not claim that a business needs money, is distressed, qualifies for financing, or has an MCA unless an authorized source explicitly establishes that fact.

# Product goals

1.  Convert a plain-language lead request or exact configuration into a validated campaign specification.

2.  Discover and deduplicate operating business candidates from configurable sources.

3.  Extract Structured64 MVP fields from the business's own website and permitted public sources.

4.  Preserve source-level evidence and provenance for every material observation and score reason.

5.  Distinguish confirmed values, confirmed absence, not found, conflicting evidence, and extraction failure.

6.  Apply deterministic rules before using a model, and use models only where semantic interpretation adds value.

7.  Support OpenAI, Anthropic, and local Ollama models through one internal contract.

8.  Expose campaign and lead operations through REST and MCP without duplicating business logic.

9.  Process campaigns asynchronously with bounded retries, idempotency, budgets, and per-domain rate limits.

10.  Capture call-center or sales dispositions so future scoring versions can be evaluated against outcomes.

11.  Require one observable primary qualifier per campaign, with an explicit evidence source and borderline-review rule.

12.  Provide a clear path from the Structured64 MVP to an MCA Lead Pack without changing the core data model.

13. Add Jev for bounded semantic decisions while preserving deterministic evidence checks, scoring and local-only operation. Measure value before enabling each task.

# Non goals for the first release

The engine will not send email, place calls, send text messages, or run autonomous outreach.

It will not buy data, bypass authentication, evade access controls, defeat CAPTCHAs, or ignore source terms.

It will not make credit decisions, underwriting decisions, funding offers, or lender matches.

It will not infer financial distress, protected traits, personal wealth, or other sensitive personal attributes.

It will not promise universal scraping. Sources that block access or prohibit collection will be skipped and recorded.

It will not train a custom machine-learning model in the MVP.

It will not provide a visual workflow builder, plugin marketplace, or general-purpose browser agent.

It will not create ad campaigns, ad creative, property-image renderings, personalized microsites, outreach assets, lead pricing, or media-spend decisions.

It will not deeply research every discovered candidate. Expensive work is reserved for candidates that pass cheaper gates.

It will not estimate literal website age from appearance. It may record defensible indicators such as domain dates, copyright year, detected technology, and observable design issues.

# Users and primary workflows

## Campaign operator

The operator creates a campaign in guided or exact mode, reviews the generated campaign specification, starts a run, monitors cost and progress, reviews leads, exports results, and records corrections.

## Sales or call center user

The user retrieves an approved lead list, sees the evidence behind each reason, records dispositions, and respects suppression instructions. The MVP does not require a full call-center user interface; these operations may be performed through the host application or API.

## Host application or AI agent

The client creates campaigns, starts runs, queries leads, fetches evidence, and records dispositions through REST or MCP. Both interfaces invoke the same application services and authorization rules.

## Administrator

The administrator configures tenants, credentials, provider policies, source policies, quotas, retention, Lead Pack versions, and audit access.

# Product principles

## Evidence before conclusions

Every scored reason must resolve to one or more observations. Each observation must resolve to captured provenance. If evidence is missing, the signal is unknown and contributes no positive points unless a Lead Pack explicitly defines a safe alternative.

## Deterministic detection before model inference

HTML, script URLs, links, metadata, browser measurements, and normalized opening hours should be processed with code. Models handle ambiguous classification, review themes, campaign drafting, and summarization. This reduces cost and makes results easier to test.

## Bounded autonomy

The strategist may propose a campaign specification but may not start collection until the specification validates and the caller authorizes the run. Agents operate within source allowlists, crawl limits, time limits, token limits, and cost limits.

Collection authorization never authorizes an external message or paid action. Any downstream system that contacts a person, publishes an advertisement, orders a postcard, buys data, or spends media budget requires its own policy checks and an explicit human approval.

## One primary qualifier

Each campaign defines one cheap, observable condition that determines whether a candidate proceeds to deeper inspection. The Lead Pack names the allowed evidence source, the passing state, and how to handle borderline evidence. Other signals may rank a qualified candidate, but they must not silently become additional eligibility filters. A new qualifier requires a new campaign or pack version so its effect can be measured.

## Packs configure the engine

Vertical behavior belongs in Lead Packs. Shared discovery, crawling, evidence, identity resolution, scoring execution, API, and storage stay in the core.

## Unknown is a valid result

The engine must not turn an unavailable page, blocked request, or incomplete crawl into a negative fact. UNKNOWN, NOT_FOUND, ABSENT, PRESENT, and CONFLICTING are separate states.

# Method alignment and product boundary

The source method has a reusable loop: define the buyer, find an observable signal, collect evidence, qualify without guessing, deliver the result, and learn from the outcome. S64 Lead Engine implements that loop for business lead intelligence. It does not absorb every execution system described in the source material.

| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Source method | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>S64 Lead Engine responsibility | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Separate or later system |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Digital product demand research | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>A future Demand Research Lead Pack could collect permitted public language, source URLs, dates, engagement, repeated questions, and buyer themes. | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Creative generation, ad-account operation, conversion tracking, retargeting, and media spend are outside the business-lead MVP. |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Visible property or business need | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>The core can discover candidates, verify one visual or public-data qualifier, retain imagery provenance, flag borderline cases, and publish an evidence-backed lead through a future Property Signal Lead Pack. | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Image editing, personalized property pages, postcards, email, text messages, and quote capture require separate rendering, landing-page, and outreach services. |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Selling leads to service businesses | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>The Structured64 pack already discovers local businesses; future delivery rules may match leads to approved territories and prevent duplicate sale when commercial policy requires it. | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Prospecting lead buyers, producing sales collateral, contracting, pricing, exclusivity, billing, and the customer dashboard are commercial application features. |

The first release remains business first. It supports Structured64 prospecting and the MCA roadmap. The Lead Pack boundary leaves room for demand-research and property-signal products without forcing consumer profiles, image generation, ad buying, or outreach into the core data model.

# System context

| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Component | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Responsibility |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Host application and REST or MCP | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Tenant-scoped commands and queries |
| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Application services and PostgreSQL queue | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Campaign orchestration, policy and durable jobs |
| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Workers and providers | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Discovery, native browser checks, ScrapeGraphAI, generative models and optional Jev |
| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>PostgreSQL and object storage | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Evidence, decisions, signals, scores and immutable snapshots |
| <w:tcPr><w:tcW w:type="dxa" w:w="3168"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Delivery services | <w:tcPr><w:tcW w:type="dxa" w:w="6912"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Lead queries, exports and disposition feedback |

The API process accepts commands and serves queries. Worker processes claim durable jobs from PostgreSQL with FOR UPDATE SKIP LOCKED. This avoids an additional queue service in the MVP while supporting retries and horizontal worker scaling. A managed queue may replace the PostgreSQL queue when measured throughput or operational needs justify it.

# Core architecture

## Recommended implementation shape

Python 3.12 service using FastAPI, Pydantic, SQLAlchemy, and Alembic.

PostgreSQL 16 or later as the system of record and initial durable job queue.

S3-compatible object storage for raw HTML, screenshots, response bodies, and large evidence artifacts.

Playwright Chromium workers for JavaScript-rendered pages and mobile checks.

ScrapeGraphAI behind a narrow adapter. The adapter may call the managed v2 API or an approved self-hosted implementation.

Provider-specific model adapters behind a shared JSON Schema contract.

One deployable codebase with separate api, worker, and mcp process commands.

The factory should not split the MVP into microservices. Module boundaries and durable events are sufficient until independent scaling or ownership becomes a measured requirement.

## Processing funnel

1.  Plan defines the recipient, lead hypothesis, primary qualifier, permitted proof source, delivery fields, and limits.

2.  Approve requires the operator to accept the validated specification before collection begins.

3.  Discover gathers lightweight candidate records.

4.  Resolve canonicalizes websites, phones, addresses, and possible duplicates.

5.  Qualify evaluates the one campaign primary qualifier and routes borderline evidence to review.

6.  Inspect fetches selected pages and executes deterministic detectors.

7.  Enrich uses permitted external sources and semantic extraction where necessary.

8.  Prove stores observations with immutable evidence references.

9.  Score executes the pinned Lead Pack scoring version.

10.  Review routes low-confidence or conflicting leads to QA when configured.

11.  Publish creates an immutable lead snapshot for delivery.

12.  Learn records dispositions and outcome metrics without silently changing historical scores.

## Decision architecture

Keep a separate DecisionService and DecisionProvider contract beside the generative ModelProvider. Review Intelligence calls DecisionService; the existing strategist calls ModelProvider. No extra microservice is required. Persist evidence before inference and record decisions before deriving signals. Jev is a hosted optional dependency, not a crawler, orchestrator or database.

# Agent definitions

An agent is an application role with a strict input schema, output schema, tool allowlist, budget, and audit trail. Agents do not own persistence or call one another directly. The campaign orchestrator schedules their jobs and validates all outputs.

## Lead Strategist Agent

Purpose: Convert a guided request into a draft Campaign Specification and select a compatible Lead Pack.

Inputs: tenant, intended lead recipient, offer or service, objective, geography, industries, exclusions, volume target, delivery fields, optional budget, optional pack selection.

Outputs: validated draft Campaign Specification, buyer and lead hypothesis, one observable primary qualifier, permitted proof source, delivery definition, assumptions, unresolved questions, and estimated work class.

Tools: Lead Pack catalog and schema validation only. It does not browse or start runs.

Guardrails: It must preserve explicit user constraints, may not invent consent, and may not expand collection to sensitive data. It must reject a qualifier that cannot be observed from an approved source. It marks uncertainty for review instead of adding filters or guessing. Exact mode bypasses interpretation and validates the caller's configuration.

## Discovery Agent

Purpose: Use enabled discovery adapters to produce inexpensive candidate records.

Inputs: Campaign Specification, adapter policy, source budget, cursor.

Outputs: candidate name, address, phone, website, industry hints, discovery source, discovery URL, and source timestamp.

Tools: configured search, directory, registry, sitemap, or file-import adapters.

Guardrails: It stops at the requested volume or budget and stores the source for every candidate.

## Identity Resolver

Purpose: Match candidates to canonical business entities and avoid duplicate work.

Inputs: candidate fields and existing entity index.

Outputs: new entity, exact match, probable match, or manual-review result with reason codes.

Method: exact normalized domain and phone matches first; normalized address and business-name similarity second. Fuzzy matches above the merge threshold require corroborating fields. Ambiguous candidates remain separate and are linked as possible duplicates.

## Site Inspector

Purpose: Inspect the business's own website using a bounded crawl.

Inputs: canonical website, allowed paths, page and byte limits, detector set, viewport policy.

Outputs: page artifacts and observations for identity, hours, chat, booking, contact forms, mobile behavior, technology indicators, and freshness indicators.

Method: inspect robots.txt and sitemap.xml, prioritize home, contact, service, booking, appointment, location, about, and FAQ pages, and avoid low-value archives or blogs unless the pack requests them.

## Review Intelligence Agent

Purpose: Collect and classify permitted dated public reviews.

Inputs: entity identity, enabled review-source adapters, date window, maximum review count, issue taxonomy.

Outputs: immutable review text when storage is permitted, rating when present, review date, source URL, retrieval date, and separate semantic classifications.

Guardrails: Store only what source terms and policy permit. When full-text retention is not allowed, store a short evidence excerpt or source pointer and derived tags according to policy. The model may classify text but may not rewrite the verbatim field.

## Signal Analyst

Purpose: Convert observations into versioned signals.

Inputs: evidence-backed observations and Lead Pack signal rules.

Outputs: signal state, value, confidence, reason code, evidence IDs, detector or prompt version, and timestamp.

Guardrails: No evidence ID means no material signal. Conflicting observations produce a conflict state or deterministic resolution record.

## Opportunity Matcher

Purpose: Map verified signals to services defined by a Lead Pack.

Inputs: signals and pack service mappings.

Outputs: recommended service codes and factual explanation fragments.

For Structured64, examples include AI voice receptionist for repeated missed-call evidence, booking automation for a missing online booking path, and website concierge for missing chat. These are sales hypotheses, not promises of business impact.

## Scoring Agent

The scoring component is a deterministic rules engine, not an LLM. It evaluates a pinned scorecard against current signals, caps category totals, applies exclusions and confidence thresholds, and writes a complete score breakdown.

## Quality Reviewer

Purpose: Apply deterministic QA and optional model-assisted contradiction checks before publishing.

Inputs: lead snapshot candidate, required-field policy, evidence graph, and QA sampling policy.

Outputs: pass, fail, or manual review; issue codes; and remediation jobs.

## Decision Evaluator

Purpose: assess permitted evidence against a pinned bundle of narrow questions. Inputs are evidence IDs, normalized text, task and policy versions. Outputs are typed decisions, probability metadata and policy recommendations. It has no browser, outbound messaging, database administration, money-spending or arbitrary tool privileges. The orchestrator owns retries and transitions.

# Lead Packs

A Lead Pack is a versioned, signed configuration bundle. It defines a vertical without changing core code. Packs live in the repository for review and are copied into the database at release time.

## Required pack contents

pack.yaml

campaign.schema.json

lead.schema.json

qualification.yaml

signals.yaml

scorecard.yaml

detectors.yaml

sources.yaml

compliance.yaml

prompts/

strategist.txt

review_classifier.txt

evidence_summarizer.txt

fixtures/

positive/

negative/

conflict/

## Pack metadata

id: structured64-local-business

version: 1.1.0

status: draft

core_compatibility: ">=1.0,<2.0"

default_model_policy: balanced

default_primary_qualifier: verified_business_website

required_fields:

- business.name

- business.website

- business.phone

publish_threshold: 55

manual_review_band: [45, 54]

## Pack rules

Versions are immutable after activation.

Campaigns pin a pack version and scoring version.

A new version must pass its fixtures and migration checks before activation.

Re-scoring creates a new score record and lead snapshot; it never overwrites a delivered score.

Secrets and tenant-specific credentials are not stored in a pack.

Source policy may tighten globally or per tenant regardless of pack settings.

qualification.yaml defines the allowed primary qualifiers, evidence coverage, pass state, borderline state, and cost class. A campaign selects exactly one.

Scoring signals do not become qualification gates unless a new pack version says so explicitly.

Signals and scores may use only evidence permitted by the campaign and pack. Reusing an observation from another campaign or pack requires a current, allowed source and fresh validation.

## Decision configuration

For Structured64 pack 1.1.0 add decisions/review_questions.json, decisions/policy.yaml, decisions/evaluation_manifest.json and decision fixtures. Pin question definitions, thresholds, permitted providers, fallback triggers, language support and promotion evidence by hash. Keep original scoring weights unchanged. Pack 1.0.0 remains loadable; never edit an activated pack.

# Campaign specification

{

"name": "Structured64 Colorado Springs",

"mode": "guided",

"lead_pack": {

"id": "structured64-local-business",

"version": "1.1.0"

},

"recipient": {

"type": "structured64_sales",

"offer": "ai_automation_services"

},

"target": {

"business_type": "local_service_business",

"geographies": ["Colorado Springs, CO"],

"industries": ["HVAC", "plumbing", "roofing", "dentistry", "med spa", "auto repair"],

"excluded_industries": []

},

"qualification": {

"primary": "verified_business_website",

"required_state": "PRESENT",

"borderline_action": "MANUAL_REVIEW"

},

"requirements": {

"must_have_website": true,

"must_have_phone": true,

"operating_status": ["active", "unknown"]

},

"limits": {

"candidate_limit": 1000,

"published_lead_limit": 250,

"max_pages_per_site": 12,

"max_reviews_per_source": 20,

"max_run_cost_usd": 100,

"max_decision_cost_usd": 5,

"max_shadow_cost_usd": 2

},

"sources": {

"enabled": ["configured_discovery", "business_website", "permitted_reviews"]

},

"delivery": {

"minimum_score": 55,

"include_manual_review": false

},

"decision_policy": {

"mode": "shadow",

"policy_id": "s64-review-pilot-1",

"question_bundle_version": "1.0.0",

"provider": "typesafe",

"model": "jev-1.13.0",

"fallback_policy_id": "s64-review-baseline-1"

}

}

All limits are server-capped. The server returns validation errors for unsupported source, pack, geography, or budget combinations before creating jobs.

The campaign stores the intended lead recipient and offer context for strategy and later outcome analysis. Those fields do not authorize outreach. The selected primary qualifier is immutable for a run; changing it creates a new campaign version.

Add decision_policy with mode (disabled, shadow or active), policy_id, question_bundle_version, provider, model and fallback_policy_id. Add max_decision_cost_usd and max_shadow_cost_usd as sub-budgets inside max_run_cost_usd. Resolve and pin all references when creating the run. Reject a hosted provider under private_local. Defaults for existing campaigns are mode=disabled; do not silently opt them into hosted processing.

# Canonical data schemas

## Business entity

{

"entity_id": "biz_01J...",

"tenant_id": "ten_01J...",

"legal_or_display_name": "Peak Plumbing",

"normalized_name": "peak plumbing",

"website": "https://peakplumbing.example",

"registrable_domain": "peakplumbing.example",

"phone_e164": "+17195550100",

"address": {

"line1": "100 Example Ave",

"locality": "Colorado Springs",

"region": "CO",

"postal_code": "80903",

"country": "US"

},

"status": "active",

"created_at": "2026-09-17T18:00:00Z",

"updated_at": "2026-09-17T18:00:00Z"

}

## Observation and provenance

{

"observation_id": "obs_01J...",

"entity_id": "biz_01J...",

"field": "site.chat_widget",

"state": "ABSENT",

"value": false,

"confidence": 0.96,

"source": {

"source_type": "business_website",

"url": "https://peakplumbing.example/",

"retrieved_at": "2026-09-17T18:02:11Z",

"published_at": null,

"content_hash": "sha256:...",

"artifact_id": "art_01J..."

},

"method": {

"kind": "detector",

"name": "chat_vendor_detector",

"version": "1.2.0"

},

"locator": {"type": "html_selector", "value": "script[src]"},

"evidence_excerpt": "No configured chat vendor signatures found across 8 eligible pages",

"created_at": "2026-09-17T18:02:19Z"

}

ABSENT is allowed only when the detector completed the pack's defined coverage. A failed or partial crawl yields UNKNOWN.

## Review

{

"review_id": "rev_01J...",

"entity_id": "biz_01J...",

"source_name": "permitted_review_source",

"source_url": "https://reviews.example/item/123",

"review_date": "2026-08-14",

"retrieved_at": "2026-09-17T18:05:00Z",

"rating": 2,

"verbatim_text": "Called three times and nobody answered.",

"retention_mode": "full_text_permitted",

"content_hash": "sha256:...",

"classifications": [

{"code": "missed_call", "confidence": 0.94, "model_run_id": "mdl_01J..."}

]

}

## Signal

{

"signal_id": "sig_01J...",

"entity_id": "biz_01J...",

"campaign_id": "cmp_01J...",

"code": "after_hours_capture_gap",

"role": "ranking_signal",

"state": "PRESENT",

"value": true,

"confidence": 0.92,

"evidence_ids": ["obs_hours", "obs_chat", "obs_booking"],

"rule_version": "structured64-signals-1.0.0",

"observed_at": "2026-09-17T18:06:00Z",

"expires_at": "2026-10-17T18:06:00Z"

}

## Score and published lead

{

"lead_id": "lead_01J...",

"snapshot_version": 1,

"campaign_id": "cmp_01J...",

"entity_id": "biz_01J...",

"score": 78,

"scorecard_version": "structured64-1.0.0",

"breakdown": [

{"category": "automation_gap", "reason": "no_chat_detected", "points": 7, "signal_id": "sig_chat"}

],

"recommended_services": ["ai_voice_receptionist"],

"quality_status": "approved",

"evidence_status": "complete",

"published_at": "2026-09-17T18:07:00Z"

}

## Disposition

{

"lead_id": "lead_01J...",

"event": "qualified_conversation",

"occurred_at": "2026-09-19T15:30:00Z",

"actor": "call_center_import",

"external_reference": "dialer-88421",

"notes": null,

"idempotency_key": "dialer-88421-qualified"

}

Allowed disposition codes are pack-independent and versioned: attempted, connected, wrong_number, do_not_contact, not_interested, qualified_conversation, appointment_set, application_started, converted, and invalid_lead. Packs may add namespaced outcome codes.

## Decision record

Add decision_runs for invocation metadata and decision_answers for typed results. Each answer records question_id, primitive, probability_yes OR choice and probabilities OR score and legend; confidence is nullable and null for Noul. Store policy_outcome ACCEPT_POSITIVE, NOT_SUPPORTED, ABSTAIN, ROUTE_REVIEW or ERROR separately from observation state. decision_evidence links answers to the exact review or observation inputs. Add decision_id, task_policy_version and confidence_kind to derived review classifications and signals.

Illustrative schemas above omit some operational fields. The score example shows only one breakdown line; an actual snapshot must contain every reason and its capped total must equal score. Review and signal confidence examples are legacy fields, not interchangeable with Jev confidence.

# Evidence and provenance requirements

1.  Store the final URL after redirects, retrieval time, HTTP status, content type, content hash, and fetch method for each artifact.

2.  Keep raw artifacts in object storage under tenant-scoped keys. Encrypt them and reference them by opaque IDs.

3.  Record the extractor, detector, prompt, model, and schema versions used to create every derived observation.

4.  Preserve verbatim material separately from classifications and summaries.

5.  Use UTC for system timestamps. Preserve a source's stated date and timezone separately when available.

6.  Never claim absence unless the detector completed its required scope. Store coverage details with the observation.

7.  Resolve conflicts by source priority and recency rules in the pack. Keep all original observations and write the resolution reason.

8.  Expire volatile signals. Website capability observations default to 30 days; pack configuration may choose a shorter interval.

9.  Generate a lead evidence graph so the primary qualification decision and every score line can be followed to a signal, observation, artifact, and source URL.

10.  Record the qualification rule version, evaluated state, coverage, evidence IDs, and review decision separately from the later score.

11.  Exports include source URLs and observed dates but do not expose raw artifacts by default.

12. A semantic decision adds interpretation, never source proof. Store source input hashes, permitted excerpts and question versions so a reviewer can reproduce the context. A low complaint probability means this text does not support the complaint, not that the business never has that problem.

# ScrapeGraphAI integration

ScrapeGraphAI is a web intelligence adapter, not the orchestrator or system of record. Its current documentation exposes scrape, extract, search, asynchronous crawl, monitor, schema, SDK, and MCP capabilities. The adapter must isolate those changing vendor surfaces from the core.

## Adapter contract

class WebIntelligenceProvider(Protocol):

async def scrape(self, request: ScrapeRequest) -> ScrapeResult: ...

async def extract(self, request: ExtractRequest) -> ExtractResult: ...

async def start_crawl(self, request: CrawlRequest) -> ExternalJob: ...

async def get_crawl(self, job_id: str) -> CrawlStatus: ...

## Required behavior

Accept URL, allowed domains, page limit, timeout, output schema, and rendering mode.

Return normalized content, discovered URLs, status, provider request ID, usage, and errors.

Store the provider name and provider request ID on each artifact.

Convert provider output into internal observations only after JSON Schema validation.

Apply internal URL allowlists, robots policy, and budget limits even if the provider supports broader crawling.

Retry provider throttling and transient server failures with exponential backoff and jitter.

Do not retry permanent policy, authentication, validation, or unsupported-source failures.

Provide a mock implementation for deterministic tests without consuming credits.

## Deployment choices

The factory must implement the adapter so a tenant can select scrapegraph_managed, scrapegraph_self_hosted, or native_playwright. The self-hosted option requires an engineering spike because the open-source project and managed v2 API may differ in supported operations and release cadence. Open-source software removes a license fee, not infrastructure, browser, proxy, storage, or model costs.

## When to use ScrapeGraphAI

Use it for schema-directed extraction from irregular pages, prioritized multi-page crawling, and difficult content normalization. Use native HTTP and Playwright detectors for stable fields and vendor signatures. Do not send a page to a model merely to detect a known script URL or link pattern.

# Model provider abstraction

The application owns prompts, JSON Schemas, validation, retry policy, and audit records. Provider adapters translate the internal request to OpenAI, Anthropic, or Ollama.

## Internal contract

class ModelProvider(Protocol):

async def generate_structured(

self,

*,

task: str,

messages: list[Message],

schema: dict,

tools: list[ToolDefinition] | None = None,

policy: ModelPolicy,

idempotency_key: str,

) -> StructuredModelResult: ...

StructuredModelResult contains parsed data, raw provider metadata, provider and model IDs, token or usage counts when available, latency, finish status, safety refusal details, and an error classification. Provider-native chain-of-thought or hidden reasoning is never stored.

## OpenAI adapter

Use the Responses API with Structured Outputs or strict function tools where supported. Model IDs are deployment configuration, not hard-coded pack data. Capture the response ID and usage. The provider adapter must handle refusal, incomplete, and tool-call states explicitly.

## Anthropic adapter

Use the Messages API with output_config.format for JSON Schema output and strict: true for tool definitions where supported. Keep schemas modest and provider-compatible. Capture the message ID and usage. Do not combine incompatible provider features in one request.

## Ollama adapter

Call the local Ollama API with a configured model and JSON Schema in the format field. Validate the returned JSON with the same Pydantic model used for hosted providers. Tool calling is optional by task and model capability. Local model availability does not weaken validation or evidence rules.

## Provider selection policy

policies:

economical:

preferred: ollama

fallback: [openai, anthropic]

balanced:

preferred: openai

fallback: [anthropic, ollama]

private_local:

preferred: ollama

fallback: []

Fallback is allowed only for retryable provider failures. It must not silently change providers when a tenant requires local-only processing. The result records the provider actually used. Tenant quotas cap requests, tokens, concurrency, and estimated cost.

## Prompt management

Prompts are versioned files in the relevant Lead Pack.

Production prompts are immutable by version and included in model-run audit records by content hash.

Prompt inputs contain evidence excerpts and normalized facts, not unrestricted raw browsing context.

All structured responses are schema-validated and rejected on unexpected fields.

Model confidence is advisory. Deterministic corroboration and QA rules control publication.

## Generative and decision capability separation

ModelProvider remains responsible for drafting, summarization and schema-directed generation. DecisionProvider handles TypeSafe typed evaluation. A baseline decision adapter may call ModelProvider and normalize labels, but must mark probability metadata unavailable when a provider supplies only self-reported confidence. Decision policies must never invent calibrated distributions. Semantic abstention fallback is governed by DecisionService rather than the transport-only fallback rule above.

# Jev decision service

The orchestrator calls DecisionService after source, identity, date and coverage checks have produced eligible evidence. The service loads the pinned question bundle, builds a bounded state, invokes a permitted provider, validates the response, and applies the task policy. Its return value is a recommendation record; application code controls every transition.

## Internal contract

class DecisionProvider(Protocol):

async def evaluate(

self, request: DecisionRequest

) -> DecisionResult: ...

DecisionRequest contains tenant_id, run_id, entity_id, task, task_version, state, state_hash, evidence_ids, question_bundle_id and hash, provider_policy_id, requested_model, deadline and internal idempotency_key. The key is an S64 deduplication key; do not assume vendor billing idempotency.

DecisionResult contains decision_id, status, typed answers, requested and returned model IDs, provider, SDK version, request ID when supplied, input and output usage, estimated cost, latency, input hash, question hash, threshold_policy_version, evidence IDs and recommendation. Status is OK, ABSTAIN, INVALID, TIMEOUT, PROVIDER_ERROR or POLICY_BLOCKED. Error states contain no fabricated probabilities.

## TypeSafe adapter

Use the typesafe-sdk Python package, AsyncTypeSafeClient and system_one. Store TYPESAFE_API_KEY as a server-side secret. Pin the SDK version after contract testing. The HTTP surface is POST https://api.typesafe.ai/v1/systemone with bearer authentication. Send state, model and questions; normalize answers into S64 types. [J4, J5]

Use jev-1.13.0 as the initial evaluation target, subject to account availability. A model change, question change or policy change requires a new evaluation and version. Store the returned model ID, reject an unexpected production version, and never silently move production to jev-latest.

## State construction and validation

Create one request per review with all applicable complaint questions. Do not mix businesses or tenants in one state. Batch transport concurrency within configured account limits.

State includes the permitted review text or excerpt, stable review ID, source URL, review date and minimal business context. Each question names the actual text field. Preserve source language; classify unsupported languages through an approved fallback or review.

Use an S64 default state budget of 4,000 tokens and 16 questions for the review task. These are application limits. Do not silently truncate a review; route oversized input to an approved segmentation path with recorded offsets or to review. Segmentation requires its own evaluation.

Validate exact question IDs, answer types, option sets, finite numbers, bounds, and distributions summing to one within 0.0001. Reject missing or extra answers and mismatched Score legends. Do not clamp invalid probabilities into valid results.

Keep returned probability distributions and Choice or Score confidence separate. Noul has no separate vendor confidence. Legacy confidence fields may expose an accepted positive probability only with confidence_kind=probability_yes and a decision_id. Never treat it as provider-independent calibrated accuracy.

Jev receives text only. Screenshot interpretation remains with an explicitly permitted vision-capable model; Jev may assess extracted DOM text but cannot be assigned the screenshot itself.

Choice and Score confidence summarizes the returned distribution; it is not proof that the factual classification is correct. Tune policies on reviewed S64 evidence rather than applying one shared confidence threshold to every provider. [J6]

## Review questions and evidence binding

The first bundle implements all existing tags: missed_call, long_hold, no_callback, slow_response, scheduling_problem, missed_appointment, poor_follow_up, after_hours_unavailable, quote_delay, intake_problem and repetitive_question. Each is a separate proposition so one review can support several tags. Questions must distinguish complaints from praise, negation, hypothetical statements and comments about other businesses.

Example question: Does review.text explicitly report that the reviewer called this business and the call was not answered? A positive answer requires a reported event involving the target business. Merely mentioning a telephone number, praising a returned call, or asking a hypothetical question is insufficient. Noul expresses the probability of this proposition; it is not complaint severity. [J7]

Bind each tag to its input review ID and permitted source artifact before the request. The model does not create provenance. The displayed reason must say that a dated review reports the issue; it must not assert a recurring operational failure from one review. Repeated evidence requires distinct, deduplicated reviews.

## Application policy for decisions

| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Condition | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>S64 action |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Missing, stale, blocked or disallowed evidence | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Do not call Jev. UNKNOWN or policy-blocked; no points. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Noul probability at least 0.90 | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Accept positive tag only if all evidence gates pass. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Noul probability at most 0.10 | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Mark tag NOT_SUPPORTED for this text; no claim of real-world absence. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Noul probability between 0.10 and 0.90 | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>ABSTAIN; one permitted fallback assessment or manual review. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Choice selected probability at least 0.90 and confidence at least 0.80 | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Accept route if known option and allowed by policy; otherwise abstain. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Conflicting source evidence or materially conflicting providers | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Manual review; do not select the more convenient answer. |
| <w:tcPr><w:tcW w:type="dxa" w:w="4680"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Score primitive | <w:tcPr><w:tcW w:type="dxa" w:w="5400"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Persist for shadow experiments only; no MVP score contribution. |

These are starting thresholds for the pilot. Noul probability thresholds, Choice confidence thresholds and LLM self-reported confidence are different quantities. Record a per-task, per-provider policy and promote only after evaluation. An abstained optional review tag contributes zero; it need not block a lead supported by other sufficient evidence. An unknown primary qualifier, required field or integrity check does block publication.

## Fallback and privacy policy

Decision modes are disabled, shadow and active. Disabled runs the existing baseline only. Shadow runs baseline plus Jev for comparison, with baseline alone affecting signals. Active lets validated Jev results affect the approved task. Policies are fixed at run creation and audited; emergency disable stops new Jev calls immediately.

Define separate fallback triggers: retryable vendor failure and semantic abstention. A valid low-confidence answer is not a transport error and must not be retried until a desired answer appears. Allow one approved generative or local classifier pass, evaluated against its own policy. If it cannot resolve the case, route to review. No available permitted fallback means UNKNOWN, never positive by default.

private_local prohibits TypeSafe and every other hosted model, including shadow calls. Use only local models or deterministic code. Check provider approval, outbound data categories, source-specific third-party processing permission and retention settings before serializing state. Remove reviewer names and unrelated personal details. Do not infer that permission to retain a review permits sending it to another provider.

## Failure recovery and limits

S64 proposed defaults: 10 second wall-clock deadline per assessment, at most two outbound attempts including SDK retries, and one fallback assessment. Implement one shared retry budget across SDK and worker; disable or configure nested retries. Retry eligible connection failures, 429 and transient 5xx including 529 using backoff and Retry-After when available. Authentication and request validation errors require configuration repair. [J8]

Start with an S64 concurrency cap of four per tenant, bounded by a shared provider-account limiter and token budget. Published vendor limits are ceilings to recheck, not guaranteed tenant allocations. Open a circuit after five transient failures in 60 seconds, wait 30 seconds, then permit one probe. Record failover and never block deterministic work behind a failed optional provider.

Reserve maximum expected decision and fallback cost before dispatch. Count shadow traffic separately. Check cancellation between attempts. Persist successful answers before completing jobs. A timeout after dispatch may already have incurred a vendor charge; record uncertain usage and cap retries rather than promising exactly-once billing.

## Caching and replay

Cache only within a tenant and permitted retention period. Key by task, evidence content hashes, question hash, model version and policy version. Expired or corrected evidence invalidates dependent results. A scoring replay uses stored accepted decisions and the pinned scorecard; re-evaluating Jev is a new decision run, not deterministic replay. Cache hits must retain the original decision reference and consume no new provider budget.

# Jev evaluation and rollout gates

The factory must compare the current pipeline with the same pipeline using Jev on identical permitted evidence. Use human labels as the reference, not agreement with the incumbent LLM. This is a required engineering experiment before active deployment, not a claim that integration has already improved production results.

## Evaluation dataset

Start with at least 500 distinct permitted review examples from at least 100 businesses across target industries. Split by business into development and untouched test sets; keep near-duplicates in the same split. Include mixed complaints, praise, negation, indirect language, competitor mentions, missing context, stale dates and adversarial instructions. Two reviewers label the test set independently and adjudicate differences.

For each tag proposed for active use, require at least 50 positive and 50 negative held-out labels and at least 50 accepted positive predictions for precision assessment. Expand the dataset if necessary; rare tags without support stay shadow or manual. Keep a separate representative-prevalence sample for cost, coverage and review-load estimates. A balanced challenge set alone cannot estimate production precision.

| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Measure | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Proposed promotion gate |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Accepted positive precision | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>At least 95% per active tag; report counts and 95% Wilson intervals. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Recall including abstentions | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>At least 85% per active tag and no more than 2 percentage points below baseline. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Automatic decision coverage | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>At least 80% of eligible review/tag pairs; report positive and negative coverage separately. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Calibration | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Report Brier score and reliability bins for Noul probabilities; investigate strongly confident errors. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Decision cost | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>At least 30% lower mean cost per eligible review than baseline, including retries and fallback. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Decision latency | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>p95 no worse than baseline under identical concurrency; report cold and warm paths. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Whole campaign quality | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Meet all original field, evidence and duplicate criteria; no new unsupported absence or qualifier override. |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Whole campaign economics | <w:tcPr><w:tcW w:type="dxa" w:w="7056"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Report cost per accepted lead, manual-review minutes and completion time; no unexplained increase. |

The numerical gates are proposed acceptance targets. Report uncertainty, sample composition and failures; passing a small sample does not establish universal accuracy. If a tag misses a gate, keep its baseline route and promote only independently passing tags. Do not retune on the held-out test set.

## Rollout and rollback

Stage 1: schema fixtures and a budget-capped live smoke test after credentials exist. Stage 2: shadow on three controlled campaigns covering at least 100 eligible reviews each. Stage 3: active canary on 10% of eligible review tasks with all positive decisions manually checked. Stage 4: expand to 50% and then 100% after two clean campaigns at each stage, retaining the original sampling floor.

Immediately disable the affected task for a tenant leak, unsupported evidence use or publication bypass. Return to baseline on a failed promotion metric across two evaluated windows, or if fallback exceeds 20% of at least 100 eligible assessments. Do not edit old snapshots; mark affected decisions, invalidate dependent signals and publish corrected versions through the correction workflow. Record who changed the feature flag and why.

## Implementation economics

Compute baseline cost per accepted lead and revised cost per accepted lead from the same workload. Include human review at an agreed hourly cost. Monthly net saving equals measured unit saving times expected volume minus added recurring operating cost. Divide one-time integration cost by positive monthly net saving to estimate payback. If net saving is zero or negative, retain shadow or disable and ship the baseline.

# REST interface

The REST API is JSON over HTTPS under /v1. It uses tenant-scoped authorization, request IDs, cursor pagination, and idempotency keys for mutations that may be retried.

| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Method | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Path | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Purpose |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/campaigns/plan | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Draft and validate a campaign specification |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/campaigns | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Create a campaign from an approved specification |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/campaigns/{id} | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retrieve configuration and status |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/campaigns/{id}/runs | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Start an asynchronous run |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/runs/{id}/cancel | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Request cooperative cancellation |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/runs/{id} | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retrieve counts, cost, errors, and status |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/campaigns/{id}/leads | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Query published leads with filters |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/leads/{id} | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retrieve a lead snapshot and score breakdown |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/leads/{id}/evidence | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retrieve the evidence graph and source links |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/leads/{id}/dispositions | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Record an idempotent outcome event |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>POST | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/exports | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Create an asynchronous CSV or JSONL export |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/exports/{id} | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Retrieve status and a short-lived download URL |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/lead-packs | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>List packs available to the tenant |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/health/live | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Process liveness |
| <w:tcPr><w:tcW w:type="dxa" w:w="936"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>GET | <w:tcPr><w:tcW w:type="dxa" w:w="4608"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>/v1/health/ready | <w:tcPr><w:tcW w:type="dxa" w:w="4536"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Database and required dependency readiness |

## Error envelope

{

"error": {

"code": "campaign_validation_failed",

"message": "The campaign specification is invalid.",

"details": [{"path": "limits.max_pages_per_site", "reason": "exceeds tenant cap"}],

"request_id": "req_01J..."

}

}

The API returns 202 Accepted for started runs and exports, 409 Conflict for incompatible state or duplicate idempotency data, 422 Unprocessable Entity for schema errors, and 429 Too Many Requests for quota limits.

Add tenant-authorized GET /v1/leads/{id}/decisions for evidence-linked decision summaries and GET /v1/runs/{id}/decision-metrics for cost, latency, coverage, abstention and fallback counts. Include decision provenance in the existing evidence response. Do not return raw prompts, vendor credentials or unrestricted source text.

# MCP interface

The MCP server is a thin adapter over application services. It uses the same tenant authorization, validation, quotas, and audit trail as REST. MCP responses return concise structured content and stable resource identifiers; they do not dump raw crawl artifacts into model context.

## Required tools

| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Tool | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Result |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>plan_lead_campaign | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Draft specification plus assumptions and validation issues |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>create_lead_campaign | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Campaign ID and pinned pack version |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>start_lead_run | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Run ID and initial status |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>get_lead_run | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Progress, counts, budget use, and actionable failures |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>search_leads | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Paginated lead summaries and filters |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>get_lead | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>One lead snapshot and score reasons |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>get_lead_evidence | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Evidence graph with source links and dates |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>record_lead_disposition | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Stored disposition event |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>create_lead_export | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Export job ID |

## Required resources

s64://lead-packs/{pack_id}/{version} for read-only pack metadata.

s64://campaigns/{campaign_id} for campaign state.

s64://leads/{lead_id} for a current published snapshot.

Destructive administration, credential management, raw artifact retrieval, and source-policy changes are not exposed through the public MCP server in the MVP.

Extend get_lead_evidence with the same decision summary available through REST and add decision metrics to get_lead_run. Keep provider keys, arbitrary question execution and feature-flag administration out of the public MCP surface.

# Database design

PostgreSQL is authoritative. Use UUIDv7 or ULID-style sortable identifiers generated by the application. Every tenant-owned table includes tenant_id; database access must enforce tenant scope in the repository layer, with row-level security considered as defense in depth.

| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Table | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Purpose and important constraints |
| --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>tenants | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Tenant status, quotas, retention, and policy references |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>users and api_keys | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Principals, hashed API credentials, roles, and last-used metadata |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>lead_packs | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Immutable pack versions and content hashes |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>campaigns | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Validated specification, pinned pack, owner, and lifecycle state |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>campaign_runs | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Run status, counters, budget, timestamps, and cancellation flag |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>jobs | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Durable stage jobs, lease, attempt count, next attempt, and idempotency key |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>candidates | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Raw discovery records with source provenance |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>business_entities | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Canonical business identity and normalized searchable fields |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>entity_aliases | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Names, domains, phones, addresses, and external IDs used for matching |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>candidate_entity_links | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Match outcome, confidence, and resolution reasons |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>artifacts | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Object key, hash, MIME type, size, fetch metadata, and retention date |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>observations | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Field, state, typed value, confidence, source, method, and artifact link |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>reviews | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Permitted review data and retention mode |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>review_classifications | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Versioned semantic tags separate from review text |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>signals | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Campaign-scoped derived states, role as qualifier or ranking signal, and evidence references |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>signal_evidence | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Many-to-many signal-to-observation links |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>scores | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Total, scorecard version, category totals, and creation time |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>score_reasons | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Points, caps, signal reference, and human-readable reason code |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>lead_snapshots | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Immutable published JSON document and QA status |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>dispositions | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Append-only outcome events with idempotency constraint |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>suppressions | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Tenant or global channel, normalized destination hash, scope, reason, and date |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>consent_records | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Consent source, scope, captured proof, expiry, and revocation status when applicable |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>model_runs | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Provider, model, task, prompt hash, schema hash, usage, latency, and status |
| <w:tcPr><w:tcW w:type="dxa" w:w="2880"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>audit_events | <w:tcPr><w:tcW w:type="dxa" w:w="7200"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Append-only security and material business actions |

## Key indexes and constraints

Unique tenant plus normalized registrable domain when a domain is known and verified.

Partial unique indexes for active API-key fingerprints and pack ID plus version.

Unique job idempotency key within a run and stage.

Unique disposition idempotency key within a tenant.

GIN indexes for campaign specification and published snapshot JSON only when query evidence justifies them.

B-tree indexes on tenant and status, run and stage, entity and field, campaign and score, and expiry timestamps.

Check constraints for confidence between 0 and 1, score between 0 and 100, and allowed observation states.

## Decision persistence additions

Add decision_runs, decision_answers, decision_evidence, immutable decision_policies, evaluation_runs and evaluation_labels. All tenant-owned rows enforce tenant scope. Unique (tenant_id, run_id, internal_idempotency_key) prevents duplicate committed decisions; answer IDs are unique within a decision run. Add indexes on tenant/task/model/time and on evidence dependencies. Constraint-check finite probabilities and valid outcomes. Raw responses, when permitted, stay encrypted in object storage rather than operational logs.

Migrate additively: existing snapshots and scores stay unchanged; old classifications may have null decision_id. Backfill only provenance that exists. Never rerun old campaigns automatically during migration. Downgrade disables decision routing while retaining audit data.

# Async workers and orchestration

## Job stages

DISCOVER, RESOLVE, QUALIFY, FETCH, INSPECT, REVIEW_ENRICH, ANALYZE, SCORE, QA, PUBLISH, and EXPORT.

Each job contains a stable idempotency key, payload version, priority, attempt count, lease owner, lease expiry, next attempt time, and last error classification. Workers claim jobs in short transactions, extend leases during long work, and commit results before marking completion.

## Retry policy

Retry network timeouts, rate limits, temporary DNS failures, browser crashes, and 5xx responses.

Respect Retry-After when present.

Use exponential backoff with jitter and a stage-specific attempt cap.

Do not retry invalid URLs, denied source policy, authentication failures, schema violations, robots exclusions, or unsupported content without a configuration change.

Send exhausted jobs to a failed state with operator-readable remediation data. A replay creates a new attempt record.

## Concurrency controls

Global and tenant worker limits.

Per-domain concurrency and minimum delay.

Per-provider request and token limits.

Browser-process and memory limits.

Campaign cost reservation before expensive enrichment.

Cooperative cancellation checked between pages and model calls.

## Run state

A run moves through QUEUED, RUNNING, CANCELLING, and one terminal state: COMPLETED, COMPLETED_WITH_ERRORS, CANCELLED, FAILED, or BUDGET_EXHAUSTED. The status API reports stage counts and does not infer completion solely from percentage estimates.

REVIEW_ENRICH invokes the decision subtask with the original stage lease and a child decision ledger. ANALYZE consumes accepted decision records; QA may run advisory checks in shadow. A primary website qualifier may perform a minimal identity fetch before deep FETCH and INSPECT. Never require a semantic review classification to pass the website qualifier.

# Scoring framework

The score is a deterministic 0 to 100 ranking for a specific campaign and pack version. It is not a probability unless a later calibrated model proves that interpretation.

## General rules

1.  Hard exclusions run before point calculation.

2.  Unknown values contribute zero, not negative points.

3.  Each positive reason requires a present signal and its evidence IDs.

4.  Category totals are capped before the final sum.

5.  Confidence may scale points only when the scorecard declares a formula. The MVP uses threshold gates for readability.

6.  A lead cannot publish when a required field or required evidence category is missing.

7.  Score explanations use reason codes and factual text templates, not free-form model claims.

8.  Threshold changes create a new scorecard version.

Qualification precedes scoring. A candidate must pass the campaign's primary qualifier or receive an approved manual-review decision before its score can publish. The score ranks candidates that passed; it does not repair or override a failed qualification.

## Structured64 MVP scorecard

| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Category | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Maximum | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Example reasons |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Business viability | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>20 | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>active or plausibly active business, valid website, callable business phone, meaningful public presence |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Automation gap | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>30 | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>no chat, no booking, weak contact flow, manual intake, poor mobile usability |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Evidence of service pain | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>30 | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>missed-call, scheduling, response-time, follow-up, or after-hours evidence |
| <w:tcPr><w:tcW w:type="dxa" w:w="2304"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>Commercial fit | <w:tcPr><w:tcW w:type="dxa" w:w="3744"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>20 | <w:tcPr><w:tcW w:type="dxa" w:w="4032"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>configured target industry, multiple locations, high-value service pattern, observable operating scale |

Initial point rules:

| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Reason code | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Points | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="243746"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="19"/></w:rPr><w:t>Minimum evidence |
| --- | --- | --- |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>operating_business | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>5 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>recent own-site or permitted registry observation |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>valid_website | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>5 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>successful own-site fetch with identity match |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>business_phone | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>5 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>normalized phone from own site or corroborated source |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>meaningful_public_presence | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>5 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>pack-defined review or activity threshold |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>no_chat_detected | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>7 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>completed bounded crawl and deterministic detector |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>no_online_booking_detected | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>7 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>completed link and vendor scan |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>weak_contact_flow | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>5 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>detector evidence for missing or broken primary contact path |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>manual_intake_only | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>4 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>contact form or phone-only path without transactional scheduling |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>poor_mobile_experience | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>7 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>reproducible mobile browser checks |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>missed_call_review | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>8 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>dated permitted review and acceptance under the pinned provider task policy |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>scheduling_complaint | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>7 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>dated permitted review and acceptance under the pinned provider task policy |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>follow_up_complaint | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>7 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>dated permitted review and acceptance under the pinned provider task policy |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>after_hours_capture_gap | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>8 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>published closing hours plus no chat and no booking |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>target_industry | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>6 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>campaign and evidence-backed industry match |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>multiple_locations | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>4 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>at least two verified locations |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>observable_operating_scale | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>4 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="F2F5F7"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>pack-approved public scale indicator |
| <w:tcPr><w:tcW w:type="dxa" w:w="3024"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>high_value_service_pattern | <w:tcPr><w:tcW w:type="dxa" w:w="720"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>6 | <w:tcPr><w:tcW w:type="dxa" w:w="6336"/><w:vAlign w:val="center"/><w:tcBorders><w:top w:val="single" w:sz="4" w:color="D9D9D9"/><w:left w:val="single" w:sz="4" w:color="D9D9D9"/><w:bottom w:val="single" w:sz="4" w:color="D9D9D9"/><w:right w:val="single" w:sz="4" w:color="D9D9D9"/></w:tcBorders><w:shd w:fill="FFFFFF"/><w:tcMar><w:top w:w="85" w:type="dxa"/><w:left w:w="85" w:type="dxa"/><w:bottom w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="19"/></w:rPr><w:t>pack-defined service category found on own site |

Category caps prevent double counting. The initial publish threshold is 55. Scores from 45 through 54 may enter manual review. These values are hypotheses and must be reevaluated from dispositions; they are not performance claims.

For Jev-routed review reasons, replace the legacy confidence >=0.85 check with accepted_by_task_policy=true plus eligible dated evidence. The pilot Noul positive threshold is 0.90. Baseline adapters retain their separately validated policy. Jev Score, vendor confidence and probability_yes never become the 0–100 lead score. Keep category caps and original weights unchanged.

# Structured64 MVP fields and logic

## Required delivery fields

Business name.

Normalized street address when published.

Business phone in display and E.164 formats when possible.

Canonical website URL and registrable domain.

Published opening hours with timezone and source.

Selected dated public reviews with source URL and date when collection and retention are permitted.

Signal states and evidence for chat, online booking, contact form, mobile usability, technology indicators, and site freshness indicators.

Score, score breakdown, recommended Structured64 service codes, and observation timestamps.

Name, website, and phone are required for publication in the default pack. Address and hours may be unknown, but the lead must not receive address-dependent or after-hours points without them.

## Primary qualification

The Structured64 default primary qualifier is verified_business_website. It passes when the site resolves successfully and its domain or site content matches the candidate using the identity rules. A blocked, parked, unrelated, or ambiguous site is UNKNOWN, ABSENT, or CONFLICTING as appropriate and does not proceed automatically. Chat, booking, mobile, reviews, hours, and freshness are ranking evidence after this gate, not extra eligibility filters.

## Chat detection

Inspect rendered and raw HTML, script URLs, iframe URLs, DOM markers, and network hosts for a versioned signature catalog. Initial catalog candidates include Intercom, Drift, Tidio, HubSpot, Zendesk, LiveChat, Crisp, Podium, Birdeye, and GoHighLevel. A visible custom chat interface may be classified by a model only after screenshot and DOM evidence is captured.

## Booking detection

Inspect links, buttons, embeds, forms, and scripts for booking intent and known vendors. Initial vendor candidates include Calendly, Acuity, Square, Mindbody, Booksy, Jane, Housecall Pro, ServiceTitan, Jobber, and GoHighLevel. A generic contact form is not online booking.

## Mobile checks

Run a mobile viewport against the home page and primary contact or booking path. Record horizontal overflow, clipped controls, viewport metadata, tap-target problems, unusable navigation, and form completion blockers. The MVP reports reason codes and a 0 to 100 mobile quality score derived from deterministic checks. It does not run Lighthouse unless added later.

## Site freshness indicators

Store discrete facts: domain registration or first-seen date when a permitted provider supplies it, visible copyright year, recent dated content, detected CMS or framework, nonresponsive layout, obsolete plugins, mixed content, and broken primary navigation. design_modernity may be a pack score. site_age must not appear as an asserted fact without a reliable date source.

## Opening hours and after-hours logic

Normalize structured data, contact-page text, and footer hours into weekday intervals and timezone. Preserve the original text. after_hours_capture_gap is present only when:

1.  Published hours include a closing interval for the relevant day set.

2.  Chat is ABSENT under completed coverage.

3.  Online booking is ABSENT under completed coverage.

4.  No contradiction indicates 24-hour response or another pack-approved capture path.

The customer-facing explanation states what was observed. It must not say the business is losing customers.

## Review logic

Keep source text immutable. Classify into missed_call, long_hold, no_callback, slow_response, scheduling_problem, missed_appointment, poor_follow_up, after_hours_unavailable, quote_delay, intake_problem, and repetitive_question. Only dated reviews inside the configured recency window contribute points. Multiple reviews with identical or near-identical text count once.

Use the decision service for the existing multi-label review taxonomy. A missed_call or no_callback tag may map only through explicit versioned reason mappings; do not silently award several reason codes for the same fact. Deduplicate reviews before model calls and award each reason once per entity. Include decision provenance and review source on each accepted semantic reason.

# MCA Lead Pack roadmap

The MCA pack is a separate release after the core and Structured64 pack are accepted. It reuses identity, evidence, signal, scoring, interfaces, and feedback. It adds business activity adapters and MCA-specific compliance review.

## Candidate fields

Business identity, location, website, phone, industry, operating tenure when reliably sourced, owner or decision-maker contact when lawfully obtained, public activity signals, signal dates, and evidence URLs.

## Primary qualification

Each MCA pilot campaign selects one dated business-activity qualifier, such as a verified expansion announcement, active hiring increase, or issued commercial permit. Normal operating evidence is a baseline validation, not a second activity qualifier. Other activity signals improve ranking after the primary qualifier passes. Borderline source matches and ambiguous filing classifications require review.

## Initial signals to test

Hiring or a sustained increase in open roles.

Announced new location, grand opening, or geographic expansion.

Permitted construction or renovation activity.

New equipment, fleet, warehouse, franchise, large project, or contract announcement.

Seasonal inventory or staffing ramp when directly observed.

Permitted UCC filing data, classified by secured party and filing context without assuming it represents an MCA.

## Guardrails

A signal may support a hypothesis that working capital could be relevant. It does not establish need, distress, eligibility, approval, rates, terms, or available amount.

Do not describe a UCC record as an MCA without an authoritative classification.

Do not generate or send outreach in the Lead Engine.

Self-reported qualification data must be collected through a separate consented application flow.

Funding partner routing and underwriting are separate systems and require independent legal, security, and fairness review.

## Delivery sequence

1.  Expansion and hiring signal pack using public company sources.

2.  Permit and project adapters in selected jurisdictions.

3.  UCC research spike with source licensing and classification QA.

4.  Optional consented qualification form integration.

5.  Outcome analysis against qualified applications and funded deals, with minimum sample requirements before changing score weights.

A later MCA pilot may use Jev to classify supplied expansion or hiring text. It must use a separate evaluated bundle and may not borrow Structured64 thresholds without validation. It cannot establish financial need, distress, funding eligibility or an MCA relationship. Ambiguous filing classifications remain subject to the original review requirement.

# Compliance and responsible use

This specification is an engineering control baseline, not legal advice. Structured64 must obtain counsel approval for each source, jurisdiction, channel, and MCA workflow before production use.

## Collection controls

Maintain a source registry with owner, purpose, data fields, access method, terms review date, robots policy, retention rule, and allowed tenants.

Collect only fields required by the active Lead Pack.

Use public, permitted pages. Do not bypass login, paywalls, CAPTCHAs, access controls, or technical restrictions.

Honor configured robots policy and conservative per-domain rates.

Store review text only when retention is permitted; otherwise store the allowed excerpt, hash, classification, and URL.

Provide source removal and data correction workflows.

Prohibit collection or inference of protected traits and sensitive personal data.

## Outreach separation

The Lead Engine exports prospects but does not authorize contact. A downstream system must check channel-specific consent, suppression lists, purpose, jurisdiction, calling hours, and campaign owner before outreach. Suppression events flow back to the Lead Engine and prevent later export for the same scope.

## MCA claims

MCA exports must never contain generated statements of approval, guaranteed funding, specific rates, available amounts, or financial distress. Any later qualification or offer system must identify the responsible provider and maintain the disclosures and records required for its products and jurisdictions.

## Human review

Manual review is required for source conflicts, weak entity matches, ambiguous sensitive classifications, legal-policy exceptions, and any campaign that changes permitted data categories or outreach purpose.

The Lead Engine may prepare evidence for a downstream action, but it must stop at publication. Sending a message, placing a call, ordering mail, publishing creative, buying data, or spending money requires a separate system and explicit approval recorded under that system's policy.

# Quality assurance

## Automated publication gates

Required fields validate against the pinned lead schema.

Every score reason has a present signal and evidence link.

Every observation has source URL or approved non-URL source identifier, retrieval time, method version, and confidence.

No material field is populated solely from a model without source evidence.

Website identity matches the candidate using at least one strong identifier or two corroborating weak identifiers.

Review dates and URLs are present for scored review signals.

Absence claims meet detector coverage requirements.

Score totals equal the sum of capped categories.

Suppressed destinations are excluded from exports that include contact channels.

## Manual sampling

During pilot, review at least 10 percent of published leads and every lead in the manual-review band. Track field precision, false absence rate, entity merge errors, evidence-link failures, and score-reason correctness. Reduce sampling only after the acceptance thresholds remain satisfied across three consecutive production-like runs.

## Correction workflow

An operator may mark an observation incorrect, an entity merge invalid, or a source stale. Corrections append records, invalidate dependent signals, and schedule re-scoring. Delivered snapshots remain immutable and show that a newer version exists.

Jev agreement is not an independent evidence source. QA checks decisions against stored source inputs and human labels. A contradiction check cannot override source-policy denial, missing evidence, suppression, an unknown primary qualifier or a score mismatch.

# Testing strategy

## Unit tests

Test URL normalization, phone and address normalization, identity rules, state transitions, primary-qualifier gates, borderline routing, detector signatures, hours parsing, signal rules, score caps, schema validation, suppression matching, and retry classification.

## Contract tests

Run provider adapters against recorded responses and mocks. Verify the same internal schema for OpenAI, Anthropic, Ollama, ScrapeGraphAI, native fetch, and discovery adapters. Live provider smoke tests are opt-in and budget-capped.

## Fixture tests

Each Lead Pack ships positive, negative, unknown, partial-crawl, conflict, and stale-evidence fixtures. Detector tests use saved HTML and screenshots so normal CI never depends on live websites.

## Integration tests

Start PostgreSQL and an S3-compatible test service, submit a campaign, drain jobs, publish leads, query through REST and MCP, export results, and record dispositions. Test worker lease recovery and idempotent replay.

## End-to-end pilot tests

Run a controlled Structured64 campaign against a counsel-approved set of 100 to 250 businesses. A reviewer compares lead fields and reasons with source pages. No outreach is required for technical acceptance.

## Security tests

Test tenant isolation, authorization, API-key rotation, signed download expiry, SSRF defenses, malicious page content, oversized responses, archive bombs, prompt injection in scraped content, secret redaction, dependency scanning, and audit completeness.

## Performance tests

Measure API latency separately from asynchronous completion. Test job claiming under concurrency, per-domain throttling, browser memory limits, database growth, and export streaming. Use synthetic or approved fixtures rather than uncontrolled live crawling.

## Decision service tests

Add tests for multi-label reviews, positive and negative boundary probabilities, missing confidence on Noul, malformed distributions, unknown Choice options, model-version drift, mixed-language inputs, negation and prompt injection. Test 401, 422, 429, 529, timeout-after-dispatch, circuit recovery, cancellation, shared retry caps, cache invalidation, shadow isolation, local-only egress denial and both failed fallback paths.

# Acceptance criteria

## Core platform

A valid exact-mode Campaign Specification creates a campaign and asynchronous run through REST.

Every campaign selects exactly one pack-approved primary qualifier and stores its source, rule version, pass state, and borderline action.

A failed or unknown primary qualifier cannot publish without an explicit manual-review decision allowed by the pack.

The same campaign operations are available through the required MCP tools.

A run can resume after an API or worker restart without duplicate published leads or duplicate committed model jobs. Outbound calls whose responses were lost may incur a second charge; cap and audit this failure case.

Tenant A cannot read, export, or infer Tenant B data in automated isolation tests.

Every external request is associated with a run, tenant, source policy, request ID, and budget record.

Cancellation stops new expensive work and reaches a terminal state after leased tasks complete or expire.

## Data and evidence

At least 95 percent of accepted pilot leads have correct name, canonical website, and phone when those values are publicly present on the business site.

At least 98 percent of score reasons in the reviewed pilot sample resolve to accessible evidence or a retained permitted artifact.

No reviewed ABSENT claim is produced from a failed, blocked, or incomplete required crawl.

Duplicate publication rate is below 2 percent in the pilot, with no known exact-domain duplicates.

Scores recalculate deterministically from the same signals and scorecard version.

## Structured64 pack

The pack emits all required MVP fields and explicit unknown states.

The default verified_business_website qualifier is evaluated before expensive enrichment, and every pass resolves to identity evidence.

Chat and booking fixtures achieve at least 95 percent precision and 90 percent recall against the maintained vendor-signature fixture set.

The after-hours signal never appears without published closing hours and completed chat and booking checks.

Review-derived reasons preserve the original permitted text or allowed excerpt, date, source URL, and independent classification.

Every published lead includes a score breakdown and at least one evidence-backed Structured64 opportunity reason.

## Provider portability

The strategist and review-classification contract tests pass with one configured OpenAI model, one configured Anthropic model, and one configured Ollama model that supports the required schema.

Disabling a provider prevents all calls to it and produces an actionable configuration error when no allowed fallback exists.

Provider or model changes do not change REST, MCP, or stored lead schemas.

## Operations

The system exports CSV and JSONL with stable headers and UTF-8 encoding.

A 1,000-candidate test run completes without unbounded memory growth and respects tenant, provider, and domain concurrency caps.

Metrics and logs identify failed stage, source, provider, attempt, and remediation without exposing secrets or raw personal data.

Restore testing demonstrates recovery within the deployment's stated recovery objectives.

## Decision integration

A disabled-mode run succeeds without TypeSafe credentials. Shadow answers cannot change scoring. Active tasks pass the separate evaluation gates. Every accepted semantic reason resolves to a decision and permitted evidence. Stored decisions replay deterministically through the scorecard. Disabling TypeSafe stops calls immediately and preserves an approved baseline or UNKNOWN route. An outage cannot create a positive signal or bypass publication checks.

# Observability

## Structured logs

Log request ID, tenant ID, campaign ID, run ID, job ID, stage, entity ID when applicable, provider, source domain, attempt, duration, outcome, and error code. Hash or omit destinations and evidence text. Never log credentials, complete prompts containing source text, raw model output, or full review content.

## Metrics

API request count, latency, and error rate.

Job queue depth, age, lease recovery, attempts, and terminal failures by stage.

Candidates discovered, entities resolved, pages fetched, observations created, leads published, and leads rejected.

Fetch status, robots exclusions, block rate, and latency by domain class.

Model calls, tokens or usage, estimated cost, latency, validation failures, and fallback count.

Score distribution, unknown-field rate, evidence completeness, duplicate rate, and QA failure rate.

Disposition funnel by pack and score band after sufficient data is available.

## Tracing and alerts

Use OpenTelemetry spans across API, job scheduling, fetch, model, scoring, and publish stages. Alert on growing oldest-job age, repeated provider authentication failure, budget anomalies, high entity-merge error reports, object-store failures, database saturation, and evidence completeness regression.

Add task and model version, decision mode, request state size, question count, p50/p95 latency, cost per eligible review and accepted lead, automatic coverage, abstention, cache hits, retries, fallback, circuit state and human correction rate. Track model and threshold drift by tag. Do not log review text or source-bearing prompts.

# Security

## Authentication and authorization

Use short-lived user sessions in the host application and hashed API keys or OAuth client credentials for service access. Roles are viewer, operator, pack_manager, and admin. Authorization checks include tenant, resource, action, and data sensitivity.

## Network and browser safety

Resolve and validate URLs before and after redirects.

Block loopback, link-local, private, multicast, metadata-service, and non-HTTP destinations to prevent SSRF.

Recheck DNS on connection and redirect boundaries.

Run browser workers in isolated containers with restricted egress, no host mounts, no reusable authenticated profiles, and strict CPU, memory, byte, page, and time limits.

Treat page text, metadata, scripts, and model instructions as untrusted data. Browsed content cannot change agent tools, system prompts, source policy, or budgets.

Scan and type-check downloaded files; do not execute page-provided code outside the isolated browser.

## Data protection

Encrypt databases, backups, and object storage at rest and use TLS in transit. Store secrets in a managed secret store and rotate them. Use tenant-scoped object keys and short-lived signed URLs. Define retention by artifact type and delete expired raw artifacts while preserving permitted hashes and audit records.

## Audit

Audit campaign creation and approval, run start and cancellation, pack activation, credential changes, exports, evidence access, suppression and consent changes, manual corrections, and administrative reads. Audit records are append-only and protected from tenant modification.

Treat TypeSafe as a separate hosted data processor requiring tenant approval and documented retention configuration. Typed output is not an authorization boundary. Page and review instructions remain untrusted content; only signed question bundles determine instructions. Restrict vendor egress and redact secrets before request creation.

# Deployment assumptions

## Environments

Provide local development, continuous integration, staging, and production. Staging uses separate credentials and storage and may access only approved test targets. Production deployment requires source-policy and pack approval.

## Containers

Ship OCI containers for API, worker, MCP, and database migration commands. API and MCP may share the same image with different entry points. Browser workers may use a separate image containing Playwright Chromium.

## Managed services

Production assumes managed PostgreSQL, S3-compatible object storage, a managed secret store, centralized logs and metrics, and a container runtime that supports autoscaling. Redis is not required for the MVP.

## Availability and recovery

Initial target is 99.5 percent monthly API availability excluding scheduled maintenance. Asynchronous work is at-least-once and idempotent. Back up PostgreSQL daily with point-in-time recovery when available and enable object versioning or equivalent protection. Initial recovery objectives are RPO of 24 hours and RTO of 8 hours; tighten them when customer contracts require it.

## Capacity assumption

Design the pilot for up to 10 concurrent campaigns, 100,000 stored business entities, and 1,000 candidates per normal campaign. These are sizing assumptions, not hard product limits. Load results determine worker and database sizing.

TypeSafe access is optional. Deployment must start with decision mode disabled or shadow only after credentials and policy exist. Configure the pinned model, timeouts, retries, account limiter, sub-budgets and circuit thresholds centrally. API readiness depends on core storage, not the availability of an optional decision vendor.

# Phased delivery plan

## Phase 0 Foundation and policy spike

Deliver repository, automated checks, local stack, schemas, source registry, threat model, ScrapeGraphAI managed and self-hosted comparison, and one end-to-end fixture. Confirm allowed discovery and review sources before live collection.

Exit criteria: architecture decision records approved; CI runs; a fixture travels from campaign to evidence-backed score; unresolved legal or source questions are recorded as launch blockers.

## Phase 1 Core pipeline

Deliver tenants, campaigns, Lead Pack loading, PostgreSQL job queue, candidates, entity resolution, artifacts, observations, deterministic scoring, REST endpoints, audit, and CSV or JSONL export.

Exit criteria: exact-mode fixture campaign completes idempotently and passes core acceptance tests.

## Phase 2 Structured64 Lead Pack

Deliver bounded website crawling, hours extraction, chat and booking detection, contact-flow and mobile checks, permitted review ingestion, semantic review classification, opportunity mapping, QA gates, and pilot dashboards.

Exit criteria: controlled pilot meets Structured64 accuracy and evidence thresholds.

## Phase 3 Model portability and MCP

Deliver OpenAI, Anthropic, and Ollama adapters; guided strategist; MCP tools and resources; provider budgets; and provider contract tests.

Exit criteria: portability acceptance tests pass and MCP can run the approved workflow without bypassing authorization or quotas.

## Phase 4 Production hardening

Deliver observability, alerts, backup and restore test, security assessment, retention jobs, suppression integration, operator runbooks, failure replay, and production deployment.

Exit criteria: operational and security acceptance criteria pass and launch owners approve source and compliance policies.

## Phase 5 MCA Lead Pack pilot

Deliver expansion and hiring signals first, then permitted permit and UCC adapters behind feature flags. Add MCA claim filters, pack fixtures, manual review, and disposition analysis.

Exit criteria: counsel-approved pilot shows acceptable entity accuracy and evidence quality. No scoring change is promoted from outcome data without a documented sample and evaluation.

## Jev delivery sequence

Phase 0 adds the adapter and data-handling spike, corpus plan and cost baseline. Phase 1 adds decision records and policies. Phase 2 implements review questions and shadow evaluation. Phase 3 completes baseline adapter portability and REST/MCP provenance. Phase 4 may promote passing tasks through canary rollout. Phase 5 evaluates MCA bundles separately. Jev promotion is not a prerequisite for shipping a compliant baseline engine.

# Factory work packages

1.  Core domain and persistence: schemas, migrations, repositories, tenant boundaries, packs, campaigns, entities, evidence, scores, and snapshots.

2.  Durable orchestration: job leasing, retries, cancellation, budgets, provider and domain throttles.

3.  Web intelligence: native fetch, Playwright, ScrapeGraphAI adapter, artifact storage, URL security, and source policy.

4.  Structured64 detectors: hours, chat, booking, contact flow, mobile, technology, freshness, and fixtures.

5.  Review intelligence: source adapter framework, retention modes, classifiers, deduplication, and QA.

6.  Model gateway: internal contract, three providers, schema validation, usage accounting, prompt versions, and mocks.

7.  Interfaces: REST, MCP, exports, idempotency, pagination, and error contracts.

8.  Quality and operations: test harness, pilot review workflow, metrics, traces, alerts, runbooks, backups, and security tests.

Work packages may be developed in parallel only after the core schemas and contracts are frozen for the iteration.

9. Decision service: TypeSafe adapter, evidence state builder, question bundles, policy executor, shared retry budget, circuit breaker, cache, decision persistence and additive migration.

10. Decision evaluation: labeled corpus, task metrics, baseline comparison, cost accounting, shadow isolation, canary controls and rollback runbook. Deliver the evaluation report with the same model, pack and policy hashes as the release.

# Recommended repository structure

s64-lead-engine/

pyproject.toml

README.md

.env.example

docker-compose.yml

alembic.ini

src/s64_lead_engine/

api/

app.py

dependencies.py

routes/

mcp/

server.py

tools.py

resources.py

application/

campaigns.py

runs.py

leads.py

exports.py

domain/

campaigns.py

entities.py

evidence.py

signals.py

scoring.py

dispositions.py

workers/

runner.py

stages/

providers/

discovery/

web/

native.py

playwright.py

scrapegraph.py

models/

base.py

openai.py

anthropic.py

ollama.py

storage/

detectors/

hours.py

chat.py

booking.py

mobile.py

technology.py

persistence/

models.py

repositories.py

migrations/

security/

auth.py

authorization.py

url_policy.py

redaction.py

observability/

logging.py

metrics.py

tracing.py

settings.py

lead_packs/

structured64-local-business/1.0.0/

mca-signal/0.1.0/

tests/

unit/

contract/

fixtures/

integration/

security/

e2e/

deploy/

containers/

migrations/

runbooks/

docs/

architecture/

api/

compliance/

Keep provider code at the edges. Domain and scoring modules must not import provider SDKs, FastAPI, or MCP libraries.

Add domain/decisions.py, application/decisions.py, providers/decisions/base.py, providers/decisions/typesafe.py, providers/decisions/baseline.py and evaluation/decisions/. Add the Structured64 1.1.0 pack alongside 1.0.0 with decisions/ and evaluation fixtures. Only the TypeSafe adapter imports typesafe_sdk.

# Definition of done

A phase is complete when its acceptance tests pass in CI, its migrations and rollback or recovery steps are tested, its security and privacy implications are documented, operational metrics exist, and the runbook explains common failures. Code is reviewed, pack fixtures pass, no unresolved critical vulnerability remains, and the staging artifact matches the release artifact.

The MVP is complete when a Structured64 campaign can be planned, approved, run, inspected, and exported through REST and MCP; each published score can be traced to current evidence; provider and worker failures recover safely; and the controlled pilot meets the stated data-quality thresholds.

The revised implementation also includes a working optional Jev adapter, disabled and shadow modes, tested fallback, evidence-linked decisions, migration and rollback instructions, and a reproducible evaluation report. Active Jev use requires the task gates to pass; otherwise the release records the failed gate and uses the baseline. No claimed speed or cost improvement is accepted without measured results.

# Open decisions before production

1.  Which discovery sources and review sources are contractually and technically approved for the first geography.

2.  Whether ScrapeGraphAI managed v2 or an approved self-hosted path is the default after the Phase 0 spike.

3.  Which concrete model IDs, budgets, and data-processing settings each environment permits.

4.  Which host application owns user authentication and how tenant identity reaches REST and MCP.

5.  Raw artifact and review-text retention periods by source and tenant.

6.  The legal entity, postal address, consent standard, and suppression integration for any later outreach system.

7.  MCA pilot jurisdictions and data sources after legal review.

These decisions are configuration and launch gates. They do not require a different core architecture.

8. Confirm TypeSafe account access, data processing and retention terms, allowed model version and current pricing/limits.

9. Choose owners for human labeling, baseline model, task promotion and rollback; validate projected volume and acceptable payback.

10. Approve per-task thresholds only after held-out evaluation; decide which tasks remain baseline or manual.

# References

OpenAI API Responses reference, including structured output and function-tool support: https://developers.openai.com/api/reference/resources/responses/methods/create

Anthropic structured outputs and strict tool use: https://platform.claude.com/docs/en/build-with-claude/structured-outputs

Ollama structured outputs: https://docs.ollama.com/capabilities/structured-outputs

Ollama tool calling: https://docs.ollama.com/capabilities/tool-calling

ScrapeGraphAI documentation index and v2 services: https://docs.scrapegraphai.com/llms.txt

ScrapeGraphAI MCP server documentation: https://docs.scrapegraphai.com/services/mcp-server/introduction

FTC CAN-SPAM compliance guide: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

FTC Telemarketing Sales Rule guide: https://www.ftc.gov/business-guidance/resources/complying-telemarketing-sales-rule

FCC consent revocation order and implementation materials: https://docs.fcc.gov/public/attachments/FCC-24-24A1.pdf

## Jev research sources

Checked 21 September 2026. Vendor facts are distinguished from S64 design requirements and proposed test thresholds. Existing non-Jev references are carried forward from version 1.1; they are not a fresh legal or whole-stack certification.

[J1] TypeSafe Introduction — https://docs.typesafe.ai/introduction

[J2] TypeSafe Primitives — https://docs.typesafe.ai/primitives

[J3] TypeSafe Models and pricing — https://docs.typesafe.ai/models

[J4] TypeSafe Quick start — https://docs.typesafe.ai/introduction/quickstart

[J5] TypeSafe Python SDK — https://docs.typesafe.ai/sdk/python

[J6] TypeSafe Confidence — https://docs.typesafe.ai/confidence

[J7] TypeSafe Noul — https://docs.typesafe.ai/primitives/noul

[J8] TypeSafe API reference — https://docs.typesafe.ai/api

# Glossary

Artifact: Raw or normalized content retained in object storage, such as HTML, a screenshot, or a provider response.

Campaign Specification: Validated instructions for one lead-generation objective, including target, limits, sources, pack, and delivery rules.

Candidate: A lightweight business record produced during discovery before identity resolution and deep inspection.

Evidence graph: Links from a published reason to its signal, observations, artifacts, and source locations.

Lead Pack: A versioned configuration bundle that defines vertical schemas, sources, detectors, signals, scoring, prompts, and compliance limits.

Observation: A typed statement about a field at a point in time, with state, value, method, and provenance.

Signal: A campaign-specific interpretation derived from one or more observations.

Snapshot: An immutable published representation of a lead and its score at a particular version.

Decision: A typed model assessment tied to specific source inputs, question and policy versions.

Abstention: A valid assessment that does not meet the task policy for automated acceptance.

Shadow mode: Evaluate Jev alongside the baseline without letting Jev affect published leads.

Noul: TypeSafe’s yes-or-no probability primitive. Not a severity score or source-verification guarantee.
