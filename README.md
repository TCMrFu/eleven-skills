# eleven-skills

Agent skills we actually use in production, cleaned up for public use.
Each skill is a `SKILL.md` (plus scripts where needed) that any
Claude Code / agent setup can load.

| Skill | What it does |
|---|---|
| [douyin-account-distill](skills/douyin-account-distill/SKILL.md) | Distill a whole Douyin account into reusable material: collect, control-group sampling (hits / average / flops), frame extraction, transcription, BPM, formula library, original topic pool |
| [ai-music-songwriting](skills/ai-music-songwriting/SKILL.md) | Chinese AI-music lyrics + arrangement prompts (ACE-Step / Flow Music), hook-first, rhyme and diction checks, pre-release checklist |
| [monetization-first-project-selection](skills/monetization-first-project-selection/SKILL.md) | Pick and run a money-making project backwards from payment: customer, acquisition, content, sales, quality gate before publishing (English) |
| [skill-creator-local](skills/skill-creator-local/SKILL.md) | Scaffold and validate local skills; flags risky script patterns before you run anything |

## Notes

- `douyin-account-distill` pairs with the collector in
  [eleven-tools](https://github.com/TCMrFu/eleven-tools).
- `skill-creator-local` borrows the scaffold+validate method from
  OpenAI's skill-creator; scripts are written from scratch.
- Collection rules baked into the skills: public data only, no account
  cookies, no engagement automation, rate-limited, stop on risk checks.

MIT License.
