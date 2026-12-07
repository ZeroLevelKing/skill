<!-- BEGIN personal-skill-git-sync -->
## 个人技能同步

- 用户授权个人技能仓库 `git@github.com:ZeroLevelKing/skill.git` 的拉取、技能提交和推送。仓库位于 `$CODEX_HOME/skills`（默认 `~/.codex/skills`）。
- 在一个连续任务首次使用个人技能前，执行该目录下 `skill-git-sync/scripts/sync.ps1 -Mode Pull`，随后读取目标技能的最新说明。系统技能和插件技能不触发本仓库同步；同步技能自身的引导读取不递归检查。
- 每次新增或修改个人技能并验证后，执行 `sync.ps1 -Mode Push -Skill <本次修改的技能目录名>`，尝试提交和推送；多个目录传数组，只提交本次授权的改动。
- 同步前读取 `skill-git-sync/SKILL.md`。网络或认证失败只尝试一次，报告原因后继续可完成的工作。保留未提交改动和本地提交；不自动 stash、rebase、覆盖冲突或 force push。准确区分本地保存、提交成功和远程推送成功。
<!-- END personal-skill-git-sync -->
