# Presentation

The demonstration command sequence, speaking notes and rehearsal checklist
are maintained locally. This folder publishes the slides, matching outline
and read-only verification helper.

The live commands start with a bounded MFT filename listing, then select
`hostfile.txt` (record 58) for its resident ADS and `Testfile.docx` (record 41)
for the slack example. They follow the ADS, slack and verification slides,
one short command at a time. Setup and full-image hashing are kept outside the
eight-minute demo. `verify_demo.py` independently checks the recovered files
against the existing original-payload expectations and prints readable
PASS/FAIL results; it does not change the parser or recovery implementation.

The [November 25 command check](../reports/evidence/final_demo/README.md)
confirmed both marker recoveries and source-image preservation. The full
format is 10 minutes of slides, a separate 8-minute demo, and 5 minutes of Q&A.
A timed rehearsal of those separate segments remains.

The November 29 update uses Lucas's November 28 PowerPoint as its base,
retaining all 16 existing slides, his backgrounds, layout and engineering
content. A new detection-results slide follows the verification slide,
bringing the deck to 17 slides. The matching outline now follows that order.
Verification dates distinguish the 73-test report branch from the earlier
68-test release; eight original-file hash matches are marked team-confirmed
November 25. The outdated pending-hashes statement is replaced with supported
scope limits. Disk capacity is correctly expressed as 8 GiB.

Rehearse the slideshow within 10 minutes. Allow about 30 seconds for slide 13,
then switch to the separate 8-minute live demo and 5-minute Q&A. One member
can host and screen-share; the other can participate using Teams remote
control, as clarified by the professor.

Upload the final report PDF and presentation slides directly to Canvas.
GitHub copies are optional for those two deliverables. The Complete Code
assignment still uses the GitHub code release tagged `v1.0-final`.

The [signed and dated report](../reports/NTFS_Filesystem_Steganography_and_Forensic_MFT_Parser_final_report.pdf)
and [project summary](../reports/PROJECT_SUMMARY.md) complete the written
materials. The [semester checklist](../reports/SEMESTER_COMPLETION_CHECKLIST.md)
retains the rehearsal, live delivery and course-site submission confirmations.
