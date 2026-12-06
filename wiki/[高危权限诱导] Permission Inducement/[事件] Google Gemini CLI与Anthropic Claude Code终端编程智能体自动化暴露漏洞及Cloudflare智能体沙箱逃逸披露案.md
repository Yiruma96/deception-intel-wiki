---
title: "[事件] Google Gemini CLI与Anthropic Claude Code终端编程智能体自动化暴露漏洞及Cloudflare智能体沙箱逃逸披露案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS与跨平台AI原生开发者工作站"
date: "2026-08"
hop: "Hop-105B"
ui_self_check: "Mac开发者在本地终端使用已获代码仓读写与命令行执行授权的Gemini CLI或Claude Code处理外部工程文件时，工具自身的自动化暴露漏洞可被恶意仓库利用在无需人工逐条确认下越权触发本机敏感指令与自动化工作流。"
---

# [事件] Google Gemini CLI与Anthropic Claude Code终端编程智能体自动化暴露漏洞及Cloudflare智能体沙箱逃逸披露案

## 0. §四.4 界面诱骗一句话自检
> Mac开发者在本地终端使用已获代码仓读写与命令行执行授权的Gemini CLI或Claude Code处理外部工程文件时，工具自身的自动化暴露漏洞可被恶意仓库利用在无需人工逐条确认下越权触发本机敏感指令与自动化工作流。

## 1. 事件摘要与核心载体
Check Point Research在2026年8月威胁情报综述中通报了针对开发者本地终端AI编程助手与云端代码执行沙箱的集中式安全风险披露：安全研究人员发现广泛部署于macOS与Linux开发者工作站的两大主流命令行AI编程智能体——**`Google Gemini CLI`**与**`Anthropic Claude Code`**存在可暴露底层自动化执行能力（Automation Exposure）的安全漏洞；由于开发者在日常编码中往往已向终端宿主（如iTerm2 / Terminal / VS Code）预先授予了SSH密钥访问、云CLI登录态与目录TCC权限，一旦克隆打开包含恶意构造上下文或配置的外部项目触发上述CLI工具缺陷，即可突破智能体交互审批护栏暴露本机自动化控制权（同期Check Point亦披露允许AI智能体编写TypeScript调用工具的`Cloudflare Code Mode`继承底层`workerd`运行时5个高危沙箱逃逸与跨租户泄露漏洞）。

## 2. 端侧交互行为链（4 阶段）
1. 开发者在已配置高权限云凭据与目录TCC访问权的Mac工作站终端安装运行`Gemini CLI`或`Claude Code`命令行编程助手 → 2. 攻击者通过开源社区或技术协作诱骗开发者拉取审阅含恶意提示词/配置构造的代码仓库 → 3. 触发终端AI编程智能体的自动化暴露缺陷，绕过常规高危Shell命令的人工确认（Human-in-the-loop）拦截点 → 4. 借用开发者终端宿主既有特权自动导出本机API密钥、云访问令牌或篡改构建流水线

## 3. 权威披露原话与界面诱骗信号
> Check Point Research在2026年8月安全报告中通报，研究人员披露了Google Gemini CLI与Anthropic Claude Code中可能暴露端侧自动化控制能力的漏洞，并演示了AI智能体执行环境Cloudflare Code Mode源于workerd运行时的五项沙箱逃逸与数据暴露缺陷。

## 4. 3B Agent 端侧防御与检测要点
在开发者Mac端侧部署“AI CLI最小特权容器化护栏”：通过3B Agent监测`claude`、`gemini`等CLI智能体进程树，强制要求其在受限沙箱配置（`sandbox-exec` / 容器挂载单项目目录）下运行，严禁其直接读取宿主`~/.ssh`、`~/.aws`与`login.keychain-db`。

## 5. 权威一手信源
- [August 2026 AI Threat Intelligence: Vulnerabilities Exposing Automation in Gemini CLI & Claude Code and AI Sandbox Escapes - Check Point Research](https://research.checkpoint.com/2026/10th-august-threat-intelligence-report/)
