# Semester Plan Completion Checklist

**Team 3 — November 26, 2026**

The planned implementation, evidence, and final written materials are complete
for the documented project scope. Milestone 8 remains open for the presenters'
rehearsal, live delivery, and course-site submission confirmations.

## Milestone Review

| Milestone | Status | Completion evidence |
|---|---|---|
| 1. Setup and design | Complete | Research, repository structure, field definitions, parser design and evidence templates under `docs/`. |
| 2. Lab image and boot-sector parser | Complete within recorded lab scope | Image register, partition/boot results and Windows comparison evidence. Exact historical guest configuration details not retained are disclosed in the report. |
| 3. MFT parser and known-file listing | Complete | Eight-file manifest, MFT records, file lengths and parser evidence. |
| 4. Attributes and controlled hiding | Complete | Attribute parser, manual ADS workflow, slack-copy procedure and both payload manifests. |
| 5. Midterm package | Complete | Midterm report submitted October 11; October 12–18 schedule adjustment documented in the plan. |
| 6. Recovery implementation | Complete | Read-only stream/slack recovery, saved reports, expected hashes and recorded successful exports. |
| 7. Test campaign and evidence | Complete within stated test coverage | Dated Windows checks; eight team-confirmed original-file matches; 68-test release and seven acceptance checks; 73-test report branch; 50-sample recovery and 100-image detection campaigns. Unsupported features and evidence limits remain explicit. |
| 8. Final materials and delivery | Materials complete; live delivery pending | Signed/dated report, slides, project summary, contribution appendix, README instructions and demonstration guide are prepared. Checklist below records the remaining delivery steps. |

## Final Material Checklist

- [x] Python parser and read-only forensic extractor.
- [x] Manual ADS creation and controlled slack embedding documentation.
- [x] Image identities, payload manifests, hashes, screenshots and hexdumps.
- [x] Test results, expected failure cases, supported boundaries and limitations.
- [x] Reproducible synthetic dataset and execution instructions.
- [x] Code release identified by immutable tag `v1.0-final`.
- [x] [GitHub Release published November 29](https://github.com/Lcurtis1Broncos/CSC-481-Capstone-Group/releases/tag/v1.0-final), using the existing verified code tag.
- [x] Final report, with both signatures and dates on PDF page 2.
- [x] Final presentation slides and matching outline.
- [x] Standalone [project summary](PROJECT_SUMMARY.md).
- [x] Contribution record in the report appendix and dated repository history.
- [x] Demo commands, expected results, fallback and rehearsal checklist.

## Remaining Delivery Confirmations

- [ ] Lucas and Jeff rehearse 10 minutes of slides, followed by a separate
  8-minute demonstration and 5-minute Q&A, with agreed handoffs, readable
  screen sharing and backup evidence. One member hosts the demo environment;
  the other may participate through Teams remote control.
- [ ] Deliver the presentation and parser/recovery demonstration. The semester
  plan lists November 29; follow the professor's assigned presentation slot.
- [ ] Team leader uploads the signed final report **PDF directly to Canvas**
  and checks the submission receipt. Its 35 chapter pages meet the 25–35-page
  main-body requirement; preliminary pages, references and appendices are excluded.
- [ ] Team leader uploads the final **presentation slides directly to Canvas**
  and checks the submission receipt. GitHub publication of the report/slides
  is optional and does not replace these Canvas uploads.
- [ ] Team leader submits the complete code repository or ZIP as instructed
  in Complete Code, with source, datasets or generation scripts, execution
  README, and the GitHub release/tag `v1.0-final`.

GitHub publication makes the files available for review; it does not complete
the course-site submission or establish that the live presentation occurred.
Close milestone 8 only when these confirmations are supplied.

## Review Links

- [Semester plan](../docs/semester_plan.md)
- [Signed and dated final report](NTFS_Filesystem_Steganography_and_Forensic_MFT_Parser_final_report.pdf)
- [Demonstration and rehearsal guide](../presentation/DEMO_GUIDE.md)
- [Code release checklist](COMPLETE_CODE_CHECKLIST.md)
