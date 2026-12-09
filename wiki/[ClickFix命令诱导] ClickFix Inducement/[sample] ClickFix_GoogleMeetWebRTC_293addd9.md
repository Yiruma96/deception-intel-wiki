# [sample] ClickFix_GoogleMeetWebRTC_293addd9（仿 Google Meet 会议室全真 WebRTC 交互与音视频驱动故障 Win+R 命令诱导实样）

* **攻击类型**：ClickFix 命令诱导（高仿视频会议界面与剪贴板指令注入）
* **活跃时间与地区**：2026-07-08 首次捕获（MalwareBazaar） · 面向全球在线会议用户 · 单包体积 `111,556` 字节（`2,561` 行 HTML/CSS/JS）；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装平台与交付文件**：`Google Meet` 网页会议室（原始交付名 `call.html`，页面标题 `Google Meet`）
  * **恶意家族**：`ClickFix-GoogleMeetWebRTC`（关联母事件：`[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密.md`）
  * **外联与引流地址（已去活）**：二阶段主机 `hxxps://driver-issues[.]com`；配套排障诱饵页 `hxxps://sites[.]google[.]com/view/audio-driver-fix/audio-issue-troubleshooting`；内置信令路径 `/signal`（WebSocket）与 STUN 服务 `stun:stun.l.google.com:19302`
  * **SHA-256**：`293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-GoogleMeetWebRTC_293addd95ca1_293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-GoogleMeetWebRTC_293addd95ca1a334.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 Google Meet 会前准备与媒体权限请求

* **行为序列与强迫交互**：
  1. 受害者通过 `?code=<ROOM>` 链接访问 `call.html`（无参或 `left=1` 时分别显示无效会议码与已离会页面）。
  2. 页面加载官方 `Google Sans` 字体与 Google Meet 徽标，请求麦克风、摄像头与桌面通知权限，并展示姓名输入框与入会按钮。
* **真实诱骗原话 / 界面文案**：

> **【会前准备与权限请求界面文案】**
> * `"Allow microphone and camera"`（英语：“允许使用麦克风和摄像头”）
> * `"Receive desktop notifications from Meet"` / `"Allowing notifications lets Meet alert you about incoming calls and updates that occur while you're in another tab"`（英语：“接收 Meet 桌面通知” / “允许通知可让 Meet 在您切换至其他标签页时提醒来电与更新”）
> * `"What's your name?"` / `"Ask to join"`（英语：“您叫什么名字？” / “请求加入”）

#### 阶段 2：等候室过渡与刻意中断音视频流

* **行为序列与强迫交互**：
  1. 点击「Ask to join」后，脚本主动停止全部本地音视频轨道，强制制造设备无信号状态。
  2. 页面依次展示准备页（2 秒）与等候室（4 秒）后进入主会议界面，建立 WebSocket `/signal` 与 `RTCPeerConnection` 会话，并在麦克风、摄像头按钮叠加 `!` 异常角标诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【入会加载与等候室提示文案】**
> * `"Getting ready..."` / `"You'll be able to join in just a moment"`（英语：“正在准备……” / “您很快即可加入”）
> * `"Please wait until a meeting host brings you into the call."`（英语：“请等待会议主持人将您拉入通话。”）

#### 阶段 3：故障弹窗触发剪贴板劫持与 Win+R 指引

* **行为序列与强迫交互**：
  1. 受害者点击带 `!` 提示的麦克风、摄像头或屏幕共享控件时触发 `showDecoy()`。
  2. 页面静默向系统剪贴板写入指向 `hxxps://driver-issues[.]com` 的 `mshta` 拉取指令，同时弹出驱动故障模态框 `#decoyModal`，引导用户执行 `Windows + R`、`Ctrl + V` 与 `Enter`，并附带托管于 Google Sites 的排障链接以增强可信度。
* **真实诱骗原话 / 界面文案**：

> **【音视频驱动故障弹窗（#decoyModal）文案】**
> * `"Meet is unable to access your camera or your microphone"`（英语：“Meet 无法访问您的摄像头或麦克风”）
> * `"Follow the guide below to update your audio & video drivers"`（英语：“请按照下方指南更新您的音频和视频驱动程序”）
> * `"1. Press Windows + R to open the Run dialog"`（英语：“1. 按 Windows + R 打开“运行”对话框”）
> * `"2. Press Ctrl + V to paste the fix command"`（英语：“2. 按 Ctrl + V 粘贴修复命令”）
> * `"3. Press Enter and allow any prompts"`（英语：“3. 按 Enter 并允许所有提示框”）
> * `"4. Restart your browser and rejoin the meeting"`（英语：“4. 重启浏览器并重新加入会议”）
> * `"Detailed Guide on how to fix known issues"` / `"Got it"`（英语：“关于如何修复已知问题的详细指南” / “知道了”）

#### 阶段 4：外部主机载荷拉取与静态实测边界

* **行为序列与强迫交互**：
  1. 受害者在运行对话框粘贴回车后，触发系统调用 `mshta` 向 `hxxps://driver-issues[.]com` 请求二阶段载荷。
  2. 静态边界：本地 `111,556` 字节实样仅为前端页面，外部主机返回的后续载荷及窃密组件未包含在单包文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高拟真 SPA 外壳与人为断流架构**：内置 WebSocket 信令、STUN 配置及完整参会人/聊天 UI，并在入会回调中显式终止本地媒体流以合理化故障弹窗；另将反引号键绑定至隐藏头像设置窗（`#pfpModal`）。
* **双回退剪贴板写入与合法域背书**：`showDecoy()` 组合 `navigator.clipboard.writeText` 与离屏 `<textarea>` 剪贴板回退机制注入远端脚本拉取指令，并外链 `sites[.]google[.]com` 排障页降低用户戒备。
* **防御缓解要点**：在浏览器端拦截非官方域名渲染会议界面却静默写入解释器命令的异常行为，并在终端侧阻断运行框派生 `mshta` 外连执行链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地 HTML 实样的静态逆向档案；关联母事件见同目录 `[事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4`）：[bazaar.abuse.ch/sample/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4/](https://bazaar.abuse.ch/sample/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-GoogleMeetWebRTC_293addd95ca1_293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-GoogleMeetWebRTC_293addd95ca1a334.html`
