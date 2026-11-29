# NTFS Recovery Demonstration

Demonstrate how the parser identifies the known ADS and document slack,
then recover both markers and compare their lengths and SHA-256 hashes.
Use the existing Python tools from the VS Code PowerShell terminal.

The professor's clarified format is **10 minutes of slides, then an 8-minute
live demonstration, then 5 minutes of Q&A** (23 minutes total).
Complete the slideshow before switching to the terminal. Whole-image hashing
is preparation and follow-up work because the source is 8 GiB
(8,589,930,496 bytes); it can take several minutes.

| Session time | Presenter | Focus |
|---|---|---|
| 0:00–10:00 | Lucas leads; Jeff contributes technical explanations | Complete the 17-slide presentation, including results and limitations. |
| 10:00–18:00 | Jeff hosts; Lucas participates | Run the separate demonstration below. |
| 18:00–23:00 | Both | Answer questions. |

Use the slides as visual support rather than reading every table or hash.

## Demo host and handoff

Only one member needs to host and screen-share the environment. Jeff's laptop
is the suggested host because it contains the working image and tools.
The professor permits Lucas to participate using Microsoft Teams remote
control; both members can also explain the results verbally. Agree on the
handoff before the session.

At the end of the slides, Lucas can say:

> We will now switch to our live environment. Jeff will show how the parser
> identifies the two storage locations, recovers their contents, and verifies
> the results. I will help explain the findings.

## Eight-minute demo schedule

Times below restart at zero when the live demonstration begins.

| Demo time | Action |
|---|---|
| 0:00–0:45 | Explain the image, read-only recovery and two hiding locations. |
| 0:45–2:00 | Show records 41 and 58; explain resident/nonresident content and slack. |
| 2:00–3:15 | Recover the named ADS; show 36 bytes and the original-hash match. |
| 3:15–4:30 | Recover the bounded slack marker; show 25 bytes and its hash match. |
| 4:30–5:30 | Display both marker strings and independently hash the output files. |
| 5:30–6:30 | Demonstrate refusal to overwrite an existing output file. |
| 6:30–7:30 | Explain the three hash comparisons, evidence provenance and scope limits. |
| 7:30–8:00 | Summarize the observed results and transition to Q&A. |

## Before presenting

- Open the repository folder in VS Code and increase the terminal text size
  until commands and results are readable on screen.
- Have the slides, signed report and saved evidence available. Complete the
  10-minute slideshow before handing over to the separate live demonstration.
- Check that `NTFS_Forensic_Baseline_ADS_Slack_Working_RAW.dd` is present.
- Run `py -m unittest discover -s tests -v` before the presentation. The current
  branch contains 73 tests; the tagged November 24 release contains 68.
  Keep the result available rather than scrolling
  through the entire suite during the demonstration.
- Use a new output directory for every rehearsal. Do not delete or replace
  existing evidence to make a command run again.

Run these commands from the repository root. They set up the paths, create a
new output folder, and verify the expected source-image hash:

```powershell
$demoImage = Join-Path $PWD 'NTFS_Forensic_Baseline_ADS_Slack_Working_RAW.dd'
$demoOutput = Join-Path $PWD ('demo_output_' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $demoOutput | Out-Null
$demoExpectedImageHash = 'D54886033D5ED8E6B9BA5C58EF60A414C3F2202BD1A2F6A5A7D407D499BCA5C7'
$demoImageBefore = (Get-FileHash -LiteralPath $demoImage -Algorithm SHA256).Hash
if ($demoImageBefore -ne $demoExpectedImageHash) { throw 'Wrong image or unexpected image change. Stop and check the source.' }
```

Keep this terminal session open so its variables remain available. If the
hash comparison fails, stop rather than changing the expected hash to match
an unexplained image. Avoid other programs writing to the image during the run.

## 1 Explain the two locations

Say:

> Our project examines two places ordinary file viewing can overlook. An ADS
> is a separate named data stream attached to a file. Slack is the unused
> tail of the last cluster containing a nonresident file's content. We placed
> known markers in both locations so we could verify recovery.

## 2 Show the parser output

```powershell
py code/ntfs_image_reader.py $demoImage --show-record 41 --show-record 58
```

Point out these fields rather than reading every line:

| Record | What to show | Meaning |
|---|---|---|
| 41 | `Testfile.docx`, nonresident, logical size 13,437 bytes | The document's normal content is stored in clusters. |
| 41 | Slack offset 16,049,277; length 2,947 bytes | The calculated unused tail after normal content. |
| 58 | `hostfile.txt`, stream `CapstoneEvidence`, resident, 36 bytes | The named hidden payload is inside the MFT record. |

Say:

> The record offset locates metadata. Data-run image offsets locate
> nonresident content. This ADS is resident, so its content comes from the
> validated MFT record. The recovery tool restores the record's sector tails
> before exporting resident bytes.

If the metadata output is too long, use the smaller recovery location views:

```powershell
py code/ntfs_recovery.py $demoImage --record 58 --stream CapstoneEvidence
py code/ntfs_recovery.py $demoImage --record 41 --slack-length 25
```

## 3 Recover the named ADS

```powershell
$demoAds = py code/ntfs_recovery.py $demoImage --record 58 --stream CapstoneEvidence --output (Join-Path $demoOutput 'ads.bin') | ConvertFrom-Json
if ($LASTEXITCODE -ne 0) { throw 'ADS recovery failed.' }
$demoAds | Select-Object host_filename, stream_name, resident, recovered_length, recovered_sha256 | Format-List
$demoAdsMatches = $demoAds.recovered_length -eq 36 -and $demoAds.recovered_sha256 -eq 'E3CB29B996899849E804A8FD7DB33F7CCECBCB2569005353BD082D320D0D997E'
"ADS length and original hash match: $demoAdsMatches"
```

Expected: **36 bytes**, named stream **CapstoneEvidence**, and **True** for
the comparison. If it prints False, stop and investigate the mismatch.

Say:

> We explicitly selected the named stream. The unnamed host stream contains
> different content. The recovered ADS has the expected length and matches
> the original payload hash recorded in our earlier manifest.

## 4 Recover the slack marker

```powershell
$demoSlack = py code/ntfs_recovery.py $demoImage --record 41 --slack-length 25 --output (Join-Path $demoOutput 'slack.bin') | ConvertFrom-Json
if ($LASTEXITCODE -ne 0) { throw 'Slack recovery failed.' }
$demoSlack | Select-Object host_filename, recovery_kind, host_logical_size, recovered_length, recovered_sha256 | Format-List
$demoSlackMatches = $demoSlack.recovered_length -eq 25 -and $demoSlack.recovered_sha256 -eq '3BF8F582FF237AD7F739D39EDCF54CB35E0E6FDFD75AD47CA55F3598629390F2'
"Slack length and original hash match: $demoSlackMatches"
```

Expected: **25 bytes**, recovery kind **slack_payload**, and **True**.

Say:

> The available slack is 2,947 bytes, but our known marker occupies only 25.
> We recover those 25 bytes instead of exporting the whole unused tail.
> Their hash matches the original slack-payload manifest.

## 5 Show the recovered content and independently hash it

```powershell
Get-Content -LiteralPath (Join-Path $demoOutput 'ads.bin') -Raw
Get-Content -LiteralPath (Join-Path $demoOutput 'slack.bin') -Raw
$demoAdsFileHash = (Get-FileHash -LiteralPath (Join-Path $demoOutput 'ads.bin') -Algorithm SHA256).Hash
$demoSlackFileHash = (Get-FileHash -LiteralPath (Join-Path $demoOutput 'slack.bin') -Algorithm SHA256).Hash
"ADS output file matches original: $($demoAdsFileHash -eq 'E3CB29B996899849E804A8FD7DB33F7CCECBCB2569005353BD082D320D0D997E')"
"Slack output file matches original: $($demoSlackFileHash -eq '3BF8F582FF237AD7F739D39EDCF54CB35E0E6FDFD75AD47CA55F3598629390F2')"
```

Expected strings: `CAPSTONE_ADS_TEST_20261001_Team3_001` and
`TEAM3_SLACK_TEST_20261008`. Both independent file-hash comparisons should be
True. These are deliberate plaintext laboratory markers, not encrypted data.

Say:

> We can now see the recovered bytes. PowerShell independently calculates
> their hashes from the output files, and they agree with the original marker
> manifests. This checks more than a filename or a matching byte count.

## 6 Show a controlled safety refusal

The ADS output already exists from step 3. Repeat the export to that same
destination without removing it:

```powershell
$demoProtectedOutput = Join-Path $demoOutput 'ads.bin'
$demoProtectedHashBefore = (Get-FileHash -LiteralPath $demoProtectedOutput -Algorithm SHA256).Hash
py code/ntfs_recovery.py $demoImage --record 58 --stream CapstoneEvidence --output $demoProtectedOutput
$demoRefusalCode = $LASTEXITCODE
$demoProtectedHashAfter = (Get-FileHash -LiteralPath $demoProtectedOutput -Algorithm SHA256).Hash
"Existing output refused: $($demoRefusalCode -eq 2)"
"Existing output unchanged: $($demoProtectedHashBefore -eq $demoProtectedHashAfter)"
if ($demoRefusalCode -ne 2 -or $demoProtectedHashBefore -ne $demoProtectedHashAfter) { throw 'Unexpected safety-test result. Stop and investigate.' }
```

Expected: a destination error, exit code 2, and True for both comparisons.
This is an intentional negative test. Do not delete the output or alter the
image to make it succeed.

Say:

> The extractor refuses to overwrite an existing file. That error is the
> expected result of this safety test, and the existing output stayed unchanged.

## 7 Explain verification and limitations

Say:

> A payload hash checks the recovered hidden marker. A baseline-file hash
> checks an original ordinary file. An image hash checks the entire disk
> image. We keep those comparisons separate. Matching a filename or length
> alone does not prove that a recovered file matches its original contents.

For the baseline files, say:

> The team confirmed that the original SHA-256 hashes match the recorded
> recovered hashes for all eight ordinary files on November 25. That comparison
> is separate from the two hidden-marker checks.

See the [dated comparison record](../docs/baseline_hash_verification.md).

These quick recovery commands display measured output hashes; the explicit
PowerShell comparisons above check them against the original expectations.
They do not create new integrated verification reports or automatically
hash the complete source before and after each export. The saved historical
JSON reports demonstrate that reporting workflow. Run the final source
check below before claiming preservation for this new demonstration.

Add:

> These are controlled recovery results. Fragmented MFT storage, attribute
> lists, encrypted recovery and general unknown-payload discovery remain
> outside our implemented scope.

Close the demo:

> We located the two documented storage locations, recovered both markers,
> matched their original hashes, and demonstrated safe output handling.
> We are ready for questions.

Do not claim this new run preserved the entire image until the follow-up hash
finishes and matches. Saved earlier evidence can be shown as a dated prior run.

## After the demonstration

Check the full source image again in the same terminal:

```powershell
$demoImageAfter = (Get-FileHash -LiteralPath $demoImage -Algorithm SHA256).Hash
$demoSourceUnchanged = $demoImageBefore -eq $demoImageAfter
"Source image unchanged during this demonstration: $demoSourceUnchanged"
if (-not $demoSourceUnchanged) { throw 'Source hash changed. Do not mark the demonstration as verified.' }
```

Keep the two recovered files and capture the comparison results. Mark the
rehearsal complete only after the payload comparisons and source check pass.

## If the large image is unavailable

Use the existing portable acceptance workflow:

```powershell
$demoFallback = Join-Path $PWD ('submission_check_' + [guid]::NewGuid().ToString('N'))
py tests/verify_submission.py $demoFallback
```

Explain that this is the **synthetic 32 KB test fixture**, with different
record numbers and offsets from the Windows lab image. It demonstrates
supported recovery and failure handling but does not replace the original
Windows experiment or verify the eight baseline-file hashes.

## Five-minute Q&A preparation

- **Why not use length alone?** Different content can have the same length;
  comparison with the original SHA-256 checks content integrity.
- **What is resident data?** Content stored inside the MFT record. Nonresident
  content is stored in clusters identified by data runs.
- **Why recover only 25 slack bytes?** The known marker is 25 bytes; the available
  tail is 2,947 bytes. Our bounded selection exports only the documented payload.
- **Does ADS prove malicious concealment?** No. Legitimate streams caused false
  positives in our screening experiment.
- **Why did the slack detector miss transformed markers?** It searched for a
  fixed plaintext signature. Altered bytes did not match that signature.

## Rehearsal checklist

- [ ] Lucas and Jeff have agreed on the handoff and speaking order.
- [ ] Terminal text and slide text are readable when screen sharing.
- [ ] The correct working-image hash matches before the run.
- [ ] ADS recovery returns 36 bytes and its comparison is True.
- [ ] Slack recovery returns 25 bytes and its comparison is True.
- [ ] The source-image hash matches after the run.
- [ ] The slides fit 10 minutes, followed by a separate 8-minute demonstration.
- [ ] Both members are prepared for 5 minutes of Q&A.
- [ ] One demo host is chosen and any Teams remote-control handoff is agreed.
- [ ] Output-file hashes match and the intentional overwrite refusal behaves as expected.
- [ ] Both presenters can explain resident content, nonresident content,
      slack, and the three kinds of hashes.
- [ ] Slides use dated test counts and the current eight-file plan.
- [ ] Original-file hash claims agree with the latest recorded comparisons.
- [ ] Slides, report, and saved evidence are accessible for backup.

The speaking rehearsal and actual elapsed time remain to be confirmed by the presenters.
# November 25 detection-results talking point

Slide 13 now reports a separate 100-image experiment. The reconciled deck has
17 slides and preserves Lucas's 16 original slides. Named-stream screening
found all 25 hidden ADS cases but also flagged ten legitimate named streams:
100% detection and 40% false positives. The slack signature found all 15
plaintext markers and missed ten transformed markers: 60% detection and
40% evasion, with no false positives among 25 controls. Both methods had
80% accuracy on their deliberately balanced 50-case groups.

Explain: "A named stream is a reason to inspect, not proof of concealment.
A literal marker search can miss changed bytes. These rates describe our
constructed test cases, not all Windows files." Keep this to about 30 seconds
within the 10-minute slideshow. The separate live demo has its own eight-minute
slot; no additional detection-campaign run is needed during that slot.
The latest report-branch suite passed 73 tests; the tagged release passed
68 tests and seven acceptance checks on November 24.
