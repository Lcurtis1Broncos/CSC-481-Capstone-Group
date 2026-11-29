"""Read-only comparison of recovered demo files with original marker manifests.

Expectations: docs/week7_ads_payload_manifest.md and
reports/evidence/week8/w8_slack_payload_manifest.json.
This presentation helper does not recover content or check the source image.
"""

import argparse
import hashlib
from pathlib import Path

EXPECTATIONS = (
    ("ADS", "ads.bin", 36,
     "E3CB29B996899849E804A8FD7DB33F7CCECBCB2569005353BD082D320D0D997E"),
    ("Slack", "slack.bin", 25,
     "3BF8F582FF237AD7F739D39EDCF54CB35E0E6FDFD75AD47CA55F3598629390F2"),
)


def verify(directory):
    results = []
    for label, filename, expected_length, expected_hash in EXPECTATIONS:
        path = directory / filename
        try:
            with path.open("rb") as source:
                actual_hash = hashlib.file_digest(source, "sha256").hexdigest().upper()
            actual_length = path.stat().st_size
            matched = actual_length == expected_length and actual_hash == expected_hash
            results.append((label, matched, actual_length, None))
        except OSError as error:
            results.append((label, False, None, str(error)))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="folder containing ads.bin and slack.bin")
    args = parser.parse_args()
    results = verify(args.directory)
    print("Recovered payload verification")
    for label, matched, length, error in results:
        if error:
            print(f"{label}: FAIL | could not read the recovered file")
        elif matched:
            print(f"{label}: PASS | {length} bytes | original SHA-256 matches")
        else:
            print(f"{label}: FAIL | {length} bytes | original length or SHA-256 differs")
    passed = all(item[1] for item in results)
    print("Both recovered payloads match their recorded originals." if passed else
          "Verification failed. Stop and investigate; do not claim a match.")
    print("Source-image preservation is checked separately.")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
