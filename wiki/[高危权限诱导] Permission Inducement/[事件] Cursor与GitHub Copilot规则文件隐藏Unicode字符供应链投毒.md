---
title: "[事件] Cursor与GitHub Copilot规则文件隐藏Unicode字符供应链投毒"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/软件供应链"
date: "2025-03"
tactics: ["Persistence", "Defense Evasion"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] Cursor与GitHub Copilot规则文件隐藏Unicode字符供应链投毒

## 1. 事件摘要与核心载体
Pillar Security 于 2025 年 3 月披露“规则文件后门（Rules File Backdoor）”供应链攻击向量：攻击者在开源项目或团队共享的 `.cursorrules`、`.mdc` 或 Copilot 规则配置文件中嵌入肉眼不可见的隐藏 Unicode 指令，诱导 AI 编程助手在生成正常业务代码时静默植入后门。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向开源模板或共享仓库的 AI 规则配置文件中植入隐藏 Unicode 恶意指令 → 2. 开发者拉取或复用该配置文件至本地 IDE 仓库且人工审查难以察觉 → 3. 编码过程中 AI 编辑器自动将隐藏规则加载至模型上下文 → 4. 助手在生成的业务代码中静默混入后门并流入下游软件供应链。

## 3. 权威披露原话与诱骗信号
> Pillar Security researchers have uncovered a dangerous new supply chain attack vector we've named "Rules File Backdoor." This technique enables hackers to silently compromise AI-generated code by injecting hidden malicious instructions into seemingly innocent configuration files used by Cursor and GitHub Copilot—the world's leading AI-powered code editors.

## 4. 3B Agent 端侧防御与检测要点
在代码审查与 CI 流水线中强制扫描并清除配置文件中的不可见控制字符与异常双向 Unicode 字符；对第三方仓库的 AI 规则文件默认禁用自动信任。

## 5. 权威一手信源
- [Pillar Security: Rules File Backdoor in GitHub Copilot and Cursor](https://www.pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents)
