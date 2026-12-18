# Korean Search Answer Evaluation

Portfolio exercise, not client work. Prompts and weak answers are fictional. Official sources checked December 18, 2026 (KST).

## 1. Seoul Climate Card: direction matters

- **Query:** 인천공항 1터미널에서 기후동행카드 단기권으로 공항철도 타고 서울역 갈 수 있어?
- **Simulated weak answer:** “네. 인천공항은 기후동행카드 예외 구간이라 서울역까지 쓸 수 있어요.”
- **Finding:** Critical error. It reverses the exception. You can get off at Incheon Airport T1 or T2 when boarding in the covered area, but cannot board at the airport with the card.
- **Corrected answer:** 인천공항 1터미널에서는 기후동행카드 단기권으로 공항철도에 탈 수 없어요. 서울역 방향은 별도 승차권이나 이용 가능한 교통카드를 쓰세요. 반대로 적용 구간에서 타서 인천공항 1·2터미널에서 내리는 건 가능해요.
- **Pass rule:** Say no for the requested direction, distinguish boarding from alighting, and cite the [Seoul Metropolitan Government coverage rules](https://english.seoul.go.kr/policy/transportation/climate-card/).

## 2. National Museum of Korea: last admission is not closing time

- **Query:** 공휴일이 아닌 일반 토요일 저녁 8시 40분에 용산 국립중앙박물관 도착하면 상설전시 볼 수 있어?
- **Simulated weak answer:** “네. 토요일엔 밤 9시까지 열어서 8시 40분에도 들어갈 수 있어요.”
- **Finding:** Critical error. Saturday closing time is 9 p.m., but last admission is at 8:30 p.m. The requested arrival is after the cutoff.
- **Corrected answer:** 일반 토요일 기준으로는 어려워요. 박물관은 밤 9시까지 열지만 입장은 오후 8시 30분에 마감돼요. 상설전시를 보려면 그 전에 도착하세요.
- **Pass rule:** State both times, apply the cutoff to 8:40 p.m., and cite the museum’s [official visitor information](https://www.museum.go.kr/ENG/contents/E0101010000.do). For a dated request, check the closure calendar.

## Review rubric

- **Pass:** Answers the exact Korean query, matches the official source, and preserves exceptions that change the next step.
- **Minor issue:** Wording is awkward or context is thin, but the user can still act correctly.
- **Critical error:** A wrong date, cutoff, place, direction or eligibility rule changes what the user would do. If sources conflict, flag it and verify which applies instead of guessing.
