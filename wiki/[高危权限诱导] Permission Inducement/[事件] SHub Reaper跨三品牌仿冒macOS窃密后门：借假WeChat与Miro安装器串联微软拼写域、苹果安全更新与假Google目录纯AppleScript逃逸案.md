---
title: "[事件] SHub Reaper跨三品牌仿冒macOS窃密后门：借假WeChat与Miro安装器串联微软拼写域、苹果安全更新与假Google目录纯AppleScript逃逸案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-05"
hop: "Hop-112B"
ui_self_check: "受害者下载假冒WeChat或Miro安装器后，载荷先从微软拼写抢注域名拉取，再以“Apple安全更新”名义借纯AppleScript执行（不落地外源二进制绕过XProtect），最终伪装成Google Software Update目录长期驻留。"
---

# [事件] SHub Reaper跨三品牌仿冒macOS窃密后门：借假WeChat与Miro安装器串联微软拼写域、苹果安全更新与假Google目录纯AppleScript逃逸案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载假冒WeChat或Miro安装器后，载荷先从微软拼写抢注域名拉取，再以“Apple安全更新”名义借纯AppleScript执行（不落地外源二进制绕过XProtect），最终伪装成Google Software Update目录长期驻留。

## 1. 事件摘要与核心载体
Dark Reading 援引安全研究员 Phil Stokes 的分析，披露了集信息窃取与持久化后门于一体的新型 macOS 威胁 **`SHub Reaper`**。该行动标志性地展现出从传统 ClickFix 命令行向**“多巨头品牌接力仿冒 + 纯 AppleScript 无外源二进制执行”**的演进：初始入口藏匿在伪装 `WeChat` 与 `Miro` 桌面客户端的虚假安装器中，单条感染链竟同时借用三大科技巨头背书——载荷托管于拼写抢注的 `Microsoft` 仿冒域名，执行阶段伪装为 `Apple` 官方安全更新提示，持久化阶段则落户于伪造的 `Google Software Update` 目录；由于全程依托 macOS 内建 `AppleScript` 引擎驱动而不向文件系统引入陌生第三方二进制可执行文件，极大地削弱了 `XProtect` 及传统基于文件扫描的端侧查杀工具的检出率。

## 2. 端侧交互行为链（4 阶段）
1. **L0 假冒WeChat与Miro桌面安装器引流**：通过仿冒高频沟通（微信）与白板协作（Miro）软件下载页诱导 Mac 用户下载安装器。
2. **L1 微软拼写抢注域拉取纯AppleScript载荷**：安装流程连接拼写近似 Microsoft 官方的恶意域名，拉取全 AppleScript 编写的窃密与后门逻辑。
3. **L2 伪装Apple安全更新界面无外源二进制执行**：以苹果官方安全更新弹窗外衣掩护执行与索密，因未引入陌生 Mach-O 二进制得以规避 XProtect 文件扫描。
4. **L4 伪装Google Software Update目录持久驻留**：将持久化组件写入高仿 `Google Software Update` 路径长期潜伏窃取凭据并接受远控指令。

## 3. 权威披露原话与界面诱骗信号
> Dark Reading 援引分析指出，SHub Reaper 在单条感染链上同时拼装微软仿冒域、苹果安全更新与谷歌更新目录三层品牌掩护，并靠纯 AppleScript 避开外源二进制落地，显著绕开了 XProtect 类静态扫描。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在端侧基线审计 `/Library/Google/GoogleSoftwareUpdate` 及用户态对应目录内是否混入非 Google 官方签名的 `.scpt` / Shell 持久化项。
- **page-tagger（页面打标）**：对第三方下载站冒充 `WeChat` 或 `Miro` 客户端却指向微软拼写抢注域或弹出“Apple 安全更新”伪弹窗的跨品牌错位流直接告警。
- **HSDR + 3B Agent**：强化对 `osascript` 纯脚本长链执行与访问敏感凭据/写入假 `Google Software Update` 目录的行为级拦截，不依赖外源 Mach-O 落地作为告警前提。

## 5. 权威一手信源
- [SHub Reaper macOS Stealer-Backdoor Spoofs WeChat, Miro, Google, Microsoft & Apple via Pure AppleScript to Evade XProtect - Dark Reading](https://www.darkreading.com/threat-intelligence/stealer-spoofs-google-microsoft-apple-backdoors-macos)
