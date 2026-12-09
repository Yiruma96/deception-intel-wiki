# [事件] 苹果针对自主AI智能体风险宣布收紧macOS完全磁盘访问Full Disk Access控制机制：防范一键跳设置诱导暴露全机邮件短信案

* **攻击类型**：高危权限诱导与粗粒度过度授权风险（macOS 完全磁盘访问 `Full Disk Access` 权限诱导及自主 AI 智能体越权读取隐患）
* **活跃时间与地区**：2026-10-02（Apple 发布《Updates to Full Disk Access in macOS》官方声明；SecurityWeek 与 TidBITS 于 2026-10 上旬报道；此前约两周披露 Meta Muse 访问私人 iMessages 争议） · 全球
* **涉事软件与样本**：macOS `Full Disk Access`（自 macOS Mojave 10.14 引入，仅存在于 macOS，iOS 等其他苹果系统无同类权限）；争议导火索涉及 Meta 个人 AI 助手 `Muse`；报道列举的合法高频使用该权限的桌面工具包括 Backblaze、Carbon Copy Cloner、SuperDuper、GrandPerspective、OmniDiskSweeper、EasyFind、Find Any File、CleanMyMac、EtreCheck 与 SetShot

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自主 AI 智能体与现代桌面应用接入

* **行为序列与强迫交互**：
  1. 随着桌面端自主 AI 智能体与跨应用效率工具普及，越来越多现代应用以检索整合本地资料为由请求 macOS 高级别文件访问能力。
  2. 2026 年 9 月中下旬（苹果发声明前约两周），科技记者 Jason Aten 公开披露 Meta 个人助手 `Muse` 在其认为已关闭完全磁盘访问的情况下仍读取了其私人 iMessages；Meta 高管随后予以否认，称必须同时显式开启 Full Disk Access 与 Messages 连接器。该事件引发业内对 AI 智能体过度索权的广泛关注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：引导跳转系统设置面板触发列表入驻

* **行为序列与强迫交互**：
  1. 在 macOS 中，只要应用尝试打开受系统保护的文件，其名称就会自动出现在 `Apple menu > System Settings > Privacy & Security > Full Disk Access` 列表中，但默认处于关闭状态。
  2. 部分开发者及潜在恶意应用并不向用户充分说明后果，而是引导用户前往系统设置手动拨开完全磁盘访问开关。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：粗粒度总开关豁免全机敏感数据隔离

* **行为序列与强迫交互**：
  1. `Full Disk Access` 原为支持全盘备份软件正常运作而设计，本质上属于“全有或全无”的高危豁免通道。
  2. 一旦用户在未充分知情的情况下开启该开关，macOS 默认的系统级数据保护即被整体绕过，应用可直接读取或修改全机私密文件，覆盖本地文件、邮件（Mail）、信息（Messages）与浏览历史等核心隐私数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：通信对手方连带泄密与平台收紧控制

* **行为序列与强迫交互**：
  1. 苹果在 2026 年 10 月 2 日声明中指出，部分应用对完全磁盘访问的使用方式不仅在用户缺乏充分认知时暴露了本机全量数据，在通信类应用中还会连带危及与用户通信的其他联系人的隐私。
  2. 鉴于自主 AI 智能体能力持续增强所放大的数据泄露风险，苹果宣布将在后续 macOS 更新中引入额外控制措施，确保仅在用户完全理解风险并执行高度明确的显式操作后方可授予该项权限（声明尚未公布具体上线时间与技术细节）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apple to Tighten Full Disk Access Controls in macOS Amid Autonomous AI Agent Privacy Risks - SecurityWeek](https://www.securityweek.com/apple-to-tighten-full-disk-access-controls-in-macos-amid-ai-risks)
  * [Apple Plans to Tighten macOS Full Disk Access Controls Following AI Agent Over-Permissioning Concerns - TidBITS](https://tidbits.com/2026/10/05/apple-plans-to-tighten-full-disk-access-controls)
