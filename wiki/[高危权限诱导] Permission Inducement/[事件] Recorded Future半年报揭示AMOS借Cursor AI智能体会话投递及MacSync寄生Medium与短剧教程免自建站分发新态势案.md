---
title: "[事件] Recorded Future半年报揭示AMOS借Cursor AI智能体会话投递及MacSync寄生Medium与短剧教程免自建站分发新态势案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS开发者与内容创作者终端"
date: "2026-09"
hop: "Hop-107B"
ui_self_check: "Mac开发者在Cursor AI代码编辑器中运行受污染的智能体会话或从GitHub下载伪装“泄露版Claude Code”的仓库，以及普通用户在Medium技术博客、TikTok或Instagram Reels短视频教程引导下复制执行“免费解锁高级软件”终端指令，均会直接中招AMOS或MacSync窃密器。"
---

# [事件] Recorded Future半年报揭示AMOS借Cursor AI智能体会话投递及MacSync寄生Medium与短剧教程免自建站分发新态势案

## 0. §四.4 界面诱骗一句话自检
> Mac开发者在Cursor AI代码编辑器中运行受污染的智能体会话或从GitHub下载伪装“泄露版Claude Code”的仓库，以及普通用户在Medium技术博客、TikTok或Instagram Reels短视频教程引导下复制执行“免费解锁高级软件”终端指令，均会直接中招AMOS或MacSync窃密器。

## 1. 事件摘要与核心载体
Recorded Future Insikt Group在《2026上半年恶意软件与漏洞趋势报告》中系统归纳了macOS与跨平台窃密木马（Stealware，位居全网第一大恶意软件类别）彻底摆脱自建钓鱼域名、全面寄生**合法AI编程环境与主流UGC内容平台**的新一代端侧诱导分发矩阵：（1）针对`Atomic macOS Stealer (AMOS)`，除恶意`OpenClaw`技能包外，已明确观测到直接**通过`Cursor` AI智能体交互会话（Cursor AI Agent Sessions）投递落地**的真实攻击；（2）针对`MacSync`，攻击者通过Google赞助搜索广告将受害者直接导向托管在**`Medium`知名技术写作平台与`claude.ai`官方域名**上的伪装安装教程诱导终端粘贴执行；（3）同期窃密行动还大举利用伪装“泄露版Claude Code源码”的木马化GitHub仓库，以及TikTok与Instagram Reels上承诺“一行命令免费激活付费专业软件”的短视频教程欺骗用户亲手拆穿Gatekeeper防线。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者放弃易被封禁的自建域名，全面入驻`Medium`、`claude.ai`、`GitHub`、`TikTok`与`Instagram Reels`发布高可信安装或破解教程，并污染`Cursor` AI智能体会话上下文 → 2. 搜索广告或短视频算法推荐将开发者与普通Mac用户引流至上述拥有顶级HTTPS声誉的合法平台页面 → 3. 开发者在`Cursor` AI会话中放行工具命令，或普通用户照着短视频/Medium文章在Terminal粘贴运行一行激活脚本 → 4. 零Gatekeeper拦截落地`AMOS`或`MacSync`，一次性掏空浏览器凭据、加密钱包与开发者云密钥库

## 3. 权威披露原话与界面诱骗信号
> Recorded Future《2026上半年恶意软件趋势报告》指出，AMOS已被观测到直接通过Cursor AI智能体会话与恶意OpenClaw技能投递，而MacSync则借Google赞助结果引流至托管在claude.ai与Medium等合法平台上的诱导页，配合伪装泄露版Claude Code的GitHub仓库与TikTok/Reels短视频教程实施感染。

## 4. 3B Agent 端侧防御与检测要点
彻底打破“合法顶级域名=安全内容”的传统网络层假设：端侧page-tagger必须深入审查`medium.com`、短视频外链与GitHub README中的终端单行混淆命令块，同时在`Cursor`等AI IDE智能体会话层强制隔离拦截任何拉取外部二进制或访问`Keychain`的越界Shell调用。

## 5. 权威一手信源
- [H1 2026 Malware Trends: AMOS Delivery via Cursor AI Agent Sessions & MacSync Hosted on Medium and Legitimate Platforms - Recorded Future](https://www.recordedfuture.com/research/h1-2026-malware-vulnerability-trends)
- [Malicious Infrastructure Insights: MaaS Stealer Ecosystem Dominance Across Endpoints - Recorded Future](https://www.recordedfuture.com/research/2024-malicious-infrastructure-report)
