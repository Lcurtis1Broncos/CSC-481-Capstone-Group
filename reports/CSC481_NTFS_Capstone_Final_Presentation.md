# CSC 481 Capstone — Final Presentation

**Source:** `CSC481_NTFS_Capstone_Final_Presentation.pptx`

## Table of contents

- [Slide 01: NTFS Filesystem Steganography and Forensic MFT Parser](#slide-01)
- [Slide 02: The Problem: Hidden Data Beyond Normal Files](#slide-02)
- [Slide 03: Project Goals and Success Criteria](#slide-03)
- [Slide 04: Controlled Lab and Evidence Workflow](#slide-04)
- [Slide 05: What the Parser Understands](#slide-05)
- [Slide 06: Our Tool: What Makes a Good MFT Parser?](#slide-06)
- [Slide 07: Baseline Image: Forensic Geometry](#slide-07)
- [Slide 08: Evidence Image Lineage](#slide-08)
- [Slide 09: Experiment 1: Alternate Data Stream](#slide-09)
- [Slide 10: Experiment 2: File Slack Recovery](#slide-10)
- [Slide 11: How Recovery Was Verified](#slide-11)
- [Slide 12: Week 13: Final Recorded Test](#slide-12)
- [Slide 13: Engineering and Forensic Lessons](#slide-13)
- [Slide 14: Desired Outcome vs. Achieved Outcome](#slide-14)
- [Slide 15: Evidence and Source Documents](#slide-15)
- [Slide 16: Questions?](#slide-16)

---

<a id="slide-01"></a>
## Slide 01: NTFS Filesystem Steganography and Forensic MFT Parser

**Finding Hidden Data in NTFS**

From a controlled disk image to reproducible forensic findings

Team 3  ·  Lucas Curtis & Jeff Perez  ·  Fall 2026

---

<a id="slide-02"></a>
## Slide 02: The Problem: Hidden Data Beyond Normal Files

### Alternate Data Streams (ADS)

A named $DATA attribute attached to an NTFS file, separate from its normal unnamed stream. ADS can store legitimate metadata or concealed content. Ordinary file listings may omit the stream; forensic tools enumerate and extract it.

### File Slack Space

Unused bytes between the logical end of a nonresident file and the end of its final allocated cluster. These bytes are outside normal file content and may retain residual or deliberately placed data. Raw-image analysis can locate them.


---

<a id="slide-03"></a>
## Slide 03: Project Goals and Success Criteria

- Build a read-only parser for NTFS disk images and MFT records
- Decode filesystem structures, attributes, and nonresident data runs
- Identify controlled ADS and file-slack payload locations
- Recover resident, nonresident, ADS, and bounded slack data
- Verify outputs using expected lengths, SHA-256 hashes, and regression tests

---

<a id="slide-04"></a>
## Slide 04: Controlled Lab and Evidence Workflow

1. **VirtualBox:** Create dedicated disk; disable BitLocker; add known files
2. **RAW image:** Export .dd; hash and preserve source; create test copies
3. **Python parser:** Read MBR, boot sector, MFT and data runs
4. **Recovery tool:** Locate named streams and bounded slack; export bytes
5. **Validation:** Compare lengths and hashes; run regression tests

Controlled ADS and slack markers were documented before recovery. Slack embedding used a separate working copy; read-only extraction and before/after SHA-256 checks protected the analyzed image.

---

<a id="slide-05"></a>
## Slide 05: What the Parser Understands

### MBR / NTFS boot

Partition offset, sector and cluster geometry

### MFT records

Record signatures, file names, metadata

### $DATA attributes

Resident data, named ADS, nonresident extents

### Data runs / slack

Fragment mapping and final-cluster unused bytes


---

<a id="slide-06"></a>
## Slide 06: Our Tool: What Makes a Good MFT Parser?

### Interpret metadata accurately

Validate FILE signatures and sector fixups; decode names, timestamps and $DATA attributes.

### Recover the correct bytes

Distinguish resident data from cluster extents; follow data runs in logical order.

### Fail safely

Reject malformed records, unsupported streams and unsafe output paths; never guess offsets.

### Produce defensible evidence

Python reader and recovery tool report offsets, lengths and hashes; preserve the source image.


---

<a id="slide-07"></a>
## Slide 07: Baseline Image: Forensic Geometry

| Metric | Value |
|---|---|
| Disk size | 8 GB |
| Partition start | LBA 2,048 / 1,048,576 bytes |
| Sector / cluster | 512 / 4,096 bytes |
| MFT record | 1,024 bytes |
| First MFT offset | 3,222,274,048 bytes |
| Volume serial | 461C98171C9803D9 |

---

<a id="slide-08"></a>
## Slide 08: Evidence Image Lineage

| Evidence ID | Image | Purpose |
|---|---|---|
| E-001 | BitLocker baseline | Retained; not usable for NTFS parsing |
| E-002 | Unencrypted baseline | Validated NTFS boot and MFT |
| E-003 | Eight-file image | Known-file name and size checks |
| E-004 | ADS-created image | Named stream and 36-byte marker |
| E-005 | ADS + slack working | 25-byte slack marker and recovery |

---

<a id="slide-09"></a>
## Slide 09: Experiment 1: Alternate Data Stream

### Controlled payload

Host: hostfile.txt  •  MFT record 58  
Stream: CapstoneEvidence  
Marker: CAPSTONE_ADS_TEST_20261001_Team3_001  
Payload: 36 bytes

### Forensic outcome

Parser identified the named resident $DATA attribute. Recovery produced 36 bytes with a SHA-256 matching the independently recorded payload value.


---

<a id="slide-10"></a>
## Slide 10: Experiment 2: File Slack Recovery

### Target file

Testfile.docx  •  MFT record 41  
Logical size: 13,437 bytes  
Allocated size: 16,384 bytes  
Cluster size: 4,096 bytes  
Final cluster: LCN 3,662

### Bounded extraction

Slack start: image byte 16,049,277  
Available slack: 2,947 bytes  
Known marker: 25 bytes  
Recovered: 25 bytes  
Expected SHA-256: matched


---

<a id="slide-11"></a>
## Slide 11: How Recovery Was Verified

| Step | Process |
|---|---|
| 1  Locate | Parse MFT, attributes, and data runs |
| 2  Extract | Export only the requested stream or slack range |
| 3  Compare | Check byte count and original SHA-256 |
| 4  Preserve | Verify source-image hash before and after |

---

<a id="slide-12"></a>
## Slide 12: Week 13: Final Recorded Test

| Result | Meaning |
|---|---|
| 73 / 73 | Regression tests passed |
| 8 / 8 | File names + lengths matched |
| 2 / 2 | Known payload hashes matched |
| Source image unchanged | SHA-256 before = SHA-256 after |

---

<a id="slide-13"></a>
## Slide 13: Engineering and Forensic Lessons

- Filesystem metadata can reveal content not shown in ordinary file views.
- Resident and nonresident data require different extraction logic.
- Data-run decoding matters when files are fragmented.
- Expected lengths alone do not prove byte-for-byte integrity.
- Reproducible tests, failure handling, and hashes make findings defensible.

---

<a id="slide-14"></a>
## Slide 14: Desired Outcome vs. Achieved Outcome

### Desired outcome

Build a reliable read-only NTFS parser; locate hidden ADS and slack; recover known payloads accurately; validate results with hashes and tests without altering evidence.

### Achieved outcome

Recovered both controlled markers (36-byte ADS and 25-byte slack) with matching SHA-256. All eight known file names and lengths matched; source image remained unchanged.

Remaining validation: original hashes for the eight baseline files; expand the test set if required.


---

<a id="slide-15"></a>
## Slide 15: Evidence and Source Documents

- docs/Baseline Evidence.md  •  image lineage and SHA-256 register
- docs/week6_known_file_manifest.md  •  eight-file validation
- docs/week7_ads_payload_manifest.md  •  controlled ADS
- reports/evidence/week8/w8_slack_payload_manifest.json  •  slack marker
- reports/evidence/week13/  •  regression and recovery validation
- reports/FORENSIC_EVIDENCE_CATALOG.md  •  screenshot index

---

<a id="slide-16"></a>
## Slide 16: Questions?

Thank you — Team 3.