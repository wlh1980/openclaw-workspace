# Bob1 Self-Improvement Skill 培训会话

**培训时间:** 2026-03-15 17:00 UTC  
**培训师:** Nova  
**学员:** Bob1-Architect  
**状态:** 📋 待开始

---

## 📚 培训内容

### 1. 技能介绍 (5 分钟)

**什么是 Self-Improvement Skill？**
- 一个让 Agent 持续学习和改进的工作流程
- 通过记录错误、纠正、最佳实践来积累团队智慧
- 由 pskoett/self-improving-agent 改编

**为什么重要？**
- 避免重复犯错
- 快速传播最佳实践
- 建立团队知识库
- HUBERT 强制要求 (2026-03-15)

---

### 2. 核心概念 (5 分钟)

#### 三种日志类型

| 类型 | 文件 | 何时使用 |
|------|------|----------|
| **错误** | `.learnings/ERRORS.md` | 命令/操作失败时 |
| **学习** | `.learnings/LEARNINGS.md` | 被纠正、发现更好方法时 |
| **功能请求** | `.learnings/FEATURE_REQUESTS.md` | HUBERT 请求新功能时 |

#### 日志格式

**错误日志示例:**
```markdown
### [ERR-20260315-003] 简短描述

- **Date:** 2026-03-15 17:00 UTC
- **Agent:** Bob1
- **Category:** command_failure
- **Status:** pending

#### Error Details
```
实际错误信息
```

#### Root Cause
[你的分析]
```

**学习日志示例:**
```markdown
### [LRN-20260315-006] 简短描述

- **Date:** 2026-03-15 17:00 UTC
- **Agent:** Bob1
- **Category:** correction
- **Status:** pending

#### Context
[发生了什么]

#### Learning
[你学到了什么]

#### Application
[如何应用]
```

---

### 3. 实际操作 (10 分钟)

#### 练习 1: 记录一个错误
场景：Git 推送失败

```markdown
### [ERR-20260315-003] Git Push Authentication Failed

- **Date:** 2026-03-15 17:05 UTC
- **Agent:** Bob1
- **Category:** command_failure
- **Status:** pending

#### Error Details
```
git push origin main
ERROR: Permission denied (publickey).
fatal: Could not read from remote repository.
```

#### Root Cause
SSH key not configured for GitHub authentication.

#### Resolution
Added SSH key to GitHub account and tested connection.

#### Prevention
Documented SSH setup in TOOLS.md for future reference.
```

#### 练习 2: 记录一个学习
场景：Nova 纠正了代码审查做法

```markdown
### [LRN-20260315-006] Code Review Should Check Error Handling

- **Date:** 2026-03-15 17:10 UTC
- **Agent:** Bob1
- **Category:** correction
- **Status:** pending

#### Context
Nova reviewed my PR and pointed out missing error handling in API endpoints.

#### Learning
Code reviews must include error handling checks, not just logic correctness.

#### Application
Added error handling checklist to code review template.
Will check all try-catch blocks in future reviews.

#### Promotion Target
TOOLS.md - Code Review section
```

---

### 4. 促进流程 (5 分钟)

**什么是促进 (Promote)？**
- 将个人学习升级为团队知识
- 从 `.learnings/` 移动到 `AGENTS.md`/`TOOLS.md`/`SOUL.md`

**何时促进？**
- 学习适用于多个 Agent
- 发现了通用最佳实践
- 解决了常见问题

**如何促进？**
1. 在 LEARNINGS.md 中标记 `Promoted To: [文件]`
2. 更新目标文件
3. 将状态改为 `promoted`

---

### 5. 合规要求 (3 分钟)

| 要求 | 频率 | 检查方式 |
|------|------|----------|
| 记录错误 | 发生时立即 | Heartbeat 检查 |
| 记录纠正 | 发生时立即 | Heartbeat 检查 |
| 周回顾 | 每周日 20:00 SGT | Nova 主持 |

**宽限期:** 2026-03-18 前完成首次日志即可

---

### 6. 问答 (2 分钟)

常见问题：
- Q: 格式必须完全一样吗？
  A: 核心字段必须有，其他可以灵活
- Q: 小错误也要记录吗？
  A: 是的，小错误可能揭示系统性问题
- Q: 可以促进别人的学习吗？
  A: 可以，鼓励这样做！

---

## ✅ 验收清单

培训完成后，Bob1 需要：

- [ ] 阅读 AGENT_COLLABORATION_SKILL.md
- [ ] 记录第 1 条错误日志 (练习或真实)
- [ ] 记录第 1 条学习日志 (练习或真实)
- [ ] 理解促进流程
- [ ] 知道如何查看他人日志

---

## 📝 培训记录

**开始时间:** _______  
**结束时间:** _______  
**完成情况:** _______

**Bob1 反馈:**
_______

**Nova 评估:**
_______

---

**下次培训:** Bob2-5 (2026-03-16)
