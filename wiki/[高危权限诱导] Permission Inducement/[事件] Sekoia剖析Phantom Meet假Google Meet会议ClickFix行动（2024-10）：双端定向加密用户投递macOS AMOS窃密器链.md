# Sekoia剖析Phantom Meet假Google Meet会议ClickFix行动（2024-10）：双端定向加密用户投递macOS AMOS窃密器链

- **追踪批次**：`Hop-193B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（加密货币与Web3用户）
- **披露/更新时间**：2024-10-17
- **§0 准入自检**：具备完整App/界面诱骗环节（Phantom Meet行动搭建高仿Google Meet视频会议界面并制造假麦克风/摄像头错误弹窗，诱导Web3用户在无需浏览器下载文件的情况下复制并执行恶意命令，在macOS端定向投递AMOS Stealer），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Sekoia TDR于2024年10月披露名为“Phantom Meet”的跨平台ClickFix窃密行动（归因于关联Marko Polo与CryptoLove旗下的Slavic Nation Empire与Scamquerteo两大流量黑产团伙）。两大团伙共享同一套高仿Google Meet视频会议模板与基础设施，专门瞄准加密货币与Web3从业者。受害者点击会议邀请进入假Google Meet房间后，页面弹出逼真的音视频/浏览器故障错误窗口，诱导用户在无文件下载的情况下直接复制“修复命令”并在终端执行，根据系统类型向Windows用户投递Stealc/Rhadamanthys，向macOS用户定向投递Atomic macOS Stealer（AMOS）。

## 2. 端侧四阶段交互链

1. **Web3社交邀约引流至假Google Meet页面**：黑产流量团伙以项目合作或投资会议名义向加密行业目标发送高仿Google Meet链接。
2. **假会议错误弹窗诱导ClickFix命令修复**：进入假会议页面后弹出逼真的“无法访问麦克风/浏览器配置错误”弹窗，提供一键复制的“快速修复指令”。
3. **macOS终端自执行绕过下载与Gatekeeper拦截**：受害者将命令粘贴入macOS Terminal执行，全程不触发常规浏览器文件下载告警与Gatekeeper公证阻断。
4. **植入AMOS Stealer收割钱包与凭据**：脚本直接拉取并运行AMOS窃密载荷，诱导输入系统密码并批量窃取钥匙串、浏览器扩展与加密货币钱包资产。

## 3. 核心要点提炼

- 奠定了“假在线会议故障弹窗 -> ClickFix跨端投递macOS AMOS Stealer”的经典Web3社工范式，为后续UNC1069假Zoom深度伪造攻击所继承演化。
- 实现零浏览器文件下载触发感染，精准绕过依赖下载扫描与文件隔离属性的传统端侧防线。
- 核验真实官方会议域名（`meet.google.com`）与严禁执行网页弹窗提供的任何终端修复命令是核心防御基线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：拦截仿冒Google Meet的相似域名，并在macOS端开启Terminal剪贴板粘贴高危下载命令拦截与AMOS载荷特征阻断。
- **HSDR（端侧行为检测）**：捕获浏览器访问仿冒会议域后短时间内Terminal执行远程脚本拉取并紧接着弹出`osascript`假系统密码框或读取钱包目录的完整链路。
- **page-tagger（界面语义识别）**：识别非`meet.google.com`域名渲染的高仿Google Meet界面及包含“复制修复代码到终端”的假音视频故障弹窗。
- **3B Agent（端侧智能决策）**：在用户于非官方会议域名页面触发剪贴板命令复制并切换至Terminal粘贴时，主动阻断并提示“Phantom Meet”类假会议盗币木马风险。

## 5. 一手验证来源

- [ClickFix tactic: The Phantom Meet Infostealer Campaign - Sekoia](https://blog.sekoia.io/clickfix-tactic-the-phantom-meet/)
