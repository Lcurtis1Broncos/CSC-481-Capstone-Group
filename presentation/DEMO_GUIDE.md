# NTFS Recovery Demonstration

**Format: 10-minute slideshow, separate 8-minute live demo, then 5-minute Q&A.**

Complete the slides first. The live demo follows the same topics: the parser,
ADS, file slack, recovery verification, and safe output handling. Run one short
command at a time. Explain the result before moving on.

## Prepare before screen sharing

Open the project folder in VS Code:

`C:/Users/jeffp/Documents/quickstart/CSC-481-Capstone-Group`

Open a PowerShell terminal. Run the setup below before starting the eight-minute
timer. It chooses the working image, creates a new output folder, and checks
the image against its recorded original expectation.

```powershell
$image = Join-Path $PWD 'NTFS_Forensic_Baseline_ADS_Slack_Working_RAW.dd'
$out = Join-Path $PWD ('demo_output_' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $out | Out-Null
$expectedImageHash = 'D54886033D5ED8E6B9BA5C58EF60A414C3F2202BD1A2F6A5A7D407D499BCA5C7'
$before = (Get-FileHash -LiteralPath $image -Algorithm SHA256).Hash
if ($before -ne $expectedImageHash) { throw 'Unexpected image hash. Stop and check the source.' }
```

Wait for hashing to finish. It can take several minutes because the image is
8 GiB. If the block reports an error, stop. Do not change the expected hash
to make an unexplained image pass.

- Keep this terminal open; `$image` and `$out` are the prepared paths.
- Make terminal text readable. Run `Clear-Host` after preparation.
- Keep the slides, signed report and saved evidence available.
- Before presenting, run `py -m unittest discover -s tests -v`. The current
  branch has 73 tests; the tagged November 24 release has 68.
- Each rehearsal needs a fresh output folder. Rerun setup before another run;
  preserve earlier outputs.
- One member hosts and screen-shares. Jeff's laptop is the suggested host.
  The professor permits Lucas to participate through Teams remote control.
  Agree on the speaking handoff before starting.

## Eight-minute running order

| Demo time | Topic | Slides it reinforces |
|---|---|---|
| 0:00–1:00 | List the lab file records and choose the two demonstration hosts | 5–8: structures, parser, geometry and image lineage |
| 1:00–2:00 | Inspect the ADS host and named stream | 9: ADS experiment |
| 2:00–3:00 | Recover and display the ADS marker | 9: ADS experiment |
| 3:00–4:00 | Inspect the document and calculated slack | 10: slack experiment |
| 4:00–5:00 | Recover and display the slack marker | 10: slack experiment |
| 5:00–6:00 | Show original-payload verification results | 11–12: verification and recorded tests |
| 6:00–7:00 | Demonstrate output protection | 6: fail safely |
| 7:00–8:00 | Summarize findings and limits; transition to Q&A | 14–15: lessons and achieved outcome |

Lucas can hand over with:

> We will now show the same workflow in our live environment: identify the
> storage locations, recover the two markers, and verify what came back.

## 1 List the files and choose the two examples

Say:

> This is the working disk image from our controlled NTFS laboratory.
> The parser reads its filesystem metadata. Recovered data goes into a new
> output folder, separate from the source image.

You do not need to show the setup commands or type hash strings during the demo.

Run:

```powershell
py code/ntfs_image_reader.py $image --list-files 64
```

Scroll to **MFT file-name listing**. It includes NTFS system entries, the eight
baseline files and the ADS host. Choose these two entries:

| Record | Host file | What we will demonstrate |
|---|---|---|
| 58 | `hostfile.txt` | Its named `CapstoneEvidence` stream is resident: the 36-byte ADS content is inside the MFT record. |
| 41 | `Testfile.docx` | Its ordinary data is nonresident; the final allocated cluster contains the 25-byte slack marker. |

Say:

> We begin by listing the file records from the image. We will use hostfile.txt
> to demonstrate the resident ADS, and Testfile.docx to demonstrate data in
> file slack. The record numbers let us inspect each example more closely.

The number 64 is the number of MFT records scanned, not a file count. This
bounded scan includes the documented lab examples; it is not a complete
recursive inventory of an arbitrary volume. The filename listing shows host
files; the next steps inspect their data attributes and hidden-marker locations.

## 2 Inspect the ADS host

Run:

```powershell
py code/ntfs_image_reader.py $image --show-record 58
```

Point out `hostfile.txt`, the named stream `CapstoneEvidence`, its
**resident** state and **36-byte** size. The unnamed stream is a separate
31-byte stream.

Say:

> This is the stream from our ADS slide. It is resident, so its content is
> inside the MFT record. We select the stream by its exact name.

The output also includes geometry and metadata. Focus on those four fields;
you do not need to explain every line of the hex display.

## 3 Recover and show the ADS marker

Run these commands one at a time:

```powershell
py code/ntfs_recovery.py $image --record 58 --stream CapstoneEvidence --output "$out/ads.bin"
```

```powershell
Get-Content "$out/ads.bin"
```

Expected content: `CAPSTONE_ADS_TEST_20261001_Team3_001`.

Say:

> We recovered the named stream into a new file. Its length is 36 bytes,
> and this is the marker we deliberately placed in the laboratory.

If recovery reports an error, stop instead of continuing with an old output.

## 4 Inspect the document and its slack

Run:

```powershell
py code/ntfs_image_reader.py $image --show-record 41
```

Point out:

- File: **Testfile.docx**, nonresident.
- Logical content: **13,437 bytes**; allocated space: **16,384 bytes**.
- Final-cluster slack: **2,947 bytes**, beginning at image byte **16,049,277**.

Say:

> These are the figures from our slack slide. The normal document content is
> stored in clusters. The unused tail after its logical end is slack.
> Our marker uses only 25 bytes of that 2,947-byte tail.

The MFT record offset locates metadata; a data-run image offset locates
nonresident file content. The slack offset locates the unused tail.

## 5 Recover and show the slack marker

Run one command at a time:

```powershell
py code/ntfs_recovery.py $image --record 41 --slack-length 25 --output "$out/slack.bin"
```

```powershell
Get-Content "$out/slack.bin"
```

Expected content: `TEAM3_SLACK_TEST_20261008`.

Say:

> The tool calculates the slack location from the file's metadata.
> We requested the known 25-byte marker, and this is the recovered content.

## 6 Show the verification results

Run:

```powershell
py presentation/verify_demo.py $out
```

Expected output:

```text
Recovered payload verification
ADS: PASS | 36 bytes | original SHA-256 matches
Slack: PASS | 25 bytes | original SHA-256 matches
Both recovered payloads match their recorded originals.
Source-image preservation is checked separately.
```

Say:

> This checks the two actual output files against the original lengths and
> SHA-256 values in our payload manifests. Both match. Matching only the
> names or lengths would not establish the same content.

The small presentation helper independently reads and hashes the recovered
files. It makes no changes to them. It does not perform recovery or verify
the entire source image. Its original expectations come from the existing
[ADS manifest](../docs/week7_ads_payload_manifest.md) and
[slack manifest](../reports/evidence/week8/w8_slack_payload_manifest.json).

If either line says FAIL, stop and investigate. Do not claim a successful match.

## 7 Show output protection

Repeat the same ADS export:

```powershell
py code/ntfs_recovery.py $image --record 58 --stream CapstoneEvidence --output "$out/ads.bin"
```

**Expected:** a destination error because `ads.bin` already exists.

Say:

> This refusal is intentional. The tool protects existing outputs by
> requiring a new destination, rather than overwriting this recovered file.

Run the verification command again:

```powershell
py presentation/verify_demo.py $out
```

Both markers should still pass. Leave the existing files in place.

## 8 Close the demonstration

Say:

> We identified both storage locations, recovered the 36-byte ADS and
> 25-byte slack markers, matched their original hashes, and demonstrated
> output protection. These are controlled-image results. Fragmented MFT
> storage, attribute lists, encrypted recovery and general unknown-payload
> discovery remain outside our implemented scope.

A payload hash checks a hidden marker; a baseline-file hash checks an ordinary
file; an image hash checks the entire source image. The eight baseline-file
matches were team-confirmed November 25, separately from this demo's two
payload comparisons. See the [dated confirmation](../docs/baseline_hash_verification.md).

Transition to the five-minute Q&A.

## After the demo: finish the source-image check

Run in the same terminal:

```powershell
$after = (Get-FileHash -LiteralPath $image -Algorithm SHA256).Hash
"Source image unchanged: $($before -eq $after)"
if ($before -ne $after) { throw 'Source changed. Stop and investigate.' }
```

This is follow-up hashing, outside the eight-minute demonstration. Wait for
True before claiming source preservation for this particular run. Earlier
saved before/after reports can be shown as dated evidence of previous runs.
Keep the recovered files and comparison results.

## Q&A reminders

- **Resident vs nonresident:** content inside the MFT record versus content
  in clusters referenced by data runs.
- **Why only 25 slack bytes?** That is the documented marker length; the
  available tail is larger.
- **Does ADS mean malicious concealment?** No. Legitimate named streams caused
  false positives in the separate detection experiment.
- **Why were transformed markers missed?** The slack detector searched for
  a fixed plaintext signature. Altered bytes did not match it.
- **What does this demo's PASS mean?** Recovered payload length and original
  hash agree. It is not a detection-evasion result or a full-image comparison.

The detection-results slide remains part of the ten-minute slideshow. Its
100-image experiment is separate from these two live payload recoveries.

## Backup if the lab image is unavailable

Use the portable acceptance workflow:

```powershell
py tests/verify_submission.py submission_check_demo_new
```

Choose a new folder name for every run. Clearly explain that this uses the
synthetic 32 KB fixture, with different records and offsets from the Windows
lab image. It does not replace the original Windows experiment.

## Rehearsal checklist

- [ ] Slides fit 10 minutes; the separate demo fits 8 minutes.
- [ ] Both members are ready for 5 minutes of Q&A.
- [ ] Host, speaking order and any Teams control handoff are agreed.
- [ ] Terminal text is readable; the preparation hash passed.
- [ ] Both actual markers are recovered and displayed.
- [ ] Both verification lines show PASS.
- [ ] Repeating the ADS export is refused; both files still verify afterward.
- [ ] The follow-up image hash matches before claiming source preservation.
- [ ] Slides, signed report and saved evidence are available as backup.
