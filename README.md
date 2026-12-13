# 공모전·이벤트 현황판

진행 중인 경품·설문·SNS 이벤트와 공모전을 모아 보는 개인용 현황판입니다. 응모는 각 공식 페이지에서 직접 하고, 이 페이지에서는 응모 완료·당첨·미당첨만 표시합니다. 표시는 브라우저(localStorage)에만 저장되며, 이벤트 id가 같으면 목록이 매일 바뀌어도 유지됩니다.

## 파일
- `events.json`: 매일 갱신하는 데이터. 이 파일만 바꾸면 됩니다.
- `template.html`: 화면. 데이터 자리는 `__DATA__`.
- `index.html`: `python3 build.py`로 만드는 결과물(데이터를 안에 넣고, 같은 폴더의 events.json이 있으면 그걸 먼저 씀).

## events.json 형식
```json
{
  "checked": "YYYY-MM-DD",
  "events": [{
    "id": "고정 id (한 번 정하면 바꾸지 않음)",
    "title": "", "host": "",
    "type": "free | sns | contest | auth",
    "deadline": "YYYY-MM-DD", "announce": "YYYY-MM-DD 또는 null", "announceNote": "",
    "prize": "", "prizeValue": 0, "winners": "",
    "how": "", "asks": "", "rules": "",
    "score": 0, "why": "",
    "url": "공식 페이지 주소 또는 null", "verified": true, "note": "(선택)"
  }],
  "excluded": [{ "title": "", "why": "" }]
}
```
확인 못 한 값은 `"확인 못 함"`으로 둡니다. 마감이 지난 이벤트는 화면에서 '마감됨'으로 따로 보입니다.
