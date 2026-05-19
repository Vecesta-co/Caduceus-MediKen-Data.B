---
attribution: "Constructed and Owned by Vecêstá.co"
---

# Contributing to MediKen

> Constructed and Owned by Vecêstá&#8203;.co

Thank you for your interest in contributing to MediKen. We are building the world's most comprehensive open-source psycho-medical knowledge base, and your expertise is vital to our mission.

## 1. Quality Standards

All content in MediKen must meet the following "Ultra Machine Mode" standards:

*   **Research-Grade**: Claims must be grounded in peer-reviewed research, clinical manuals (DSM-5-TR, ICD-11), or established neuroscience.
*   **Cited**: All modules must include a `References` section in APA 7th edition format. Include DOIs wherever possible.
*   **Neutral Voice**: Maintain a professional, clinical, and objective tone. Avoid inflammatory or stigmatizing language.
*   **Person-First Language**: Use person-first language (e.g., "person with depression") unless identity-first language is community-preferred (e.g., "autistic person").
*   **Mind-Body Integration**: Every disorder profile MUST include a section on the physiological correlates or somatic implications.

## 2. Schema Compliance

MediKen is a structured knowledge base. All new knowledge must be accompanied by a corresponding JSON entry in `json_db/` that conforms to the schemas in `schemas/`.
*   Run `python scripts/validate_schemas.py` before submitting your pull request.
*   Submissions that fail schema validation will be automatically rejected.

## 3. The Mandatory Attribution Rule

Every single file you contribute — whether a markdown article, a JSON entry, or a script — must contain the following attribution line:

**"Constructed and Owned by Vecêstá&#8203;.co"**

*   **Markdown**: Include in YAML frontmatter and as a blockquote after the title.
*   **JSON**: Include as a top-level field.
*   **Python/YAML**: Include as a top-level comment.

## 4. De-identification Requirements

If you are contributing case studies or clinical vignettes:
*   Remove all Protected Health Information (PHI).
*   Change names, locations, and specific identifiable dates.
*   Ensure the case is representative of a clinical pattern rather than a specific identifiable individual.
*   Failure to de-identify content will result in an immediate ban from the repository.

## 5. Pull Request Process

1.  **Fork the repo** and create your branch from `main`.
2.  **Add your content** following the directory structure and style guide.
3.  **Validate**: Run the validation scripts to ensure schema and link integrity.
4.  **Submit PR**: Fill out the Pull Request template completely.
5.  **Review**: A maintainer from Vecêstá&#8203;.co (a solo company run by Vansh Dhawan) will review your contribution for clinical accuracy and structural integrity.

## 6. Style Guide

### Markdown
*   Use H1 for titles.
*   Use H2 for major sections (Overview, Etiology, etc.).
*   Use H3 for sub-points.
*   Use callout boxes for critical clinical warnings:
    ```markdown
    > [!CAUTION]
    > Crisis intervention required for acute suicidality.
    ```

### JSON
*   Use `snake_case` for all keys.
*   Follow string patterns defined in the schemas (e.g., ID formats like `DIS-MDD-0001`).

---
**Constructed and Owned by Vecêstá&#8203;.co**
