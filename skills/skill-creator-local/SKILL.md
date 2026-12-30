---
name: skill-creator-local
description: 给本地 skills 目录做脚手架与校验：新建技能、沉淀重复流程成技能、检查现有技能的 frontmatter/触发描述/脚本风险时使用。借 OpenAI skill-creator 的方法（脚手架+校验），不装其原脚本（仓库已废弃、路径按 Codex）。
---

# Skill Creator（本地适配版）

来源与边界：方法借自 OpenAI skill-creator（脚手架+校验）。脚本为从零自写，只读校验、不联网、不填 key。

## 新建技能

```bash
SKILLS_DIR=./skills python3 scripts/init_skill.py <kebab-name> "<做什么+什么时候触发，≥20字>"
```

然后填 SKILL.md：什么时候用/不用 → 流程 → 质量门 → 红线。描述必须写清触发条件，否则技能等于不存在。

## 校验（改完/装前必跑）

```bash
SKILLS_DIR=./skills python3 scripts/validate_skills.py            # 全部
python3 scripts/validate_skills.py <目录...>  # 指定
```

- ERROR 必须修：缺 SKILL.md、frontmatter name 与目录名不一致、description 太短、skill.yaml name 不一致、占位文字没清。
- WARN 要逐条看：无 frontmatter（旧格式）、无 skill.yaml、带脚本（跑之前必须逐行审）、脚本里有危险模式（curl|sh、删文件、凭证赋值、网络上传、eval、自动装包）。

## 装外部技能的规矩

1. 先核查再报方案：真不真、纯提示词还是带脚本、要不要 key、安不安全、与现有能力重不重复；用户点头才装。
2. 带脚本的逐行审完才跑；隔离安装，不填 key、不登录用户账号。
3. 能借方法就不整包装；仓库已废弃的不作长期上游依赖。
4. 装完跑校验器，ERROR 清零再报完成；没拿到校验结果不许说装好了。
