# CSC 481 Capstone — Final Presentation

**Updated November 29, 2026 — 17 slides: 10-minute slideshow, separate 8-minute demo, then 5-minute Q&A.**

This outline follows the reconciled PowerPoint: Lucas’s November 28 layout and all 16 original slides are retained. Slide 13 adds the measured detection results. Current test dates, the eight-file hash confirmation, and supported boundaries agree with the final report.

## Slide 01 — Finding Hidden Data in NTFS

NTFS Filesystem Steganography

and Forensic MFT Parser

From a controlled disk image to reproducible forensic findings

Team 3  |  Lucas Curtis & Jeff Perez  |  Fall 2026

## Slide 02 — The Problem: Hidden Data Beyond Normal Files

Alternate Data Streams (ADS)

A named $DATA attribute attached to an NTFS file, separate from its normal unnamed stream. ADS can store legitimate metadata or concealed content. Ordinary file listings may omit the stream; forensic tools enumerate and extract it.

File Slack Space

Unused bytes between the logical end of a nonresident file and the end of its final allocated cluster. These bytes are outside normal file content and may retain residual or deliberately placed data. Raw-image analysis can locate them.

## Slide 03 — Project Goals and Success Criteria

Build a read-only parser for NTFS disk images and MFT records

Decode filesystem structures, attributes, and nonresident data runs

Identify controlled ADS and file-slack payload locations

Recover resident, nonresident, ADS, and bounded slack data

Verify outputs using expected lengths, SHA-256 hashes, and regression tests

## Slide 04 — Controlled Lab and Evidence Workflow

VirtualBox

Create dedicated disk; disable BitLocker; add known files

→

RAW image

Export .dd; hash and preserve source; create test copies

→

Python parser

Read MBR, boot sector, MFT and data runs

→

Recovery tool

Locate named streams and bounded slack; export bytes

→

Validation

Compare lengths and hashes; run regression tests

Controlled ADS and slack markers were documented before recovery. Slack embedding used a separate working copy; read-only extraction and before/after SHA-256 checks protected the analyzed image.

## Slide 05 — What the Parser Understands

MBR / NTFS boot

Partition offset, sector and cluster geometry

MFT records

Record signatures, file names, metadata

$DATA attributes

Resident data, named ADS, nonresident extents

Data runs / slack

Fragment mapping and final-cluster unused bytes

## Slide 06 — Our Tool: What Makes a Good MFT Parser?

Interpret metadata accurately

Validate FILE signatures and sector fixups; decode names, timestamps and $DATA attributes.

Recover the correct bytes

Distinguish resident data from cluster extents; follow data runs in logical order.

Fail safely

Reject malformed records, unsupported streams and unsafe output paths; never guess offsets.

Produce defensible evidence

Python reader and recovery tool report offsets, lengths and hashes; preserve the source image.

## Slide 07 — Baseline Image: Forensic Geometry

Disk size

8 GiB

Partition start

LBA 2,048 / 1,048,576 bytes

Sector / cluster

512 / 4,096 bytes

MFT record

1,024 bytes

First MFT offset

3,222,274,048 bytes

Volume serial

461C98171C9803D9

## Slide 08 — Evidence Image Lineage

E-001

BitLocker baseline

Retained; not usable for NTFS parsing

E-002

Unencrypted baseline

Validated NTFS boot and MFT

E-003

Eight-file image

Known-file name and size checks

E-004

ADS-created image

Named stream and 36-byte marker

E-005

ADS + slack working

25-byte slack marker and recovery

## Slide 09 — Experiment 1: Alternate Data Stream

Controlled payload

Host: hostfile.txt  •  MFT record 58

Stream: CapstoneEvidence

Marker: CAPSTONE_ADS_TEST_20261001_Team3_001

Payload: 36 bytes

Forensic outcome

Parser identified the named resident $DATA attribute. Recovery produced 36 bytes with a SHA-256 matching the independently recorded payload value.

## Slide 10 — Experiment 2: File Slack Recovery

Target file

Testfile.docx  •  MFT record 41

Logical size: 13,437 bytes

Allocated size: 16,384 bytes

Cluster size: 4,096 bytes

Final cluster: LCN 3,662

Bounded extraction

Slack start: image byte 16,049,277

Available slack: 2,947 bytes

Known marker: 25 bytes

Recovered: 25 bytes

Expected SHA-256: matched

## Slide 11 — How Recovery Was Verified

1  Locate

Parse MFT, attributes, and data runs

2  Extract

Export only the requested stream or slack range

3  Compare

Check byte count and original SHA-256

4  Preserve

Verify source-image hash before and after

## Slide 12 — Recorded Tests and Final Verification

73 / 73

Current tests passed · Nov 25

8 / 8

Original-file hashes matched

2 / 2

Known payload hashes matched

Source image unchanged

SHA-256 before = SHA-256 after

Eight file hash matches: team-confirmed Nov 25. Release: 68 tests + 7 checks (Nov 24); 50 recovery + 100 detection cases.

## Slide 13 — Detection Results and Scope

ADS screening

25 / 25 hidden streams flagged

100% detection · 0% evasion

40% false-positive rate

Legitimate streams also flagged.

Slack signature search

15 / 25 hidden markers flagged

60% detection · 40% evasion

0% false-positive rate

10 transformed markers missed.

100 synthetic images, 50 per rule; 80% accuracy each. Known records and a fixed marker; not population rates.

## Slide 14 — Engineering and Forensic Lessons

Filesystem metadata can reveal content not shown in ordinary file views.

Resident and nonresident data require different extraction logic.

Data-run decoding matters when files are fragmented.

Expected lengths alone do not prove byte-for-byte integrity.

Reproducible tests, failure handling, and hashes make findings defensible.

## Slide 15 — Desired Outcome vs. Achieved Outcome

Desired outcome

Build a reliable read-only NTFS parser; locate hidden ADS and slack; recover known payloads accurately; validate results with hashes and tests without altering evidence.

Achieved outcome

Recovered the 36-byte ADS and 25-byte slack markers with matching SHA-256. All eight baseline-file hashes matched (team-confirmed Nov 25). Source image preserved.

Scope limits: fragmented MFT, attribute lists, encrypted recovery and general unknown-payload discovery.

## Slide 16 — Evidence and Source Documents

docs/Baseline Evidence.md  •  image lineage and SHA-256 register

docs/week6_known_file_manifest.md  •  eight-file validation

docs/week7_ads_payload_manifest.md  •  controlled ADS

reports/evidence/week8/w8_slack_payload_manifest.json  •  slack marker

reports/evidence/week13/  •  regression and recovery validation

reports/FORENSIC_EVIDENCE_CATALOG.md  •  screenshot index

## Slide 17 — Questions?

## Evidence and speaking notes

The PPTX speaker notes retain Lucas’s existing notes and add sources for the updated verification, hash confirmation and detection findings. Use [the demonstration guide](DEMO_GUIDE.md) for the live commands and handoffs. The added detection slide should take about 30 seconds within the existing time limit.

Detection data: [results and definitions](../reports/evidence/final_detection/README.md). Original-file comparison: [dated confirmation](../docs/baseline_hash_verification.md).
