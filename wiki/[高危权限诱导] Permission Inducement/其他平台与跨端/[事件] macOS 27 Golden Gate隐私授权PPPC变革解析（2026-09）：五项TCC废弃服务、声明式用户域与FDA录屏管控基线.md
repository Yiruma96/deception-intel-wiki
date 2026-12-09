# [事件] macOS 27 Golden Gate隐私授权PPPC变革解析（2026-09）：五项TCC废弃服务、声明式用户域与FDA录屏管控基线

* **攻击类型**：高危权限诱导 · macOS 27 隐私授权（PPPC / TCC）与声明式聚合同意弹窗机制变革
* **活跃时间与地区**：2026 年 9 月 15 日（macOS 27 Golden Gate 发布与技术解析披露）· 全球（覆盖 macOS 27 与 Jamf Pro 等企业 MDM 生态；原文为机制解析，未披露发案数或经济损失）
* **涉事软件与样本**：传统 PPPC 载荷 `com.apple.TCC.configuration-profile-policy`、声明式配置 `com.apple.configuration.app.settings` 与 `com.apple.configuration.safari.settings`、Jamf Pro Blueprints 及 `tccutil list` 命令；原文以 Zoom（`us.zoom.xos` / `*zoom.us`）和 Chrome（`com.google.Chrome`）为例演示配置，无恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统 PPPC 权限分层边界与五项 TCC 服务废弃

* **行为序列与强迫交互**：
  1. 传统 PPPC 机制按风险将服务划分为三类：仅允许拒绝（摄像头、麦克风）、仅允许拒绝或允许标准用户批准（屏幕录制、输入监控），以及允许静默预授权或拒绝（完全磁盘访问、辅助功能等）。
  2. macOS 27 Golden Gate 在 `com.apple.TCC.configuration-profile-policy` 中废弃了五项服务：`Accessibility`、`BluetoothAlways`、`Camera`、`Microphone` 与 `SpeechRecognition`；而完全磁盘访问（`SystemPolicyAllFiles`）、屏幕录制（`ScreenCapture`）、输入监控（`ListenEvent`）与照片库访问仍保留于 PPPC 核心管控体系内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Jamf Pro 隐私偏好策略控制（PPPC）服务下拉列表中标示五项 DEPRECATED 废弃项与保留的高危服务](../../assets/report_screenshots/p1_perm/note-com-dcba78cc49_bc4d5727.png)

![阶段 1 实景（报告原图）：macOS 27 废弃的五项 PPPC 键值与对应权限对照表](../../assets/report_screenshots/p1_perm/note-com-dcba78cc49_62bb10e7.png)

#### 阶段 2：用户作用域声明式配置下发与「组织说明」定制

* **行为序列与强迫交互**：
  1. 被迁移的隐私权限默认值改由声明式配置管理：应用侧使用 `com.apple.configuration.app.settings`，Safari 网站侧使用 `com.apple.configuration.safari.settings`（支持以 `*example.com` 形式匹配主域及子域）。
  2. 在 macOS 27 上，应用隐私配置仅支持用户作用域（`user` scope）下发且要求目标本地账户处于 MDM 纳管状态（设备作用域下发无效），同时强制填写会在弹窗中原样显示的 `OrganizationJustification` 说明字段。
* **真实诱骗原话 / 界面文案**：

> **【声明式配置示例中的组织说明字段（OrganizationJustification）】**
> * `"ビデオ会議に使用するアプリです。"`（用于视频会议的应用。）
> * `"社内のビデオ会議に使用するサイトです。"`（用于公司内部视频会议的网站。）

#### 阶段 3：首次启动触发聚合同意弹窗与一键批量授权风险

* **行为序列与强迫交互**：
  1. 应用首次启动或 Safari 首次访问配置站点时，系统弹出单张聚合同意对话框，统一呈现组织名称、目标应用/站点、管理者自定义理由及全部预设权限，并提供 `"Not Now"` 与 `"Allow"` 两个选项。
  2. 点击 `"Allow"` 后所有预设权限立即生效且不再逐项提示；若 MDM 通道遭劫持或恶意配置描述文件获批，攻击者可利用伪造的组织背书与合理解释文案诱导用户一次性放行多项敏感权限。
* **真实诱骗原话 / 界面文案**：

> **【macOS 27 声明式聚合隐私同意弹窗界面文案（报告原图）】**
> * `"+Demo 株式会社 Too" が "Zoom" へのアクセスを許可することを推奨しています`（“+Demo 株式会社 Too”建议允许对“Zoom”的访问）
> * `所属する組織/団体から: ビデオ会議に使用するアプリです。`（来自所属组织/团体：用于视频会议的应用。）
> * 按钮文案：`"Not Now"` / `今はしない`（暂不），`"Allow"` / `許可`（允许）

![阶段 3 实景（报告原图）：macOS 27 Golden Gate 桌面显示的组织推荐聚合隐私同意弹窗（聚合摄像头与麦克风授权）](../../assets/report_screenshots/p1_perm/note-com-dcba78cc49_3ff4bf4e.png)

#### 阶段 4：原静默权限收敛为显式同意与审计能力补齐

* **行为序列与强迫交互**：
  1. 此前可经 PPPC `Allowed: true` 静默授予的辅助功能、蓝牙与语音识别在 macOS 27 改为必须获得用户显式点击同意方可生效，收敛了静默越权通道，也使依赖此类权限的攻击或运维流程转向用户交互诱导。
  2. macOS 27 为 `tccutil` 新增 `list` 子命令以查询 TCC 记录状态（单独指定服务或应用仅列出存在记录，需同时指定两者方可判断允许或拒绝状态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **声明式权限签名校验机制**：`com.apple.configuration.app.settings` 的 `PermissionDefaults` 规范在 macOS 上支持使用复合标识（含 Bundle ID 与代码签名要求或 Team ID）绑定目标应用，仅在代码签名匹配时应用预设默认值。
* **蓝图组件职责区分**：在企业 MDM（如 Jamf Pro）的 App Settings 组件中，隐私权限默认值与基于 Endpoint Security 扩展的二进制执行控制（如 `AllowedBinaries` / `DeniedBinaries`）共存于同一入口，策略迁移与安全审计时需严格区分二者边界。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Privacy Consent Changes in macOS 27 — Some PPPC Settings Deprecated](https://note.com/too_applebiz/n/n0eb8b45225eb?hl=en)
