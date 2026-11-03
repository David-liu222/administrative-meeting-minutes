---
name: administrative-meeting-minutes
description: Draft, revise, and format formal Chinese administrative meeting minutes for departmental weekly meetings, reception reviews, and rectification deployments. Use when notes, recordings, a Word template, screenshots, or a user-reviewed Word document must become an editable DOCX that strictly follows the confirmed template and formatting rules.
---

# 行政会议纪要

Use the latest Word template explicitly provided by the user as the visual authority. Read `references/format-rules.md` before drafting. This public skill intentionally contains no company records, attendee lists, meeting content, or internal Word templates.

## Workflow

1. Separate the authorities: the latest explicit Word template controls layout; a user-reviewed final DOCX or screenshot controls any explicitly shown meeting-family-specific formatting; notes and recordings control facts and wording.
2. If the supplied template is a macro-free `.docm`, run `scripts/copy_macro_free_docm_as_docx.py` to make a working `.docx` copy. Never overwrite the original `.docm`.
3. Verify names, figures, responsibilities, deadlines, and speaker attributions before drafting. Use speaker order only as evidence organization unless the user expressly asks for a speaker-by-speaker record.
4. Copy the selected template to a new output file. Edit the copy in place; preserve page setup, footer/page numbers, font runs, indentation, line spacing, title block, and closing patterns.
5. Render the completed DOCX, inspect every page, and repair layout defects. Do not use a headless-office save as the editing mechanism for a template-controlled document.

## Metadata and numbering

- Follow the supplied template's metadata order. Do not add a host, serial-number, or other metadata field unless the user explicitly requests it.
- Use the latest user-confirmed screenshot or list for attendee and recipient order. Read a screenshot from left to right within each row, then continue to the next row; preserve internal name spacing. Reorder by verified grade only when the user explicitly requests that for the current meeting; never infer an order from titles, departments, seniority, or assumed reporting lines. Follow the current confirmed row layout in `references/format-rules.md`.
- For a reception review that uses the confirmed pattern, format the agenda as `会议议题：  一、……`, followed by `二、……` and `三、……` on separate aligned lines. Use Chinese `一、` through `五、` for first-level sections and Arabic `1.`、`2.` … for ordinary items beneath a section.
- Keep each issue next to its unnumbered `解决办法：` paragraph.

## DOCX controls

- Clone matching paragraphs from the selected template instead of using generic Word heading/list presets or rebuilding from a blank document.
- Apply the template's page size, margins, title fonts, paragraph rhythm, header/footer relationships, and page-number field. A reviewed final document overrides an older template only for the formatting it explicitly demonstrates.
- When the confirmed pattern is requested, use bold 仿宋 14 pt for first-level section titles, left aligned with a two-character first-line indent, exact 27 pt line spacing, and 0.5 line before and after.
- Turn off `孤行控制`, `与下段同页`, `段中不分页`, and `段前分页` on every editable paragraph. Set their OOXML values explicitly to `0`, including blank spacers and closing paragraphs.
- Preserve only the supplied, source-supported facts. Do not copy people, dates, recipient lists, responsibilities, or substantive content from a prior document.

## Privacy boundary

- Keep raw recordings, attendee lists, internal templates, finalized meeting minutes, and personnel or company data outside this public skill repository.
- Before publishing a derivative, inspect the full file list and text for names, phone numbers, dates, company names, meeting details, and embedded document metadata.

## Final deliverable

Return an editable `.docx` unless the user also requests PDF or a separate rectification ledger. State unresolved factual fields plainly.
