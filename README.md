# Claude Shorts Skills

**Claude Code skills for making faceless, narrated YouTube Shorts, Reels, and TikToks: script, visuals, audio check, asset tracking, a pre-publish gate, platform settings, and a weekly review loop.**

These are the working rules behind the history channel *Struck Through*, which is made by one person with Claude. Every rule comes with the reason for it: a study, an official platform help page, or a mistake we made and don't want to repeat.

[한국어 안내는 아래에 있어요](#한국어)

## What's inside

| Skill | What it does | Code |
|---|---|---|
| [`shorts-script`](skills/shorts-script/SKILL.md) | 30–40 s script structure, hook rules, word counts, review checklist | — |
| [`shorts-visuals`](skills/shorts-visuals/SKILL.md) | One-subject-per-screen rules based on Mayer's multimedia principles | — |
| [`shorts-audio-check`](skills/shorts-audio-check/SKILL.md) | Mix targets (−14 LUFS, SFX limits, EQ) and a pass/fail checker | `check_audio.py` |
| [`asset-ledger`](skills/asset-ledger/SKILL.md) | Track image sources and licenses, block near-duplicate reuse with perceptual hashes | `ledger.py` |
| [`pre-publish-gate`](skills/pre-publish-gate/SKILL.md) | Fresh-eyes swipe test with separate agents, sound-off test, repetition test | — |
| [`platform-upload`](skills/platform-upload/SKILL.md) | YouTube / Shorts / Reels / TikTok settings with official source links and a last-verified date | — |
| [`weekly-review`](skills/weekly-review/SKILL.md) | Scorecard, change one thing at a time, keep the skills up to date | — |

## Install

Copy the skills you want into your Claude Code skills folder:

```bash
git clone https://github.com/skippyflex/claude-shorts-skills
cp -r claude-shorts-skills/skills/* ~/.claude/skills/      # all projects
# or: cp -r claude-shorts-skills/skills/* .claude/skills/  # this project only
```

Claude picks a skill up automatically when your request matches its description, for example "review this Shorts script" or "check the audio before I upload".

The two scripts need Python 3.9+:

```bash
pip install pyloudnorm soundfile numpy imagehash pillow
# ffmpeg is also needed to read audio from video files
```

## Quick start

```bash
# Is the mix ready for YouTube?
python skills/shorts-audio-check/check_audio.py my_short.mp4

# Did I reuse an image from a recent video?
python skills/asset-ledger/ledger.py check assets/ --cooldown 5
```

Both exit with a non-zero code on failure, so you can wire them into a pre-render or pre-upload hook.

## Example

[`examples/short-script-example.md`](examples/short-script-example.md) walks through a published Short: outline, script, fact-check fixes, self-review, and TTS pronunciation substitutions.

## Principles

- **Rules carry reasons.** A rule without a reason can't be judged when it conflicts with another rule.
- **The maker doesn't grade their own work.** Reviews run in a separate agent or a fresh session.
- **Pass/fail beats a 1–10 score.** Clear checks are easier to agree on and automate.
- **Platform facts expire.** `platform-upload` has a last-verified date. Check it before trusting it.

## Contributing

Issues and pull requests are welcome, especially:

- Updated platform settings, with the official source link and the date you checked
- Rules that worked or failed on your own channel, with numbers if you have them
- Non-English adaptations of the script rules

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).

---

## 한국어

얼굴 없이 AI 내레이션으로 쇼츠·릴스·틱톡을 만드는 사람을 위한 Claude Code 스킬 모음이에요. 1인 역사 채널 *Struck Through*를 실제로 운영하면서 정한 규칙을 정리했어요.

- **대본**(`shorts-script`): 30~40초 구조, 8단어 이하 훅, 70~90단어, 검토 체크리스트
- **화면**(`shorts-visuals`): 한 화면에 주인공 하나, 4~6초마다 변화, 내레이션과 ±0.3초 맞추기
- **소리 검사**(`shorts-audio-check`): −14 LUFS, 효과음 개수와 위치 규칙, 자동 합격/불합격 스크립트
- **자료 장부**(`asset-ledger`): 이미지 출처와 라이선스 기록, 같은 그림 재사용 자동 차단
- **공개 전 관문**(`pre-publish-gate`): 맥락 없는 에이전트 3개로 첫 10초 스와이프 시험, 소리 끄고 보기 시험
- **플랫폼 설정**(`platform-upload`): 유튜브·쇼츠·릴스·틱톡 설정과 공식 출처 링크
- **주간 점검**(`weekly-review`): 성적표 작성, 한 번에 하나만 고치기, 스킬 문서 계속 고치기

설치는 위 Install 부분과 같아요. 질문이나 개선 제안은 Issue로 남겨 주세요. 한국어로 써도 괜찮아요.
