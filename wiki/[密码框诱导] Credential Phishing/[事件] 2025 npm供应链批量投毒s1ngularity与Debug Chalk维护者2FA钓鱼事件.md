---
title: "[事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/JS生态"
date: "2025-09"
tactics: ["Initial Access", "Exfiltration"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] 2025 npm供应链批量投毒s1ngularity与Debug Chalk维护者2FA钓鱼事件

## 1. 事件摘要与核心载体
Wiz 与 Datadog 2025 年 8–9 月连续披露两起轰动 npm 供应链事件：`s1ngularity`（Nx 构建包）因 CI 令牌泄露致超 400 机构 5,500+ 私库被公开及 2,000+ 密钥泄露；`debug`/`chalk` 事件因知名维护者 Qix 遭仿冒 `npmjs[.]help` 2FA 钓鱼失陷导致多款顶级基础包被植入钱包地址替换载荷。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒官方 2FA 重置钓鱼邮件或 CI 工作流漏洞接管顶级 npm 维护者账号 → 2. 批量发布内嵌安装后窃密脚本或前端钱包劫持代码的恶意版本 → 3. 开发机与前端构建流水线自动拉取受污染包 → 4. 端侧外泄本地密钥至公开仓库，或在浏览器侧静默篡改加密转账收款地址。

## 3. 权威披露原话与诱骗信号
> On September 8th, 2025, at around 9AM EST, a threat actor had managed to gain control of the npm account of well-known developer Qix via social engineering. The threat actor then published several malicious releases of numerous highly popular npm packages, including debug and chalk.

## 4. 3B Agent 端侧防御与检测要点
在 CI/CD 与开发机禁用不必要的 `postinstall` 脚本自动执行，并引入最小版本冷却期（Cooldown）策略防制刚发布的投毒包秒级流入构建链。

## 5. 权威一手信源
- [Wiz Blog: Widespread npm Supply Chain Attack Across Debug & Chalk](https://www.wiz.io/blog/widespread-npm-supply-chain-attack-breaking-down-impact-scope-across-debug-chalk)
- [Wiz Blog: s1ngularity Nx Supply Chain Attack](https://www.wiz.io/blog/s1ngularity-supply-chain-attack)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755|[sample] macOS_ShaiHulud_2025NpmCredWorm_fb5c9755（2025 ShaiHulud自传播npm供应链蠕虫：定向收割Bitwarden/pass/gopass密码库与API密钥）]]（`sha256:fb5c97557230` · 本地实样已落盘）
