---
title: "[事件] 微软安全团队剖析macOS隐匿门控（Cloaked Gates）诱骗演进与MacSync行为检测枢轴：终端链、与tmp与sync暂存与钥匙串拷贝全链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-110B"
ui_self_check: "攻击者从公开钓鱼页演进为按指纹过滤的隐匿门控（Cloaked Gates），仅向真实Mac终端展示终端复制粘贴指令，随后串联curl/base64/gunzip/osascript拷贝Keychain并在/tmp/sync*分块PUT外传。"
---

# [事件] 微软安全团队剖析macOS隐匿门控（Cloaked Gates）诱骗演进与MacSync行为检测枢轴：终端链、与tmp与sync暂存与钥匙串拷贝全链案

## 0. §四.4 界面诱骗一句话自检
> 攻击者从公开钓鱼页演进为按指纹过滤的隐匿门控（Cloaked Gates），仅向真实Mac终端展示终端复制粘贴指令，随后串联curl/base64/gunzip/osascript拷贝Keychain并在/tmp/sync*分块PUT外传。

## 1. 事件摘要与核心载体
Microsoft Security Blog 于 2026 年 8 月连续发布两篇深度威胁狩猎报告，全面还原了 macOS ClickFix 生态如何从早期“公开诱饵页”演进为具备严格指纹筛选与反分析机制的“**隐匿门控（Cloaked Gates）**”，并提炼出针对 `MacSync` 等高频 macOS 窃密器脱离域名轮换限制的行为检测枢轴（Behavioral Pivots）。报告指出，攻击者在门控后端校验访客确为真实 macOS 终端后，才放出伪造系统修复或软件安装指引诱使用户在 `Terminal`/`zsh` 中粘贴命令；执行后木马高频串联原生系统工具链（`curl`、`base64`、`gunzip`、`osascript`、`killall`），在用户交互后数秒内触发 `Behavior:MacOS/SuspOsascriptExec` 与 `SuspKeyChainCopy` 窃取钥匙串、浏览器凭据、SSH 与云密钥，将数据压缩暂存于 `/tmp/sync*` 目录，最终借助 `curl --data-binary` 以带 `API-key`、`upload_id`、`chunk_index` 头的 HTTP `PUT` 请求向 `/gate` 接口分块外传。

## 2. 端侧交互行为链（4 阶段）
1. **L0 隐匿门控（Cloaked Gates）精准放行真Mac**：钓鱼入口先过滤云沙箱与安全爬虫，仅对真实 macOS 访客渲染伪造验证或安装命令界面。
2. **L1 终端原生工具链无文件串联解码**：诱导受害者在 `Terminal`/`zsh` 粘贴运行指令，依次驱动 `curl`、`base64`、`gunzip` 与 `osascript` 拉取内存级或临时落地载荷。
3. **L2–L3 AppleScript辅助索密与/tmp/sync*打包**：调用 `osascript` 弹出系统风格密码框或辅助提取登录钥匙串、浏览器凭据、SSH 密钥与云凭证，统一归档至 `/tmp/sync*` 临时目录。
4. **L4 curl HTTP PUT分块外传与抹痕清理**：使用 `curl --data-binary` 携带 `upload_id` 与 `chunk_index` 向周期轮换域名的 `/gate` 端点分块回传并调用 `rm` 清理现场。

## 3. 权威披露原话与界面诱骗信号
> 微软威胁狩猎证实，即便攻击者采用隐匿门控隐藏钓鱼界面并高频轮换域名，端侧只要紧盯用户交互后瞬间爆发的 Terminal->curl/osascript 链、Keychain 异常拷贝、/tmp/sync* 暂存与带 chunk_index 的 HTTP PUT /gate 外传，即可跨变种稳定截获。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：将 `/tmp/sync*` 临时打包路径规范、`/gate` 分块上传 URI 与 `upload_id`/`chunk_index`/`total_chunks` 头部组合纳入跨家族规则库。
- **HSDR（高敏行为识别）**：对用户刚与浏览器或终端交互后短时间内连续触发 `Terminal -> curl -> base64/gunzip -> osascript -> Keychain copy` 的时序链执行强制阻断。
- **3B Agent**：在终端会话检测到 `curl` 管道喂入 `osascript` 或随后尝试打包读取 `~/.ssh`、`login.keychain-db` 时，立即弹窗挂起进程并提示疑似门控型窃密命令。

## 5. 权威一手信源
- [Hunting MacSync Stealer Infrastructure Through Behavioral Pivots (osascript, Keychain Copy & /tmp/sync* PUT /gate) - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/18/hunting-macsync-stealer-infrastructure-through-behavioral-pivots/)
- [From Open Lures to Cloaked Gates: How a macOS ClickFix Campaign Learned to Hide - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/05/macos-clickfix-campaign-learned-hide/)
