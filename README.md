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

## 中文说明

我们在真实生产里用的 Agent 技能，脱敏后公开。每个技能一份
`SKILL.md`，Claude Code / 各类 Agent 都能加载。

- **douyin-account-distill**：整账号蒸馏——采集、对照组选样
  （爆款/平均/扑街）、抽帧、转写、BPM、公式库、原创选题池
- **ai-music-songwriting**：中文 AI 音乐写词 + 编曲提示词
  （ACE-Step / Flow Music），钩子优先、押韵与用词检查、发布前清单
- **monetization-first-project-selection**：从收款倒推选项目——
  客户、获客、内容、销售，发布前质量闸（英文）
- **skill-creator-local**：本地技能脚手架与校验，运行前先标出
  脚本里的风险模式

## 使用

```bash
git clone https://github.com/TCMrFu/eleven-skills.git
# 把需要的 skills/<name>/ 目录拷进你的技能目录即可
```

配套采集工具在
[eleven-tools](https://github.com/TCMrFu/eleven-tools)。
采集规则：只用公开数据、不用账号 cookie、不做互动自动化、
限速、遇风控即停。

MIT License.
