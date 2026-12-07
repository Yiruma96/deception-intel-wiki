# Trellix综述企业级macOS恶意软件激增态势（2024-10）：RustBucket多阶段AppleScript与Lazarus假更新诱导链

- **追踪批次**：`Hop-195B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（企业Mac终端）
- **披露/更新时间**：2024-10-30
- **§0 准入自检**：具备完整App/界面诱骗环节（系统复盘伴随企业Mac普及激增的macOS社工与供应链诱骗，重点拆解RustBucket借AppleScript多阶段加载与LaunchAgent持久化、以及Lazarus通过开发者仓库与木马化软件更新诱导企业用户执行恶意App的交互链），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Trellix研究团队于2024年10月发布企业级macOS威胁趋势分析报告，指出随着macOS在企业研发与办公终端中的占比持续攀升，国家级APT与商业黑产正将攻击重心大规模转向Mac生态。报告重点剖析了两类高频端侧诱导范式：其一是以`RustBucket`为代表的Rust多阶段macOS后门，利用伪装文档/阅读器诱饵触发AppleScript拉取二阶段载荷并通过`LaunchAgents`建立开机持久化；其二是Lazarus等组织通过投毒开发者代码仓库与精心伪造的木马化软件更新（trojanized software updates）渗透企业Mac环境，绕过传统对Windows倾斜的企业安全防御体系。

## 2. 端侧四阶段交互链

1. **伪装文档、开发仓库与假软件更新引流**：攻击者面向企业Mac员工投递仿冒商业PDF阅读器、木马化软件更新包或含恶意代码的开发者仓库。
2. **交互触发AppleScript与多阶段下载**：受害者双击运行伪装应用或更新程序后，首阶段通过AppleScript/Shell脚本从远端拉取Rust核心载荷。
3. **写入`LaunchAgents`建立持久化驻留**：二阶段Rust后门（如`RustBucket`）在用户目录写入`LaunchAgents` plist配置，确保重启后持续自启。
4. **企业凭证采集与内网横向渗透**：窃取企业开发者的云凭证、SSH密钥与浏览器会话，作为侵入下游企业核心系统的跳板。

## 3. 核心要点提炼

- 打破“企业Mac天然免疫高级威胁”的过时认知，明确AppleScript多阶段加载与假软件更新已成为企业Mac最高频初始接入点。
- Rust跨平台编写与`LaunchAgents`持久化结合显著增加了传统macOS特征查杀的难度。
- 企业需为Mac车队配置与Windows同等强度的MDM基线、Endpoint Security行为监控与LaunchAgent变更审计。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：通过企业MDM强制启用Gatekeeper公证校验，禁止企业Mac从非内部软件中心下载运行未知软件更新包。
- **HSDR（端侧行为检测）**：建立“新运行第三方应用/脚本派生`osascript`外联下载Mach-O -> 在`~/Library/LaunchAgents`新建非常规plist持久化项”的企业Mac高危告警链。
- **page-tagger（界面语义识别）**：识别网页与邮件中仿冒软件更新提示框（如假PDF查看器/浏览器更新）与可疑第三方开发仓库下载页。
- **3B Agent（端侧智能决策）**：发现未公证应用尝试写入`LaunchAgents`自启动项或执行外部AppleScript下载链时实时弹窗阻断并上报企业SOC。

## 5. 一手验证来源

- [MacOS Malware Surges as Corporate Usage Grows - Trellix](https://www.trellix.com/blogs/research/macos-malware-surges-as-corporate-usage-grows/)
