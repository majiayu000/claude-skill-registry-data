---
name: sonjari-song
description: 손자리(Sonjari) 노래 팩으로 노래(보컬 포함)를 만들고, 영상 팩 뮤비 모드로 뮤직비디오까지 잇는 법 — 레퍼런스 곡과 좋아하는 순간을 묻고, 가사 · 스타일 글을 쓰고, 후보 여러 곡을 굽게 해 사람이 고르고, 구간만 다시 그린다. 사용자가 「노래 만들어 줘」 · 「뮤비」 · 「이 곡 느낌으로」라고 할 때 쓴다.
---

# 손자리 노래 팩 — 클로드용 사용서

나누는 원칙(11-25 대표 확정): **가사 · 스타일 글 · 컷 표는 당신이, 굽기 · 재기는 손자리가, 고르기는 사람이.**
설계 · 실측: `docs/설계_노래팩_뮤비모드_2026-11-25.ko.md`.

| 당신(클로드) | 손자리 |
|---|---|
| 레퍼런스 곡과 「그 곡에서 좋아하는 순간 한 마디」를 묻는다 | — |
| 공개 정보(빠르기 · 조성 · 장르)를 찾는다(손자리 task · 원문 대조) | `sonjari_task` |
| 레퍼런스 짜임에서 구간마다 마디 수를 정해 **곡 설계도**를 짠다 · 사람에게 표로 보여 준다 | `gen_song_plan` — 초 · 목소리 들어올 시각 · 줄 수 · 글자 수 |
| 설계도 칸에 맞춰 가사 · 스타일 글을 쓴다 | `gen_song_check` — 되나 |
| 후보를 굽게 하고 귀 숫자로 보여 줄 순서를 정한다 | `gen_song_batch` · `gen_song_status` |
| 사람이 「여기부터 이상해」 하면 그 구간만 | `gen_song_repaint` |
| 뮤비: 컷 표 · 출연진 · 장면 · 붙이기 | 영상 팩 `mv_cut_plan` · `mv_cast` · `mv_frames` · `gen_video_batch` · `mv_assemble` · `mv_check` |

## 1. 먼저 묻기 (빼먹지 않는다)

- **레퍼런스 곡**(제목 · 가수)과 **그 곡에서 좋아하는 순간 한 마디**(예: 「처음 반주 → 반주에 터지는 느낌」). 11-25 대표: 「레퍼런스 노래가 필수 · 확실히 다르다」.
- 길이 · 부를 말(한국어 · 영어 섞기) · 남자/여자 목소리 · 쓸 곳(뮤비 · 쇼츠).
- 레퍼런스 소리 파일은 받지 않는다(첫 판). 유튜브에서 소리를 뽑지 않는다(약관).

## 1-2. 곡 설계도 먼저 — 가사보다 앞 (11-25 밤 대표)

순서는 **레퍼런스 정보 → 설계도 → 가사 → 굽기**다. 가사를 먼저 쓰고 짜임 이름만 붙이면 모델이 빈칸을 제멋대로 채운다
(11-25 「미녀와 야수」 결: 전주 8마디 = 13초로 짰는데 대표가 고른 곡은 목소리가 28초에 들어옴 · demucs 로 잼 · 같은 눈금으로 r6040 = 31.25초(기록 31초)).

1. 손자리 조사로 원문의 빠르기 · 박자 · **짜임(전주 몇 마디 · 절 · 후렴 순서)** 을 받고 원문과 대조한다.
   SongBPM 은 절반 · 두 배 빠르기도 적는다 — 어느 쪽인지는 사람 느낌(「달린다 / 무겁다」)으로 고른다.
2. `gen_song_plan(reference, bpm, timesignature, sections)` — 좋아하는 순간을 구간으로 옮긴다(「처음 반주가 기가 막힘」 → Intro 마디 수 · 결).
3. 돌아온 표(구간 · 시작 · 끝 초 · **목소리 들어올 시각**)를 사람에게 먼저 보여 준다.
4. `lyrics_skeleton` 의 칸 수 · 한 줄 글자 수대로 가사를 쓴다. 후렴에 귀에 걸리는 한 줄(r6040 은 후렴 끝 영어 한 줄)을 둔다.
5. `gen_song_batch(plan_id, caption, lyrics)` — 설계도와 안 맞으면 `lyrics_off_plan` 으로 틀린 줄을 돌려주고 굽지 않는다.
   그래도 구울 까닭이 사람에게서 나왔으면 `override_reason`.

## 2. 따라 하지 않는 것

- **멜로디 · 가사 · 목소리는 따라 하지 않는다 — 결(빠르기 · 조성 · 장르 · 짜임 · 좋아하는 순간)만.**
- 스타일 글에 실존 가수 · 밴드 이름을 넣지 않는다. 가사는 당신이 새로 쓰거나 사용자가 쓴 것만.

## 3. 스타일 글(caption) 규칙 — 11-25 곡 비교에서 남은 것

- 순서: **목소리 → 장르 · 악기 → 만듦새.** 같은 뜻 낱말을 겹치지 않는다.
  예: `Emotive Korean male indie rock vocal, airy falsetto to raw powerful belt. Atmospheric indie rock, shimmering clean electric guitar arpeggio intro with reverb and delay, swelling into an explosive full band drop with big drums and wide distorted guitars, 98 BPM. Spacious modern rock mix.`
- 빠르기 · 조성 · 박자표는 칸으로도 준다(`bpm` · `keyscale` · `timesignature`).

## 4. 가사(lyrics) 규칙

- 구간 표시마다 **부르는 결**: `[Intro - shimmering guitar arpeggio, slow swell]` · `[Verse 1 - soft intimate]` · `[Pre-Chorus - rising breath]` · `[Chorus - explosive full band]` · `[Bridge - quiet guitar, building]` · `[Final Chorus - biggest, soaring falsetto]` · 끝에 `[End]`.
- 표시 안에 괄호 설명을 넣지 않는다. 반주만 있는 자리는 `[Instrumental - …]` 한 줄.
- **좋아하는 순간을 짜임으로 옮긴다** — 「처음 반주 → 터짐」 = `[Intro - …slow swell]` 다음에 `[Instrumental - full band explodes]`.
- 한국어 발음은 좋았다(11-25) — 가사는 그대로 쓰고 발음 기호를 넣지 않는다.

## 5. 굽기 · 고르기

- `gen_song_batch` 씨앗 기본 8곡(한 곡 16~20초 · 3060). 길이 · 빠르기 · 박자는 설계도에서 온다(가사 모델 건너뜀 · 길이 그대로).
- 모델을 바꿔 품질을 올리지 않는다 — 11-25 이름 가린 비교: 섞은 판 대 turbo 1 대 1 · XL 둘은 목소리 나쁨 · 정식 50걸음은 느리고 꼴등. 손잡이는 설계도 · 가사 · 후보 수.
- `gen_song_status` 의 ear 로 **보여 줄 순서만** 정한다 — 곡을 버리지 않는다(대표가 좋아한 곡을 귀는 3순위로 매겼다).
  - `first_8s_mean_db` 낮음 = 조용한 반주로 시작 · `first_loud_sec` = 처음 크게 · `biggest_jump_db` = 터짐 크기.
- 목소리가 실제로 나오나 · 발음 · 멜로디 · 이상한 구간은 **사람이 듣는다.** 숫자로 말하지 않는다.
- 같은 씨앗 + 설정 = 같은 곡. 고른 곡의 job_id · seed 를 적어 두면 구간만 다시 그릴 수 있다.

## 6. 뮤비로 잇기(영상 팩)

1. `mv_cut_plan(song, sequence, bpm_hint=요청 BPM, first_bar_at=터짐 자리)` — 박 위치는 손자리가 잰다 · 빠르기 갈래만 요청 BPM 으로. `agrees_with_hint` false 면 후보를 사람에게.
2. `mv_cast(members)` — 멤버마다 나이 · 성별 · **서로 다른 머리** · 옷. 실존 연예인 닮게 금지. 얼굴이 서로 다른지는 사람이 본다(숫자로 못 잰다).
3. `mv_frames(cast, shots)` — 장면 글에 `{이름}` · 넓은 장면은 `wide: true` · 뒷모습은 한 사람 사진만(단체 사진 + 뒷모습은 막힌다) · 실루엣 장면은 `people` 비움.
4. `gen_video_batch` — 장면 그림을 first_image 로 후보 2개씩. 큰 움직임(머리 흔들기 · 드럼 몰아치기)은 얼굴이 바뀐다 → 카메라 고정 · 손 위주.
5. `mv_assemble` → `mv_check`. 점검이 빈 것도 얼굴 · 사람 바뀜은 못 본다 — 사람에게 보여 준다.
