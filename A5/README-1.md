# RADME A5

# A5 – Project Reflection

**Course:** 41934 Advanced BIM  
**Group:** ARC_26_01  
**Discipline:** Architectural Engineering

## 1. Project Overview

Throughout A1–A5, our group has explored how OpenBIM
and automated IFC data analysis can support the
architectural design process.

Our use case focuses on automating the assessment
of facade materials and colours in relation to DTU's
architectural design guidelines, translating qualitative
architectural requirements into measurable parameters.

## 2. Project Deliverables

The following assignments document the development
of our project:

| Assignment | Description | Delivery |
|---|---|---|
| A1 – Forensic BIM | Exploration of the IFC model | [A1](../A1) |
| A2 – Use Case | Definition of our facade screening use case | [A2](../A2) |
| A3 – Teach | Development of our OpenBIM tutorial | [A3](../A3) |
| A4 – Tool | Development and documentation of our automated facade screening tool | [A4](../A4) |
| A5 – Reflect | Project reflection and wrap-up | [A5](./README.md) |

## 3. Summary of Peer Feedback

The feedback we received was generally positive,
particularly regarding the relevance of our use case
to the architectural discipline and how we translated
a subjective topic such as facade aesthetics into
measurable parameters.

The inclusion of multiple IFC classes, the clarity
of our workflow diagram and the distinction between
compliant, non-compliant and missing information
were highlighted as strengths.

The main suggestions for improvement concerned:

- Classification of RGB values into colour categories.
- Categorisation of material names.
- Identification of facade elements when the
  IsExternal property is missing.
- Assessment of elements containing multiple materials.

The feedback highlighted the importance of defining
explicit classification rules and assumptions to
ensure that the automated assessment is transparent,
consistent and reproducible.

## 4. Evaluation of the Use Case

Our tool addresses the initial use case by automating
parts of the assessment of facade materials and colours.

The tool is primarily intended for Stage C – Design
Development, where facade materials and colours have
been assigned, but changes can still be implemented
before finalising the design.

However, the tool should be considered a screening
tool rather than a complete compliance assessment,
as its reliability depends on the quality of the
available IFC data and the defined assessment criteria.

## 5. Project Wrap-up

Throughout A1–A5, we progressed from exploring an
existing IFC model to defining a relevant use case,
sharing knowledge through a tutorial and developing
our own automated assessment tool.

The project demonstrates how OpenBIM can support
architectural decision-making beyond conventional
modelling by making building information accessible
for automated analysis.

It also highlights the challenges of translating
qualitative architectural requirements into
quantitative assessment criteria.

Further development could focus on refining the
classification logic and improving the applicability
of the tool across different IFC models.

Overall, the project demonstrates the potential
of OpenBIM to support a more efficient and
data-driven architectural design process.

