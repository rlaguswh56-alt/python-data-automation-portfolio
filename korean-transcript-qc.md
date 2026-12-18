# Korean Transcript QA | Demonstration

A small, fictional sample for quality-checking Korean display transcripts against a source transcript. No client data or client rules were used.

| Lexical source | Draft display text | QA correction and reason |
| --- | --- | --- |
| 십이월 십팔일에 만나요 | 12월 18일에 만나요. | Pass. The displayed date matches the source. |
| 오후 세 시 삼십 분에 갑니다 | 오후 3시에 갑니다. | 오후 3시 30분에 갑니다. Restore the missing 30 minutes; punctuation alone would not fix the change in meaning. |
| 이건 만오천 원입니다 | 이건 15,000원입니다 | 이건 15,000원입니다. Add sentence punctuation without changing the amount. |
| 다음 주 수요일쯤 갈게요 | 다음 주 수요일에 갈게요. | 다음 주 수요일쯤 갈게요. Restore the approximation; an experienced human reviewer should catch this wording issue. |

Review order: compare meaning first; then verify dates, times and amounts against the source; finish with punctuation. If the source itself is ambiguous, listen to the reference audio when available or flag it rather than guessing.

The runnable [sample checker](korean_transcript_qc.py) flags a small set of known Korean number phrases and missing final punctuation. It does not check general semantic fidelity, certify accuracy, or replace human review.

    python korean_transcript_qc.py
    python -m unittest -v korean_transcript_qc
