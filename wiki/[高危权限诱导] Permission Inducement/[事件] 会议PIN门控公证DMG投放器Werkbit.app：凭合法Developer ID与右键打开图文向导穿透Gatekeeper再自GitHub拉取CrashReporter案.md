---
title: "[事件] 会议PIN门控公证DMG投放器Werkbit.app：凭合法Developer ID与右键打开图文向导穿透Gatekeeper再自GitHub拉取CrashReporter案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-110B"
ui_self_check: "受害者访问werkbit[.]io需先输入攻击者提供的专属“会议PIN码”才解锁下载带苹果官方公证的Werkbit.app磁盘映像，挂载后窗口图文指导右键打开，随后静默从GitHub拉取二阶段CrashReporter.dmg。"
---

# [事件] 会议PIN门控公证DMG投放器Werkbit.app：凭合法Developer ID与右键打开图文向导穿透Gatekeeper再自GitHub拉取CrashReporter案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问werkbit[.]io需先输入攻击者提供的专属“会议PIN码”才解锁下载带苹果官方公证的Werkbit.app磁盘映像，挂载后窗口图文指导右键打开，随后静默从GitHub拉取二阶段CrashReporter.dmg。

## 1. 事件摘要与核心载体
The Hacker News 结合 Jamf 研究员披露的一手取证细节，还原了 `CrashStealer` 背后极其精密的**“会议 PIN 门控 + 合法 Developer ID 公证（Notarized）投放器 + GitHub 死信拉取”**端侧投递链。攻击者注册 `werkbit[.]io` 并在下载入口设置会议 PIN 码门禁（Meeting PIN Gate），只向收到定向社工邀约并输入正确 PIN 的目标放行名为 `Werkbit.app` 的 `.dmg` 磁盘映像，彻底挡住自动化爬虫与沙箱抓取；该 DMG 及其内部二进制均使用真实注册开发者 ID（`Emil Grigorov (WWB7JA7AQV)`）签名并通过 Apple 官方公证，使其顺利越过 Gatekeeper 校验。挂载后窗口内仍展示“右键点击应用选择打开（Right-click -> Open）”的经典安装向导引导运行，主程序 `veltod` 随即访问 GitHub 仓库提取 `sys.cache` 中的 `curl` 下载指令，将二阶段载荷 `CrashReporter.dmg` 拉入 `/tmp` 执行密码劫持与 AES-GCM 加密外传。

## 2. 端侧交互行为链（4 阶段）
1. **L0 社工会议邀约与PIN门控防沙箱下载**：通过定向商务或会议邀请向目标发送专属会议 PIN，在 `werkbit[.]io` 输入正确 PIN 后才下发 `Werkbit.app` 磁盘映像。
2. **L1 合法Developer ID公证签名越过Gatekeeper**：磁盘映像与内部应用均携有效 Apple 开发者证书（`WWB7JA7AQV`）与公证票据，避开未识别开发者拦截。
3. **L2 挂载向导引导右键打开触发GitHub中转**：窗口图文提示右键打开 `Werkbit.app`，内部 `veltod` 可执行文件从 GitHub 仓库拉取 `sys.cache` 解析出 `curl` 命令。
4. **L4 落地/tmp/CrashReporter.dmg循环索密外泄**：下载执行二阶段 `CrashReporter.dmg` 本地验密、拷贝重签驻留，以 AES-GCM 加密全部浏览器、钥匙串与钱包资产经 `libcurl` 外传。

## 3. 权威披露原话与界面诱骗信号
> 取证表明，攻击者将会议 PIN 码访问门控与苹果官方公证的 Werkbit.app DMG 相结合，不仅将安全分析爬虫拒之门外，还借合法公证票据与右键打开向导平滑穿透 Gatekeeper 完成二阶段载荷落地。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：追踪并吊销涉案开发者 Team ID（`WWB7JA7AQV`）签名资产，对新注册会议域名启用 PIN 码门控下发 `.dmg` 实施高危启发式标定。
- **page-tagger（页面打标）**：拦截陌生在线会议网站要求输入 PIN 码后不直接在浏览器入会、反而强制下载安装独立 `.dmg` 客户端的典型钓鱼流。
- **HSDR + 3B Agent**：监控刚通过公证放行的第三方会议类 `.app` 立即访问 `github.com` 原始文本文件并调用 `curl` 向 `/tmp` 下载第二个 `.dmg` 的多阶段接力行为。

## 5. 权威一手信源
- [CrashStealer macOS Malware Uses Meeting-PIN Gated Notarized Dropper Werkbit.app to Pass Gatekeeper Checks - The Hacker News](https://thehackernews.com/2026/07/crashstealer-macos-malware-uses.html)
