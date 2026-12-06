---
title: "[事件] Huntress实证AMOS寄生ChatGPT与Grok共享对话：零钓鱼邮件零安装器直用终端单行命令跨过macOS Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-111B"
ui_self_check: "受害者搜索Mac排障方案点进ChatGPT或Grok的公开共享对话页，出于对主流AI助手的天然信任直接复制对话中的“修复命令”粘贴进Terminal运行，因Gatekeeper不检查Shell单行命令而零警告感染AMOS。"
---

# [事件] Huntress实证AMOS寄生ChatGPT与Grok共享对话：零钓鱼邮件零安装器直用终端单行命令跨过macOS Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> 受害者搜索Mac排障方案点进ChatGPT或Grok的公开共享对话页，出于对主流AI助手的天然信任直接复制对话中的“修复命令”粘贴进Terminal运行，因Gatekeeper不检查Shell单行命令而零警告感染AMOS。

## 1. 事件摘要与核心载体
Huntress 于 2025 年 12 月复盘一起颠覆传统检测预期的真实 `AMOS` 应急响应事件：安全团队在溯源告警时发现，全链路中**既没有钓鱼邮件、也没有恶意 `.dmg` 安装器、更没有传统的假 CAPTCHA 弹窗**。攻击者预先向 `ChatGPT` 与 `Grok` 精心构造并生成公开可访问的共享对话链接，结合搜索引擎优化（SEO）与推广将其推至 Mac 常见问题搜索前列；受害者出于对官方 AI 域名的高度信任，直接按对话步骤复制单行 Shell 命令粘贴进 `Terminal.app` 执行。由于 **macOS Gatekeeper 本身不检验终端输入的 Shell 脚本或单行命令**，攻击者彻底省去了制作破解应用、绕过右键打开或诱骗拖入终端的全部摩擦步骤，直达 `AMOS` 窃密与持久化阶段。

## 2. 端侧交互行为链（4 阶段）
1. **L0 武器化ChatGPT与Grok共享对话占据搜索入口**：攻击者构造含恶意排障步骤的合法 AI 平台共享对话页，借高权重域名与 SEO 导流 Mac 求助用户。
2. **L1 借助AI平台公信力消除命令行警惕**：用户看到来自 `chatgpt.com` / `grok.com` 的步骤式回答，毫不怀疑地复制其中看似正常的系统清理或修复单行命令。
3. **L2 终端执行零提示穿透macOS Gatekeeper**：将命令粘贴至 `Terminal` 回车后，因 Gatekeeper 不扫描终端内联 Shell 指令，全程不弹任何未验证开发者安全警告。
4. **L4 无安装器直落AMOS窃密与持久化**：直接拉取并执行 `AMOS` 载荷窃取钥匙串、浏览器凭据与加密钱包并建立持久驻留。

## 3. 权威披露原话与界面诱骗信号
> Huntress 复盘强调，macOS Gatekeeper 对终端单行 Shell 命令天然失明，当攻击者把诱导指令寄生在 ChatGPT 与 Grok 合法共享页面上时，受害者会在零文件下载与零系统警告的状态下亲手完成 AMOS 植入。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在浏览器防护与安全网关侧对主流 AI 共享链接（`chatgpt.com/share`、`grok.com/share`）页面正文包含 `curl | bash`、`base64 -D`、`osascript` 的代码块触发静态内容审计。
- **page-tagger（页面打标）**：识别 AI 共享对话页面中指导普通 Mac 用户复制混淆单行终端命令来“清理磁盘/解决网络/安装软件”的高危社工片段。
- **HSDR + 3B Agent**：不依赖恶意文件落地签名，直接监控 `Terminal`/`zsh` 粘贴执行外部 `curl` 管道解码并紧接着访问钥匙串或浏览器的行为链。

## 5. 权威一手信源
- [AMOS Stealer Exploits AI Trust: Zero-Installer Malware Delivered Through ChatGPT & Grok Bypassing macOS Gatekeeper - Huntress](https://www.huntress.com/blog/amos-stealer-chatgpt-grok-ai-trust)
