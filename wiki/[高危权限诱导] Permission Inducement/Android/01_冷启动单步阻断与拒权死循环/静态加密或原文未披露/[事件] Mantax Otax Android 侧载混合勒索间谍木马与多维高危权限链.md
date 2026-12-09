# [事件] Mantax Otax Android 侧载混合勒索间谍木马与多维高危权限链

* **攻击类型**：Android 混合型勒索软件与间谍远控木马（第三方文件共享平台侧载投递 + 设备管理器/短信/通讯录/存储/相机/无障碍服务六维权限接管 + `MediaProjection` 录屏与假系统锁屏覆盖层窃密 + 低版本系统 AES 文件加密与 Firebase 勒索对话 + 二代 WebSocket C2 触控阻断锁屏）
* **活跃时间与地区**：`2026 年 10 月 6 日`由尼日利亚国家计算机应急响应小组（ngCERT）发布正式安全通告（通告编号 `ngCERT-2026-090008`，风险等级与破坏等级均评为 `high`） · 面向尼日利亚及全球 Android 侧载风险暴露用户（通告未披露具体发案数、感染量与赎金涉案金额）
* **涉事软件与样本**：
  * **恶意家族与版本演进**：`Mantax Otax`（包含支持文件加密与 Firebase 聊天的初代版本，以及新增锁屏、应用屏蔽、触控拦截覆盖层与骚扰功能的第二代版本；Zimperium 公开 IOC 仓库索引：`https://github.com/Zimperium/IOC/tree/master/2026-09-MantaxOtax/`）
  * **分发平台与途径**：仅通过托管于第三方文件分享平台（third-party file-sharing platforms）的侧载 APK 分发（避开 Google Play 官方商店）
  * **C2 与勒索基础设施**：通过 GitHub 仓库动态解析活跃 C2 域名 `apimantax.otax.fun`；第二代版本启用 WebSocket C2；内建 Firebase 托管聊天界面（Firebase-hosted chat interface）用于受害者与攻击者直接勒索谈判
  * **高危权限与系统接口**：设备管理器权限（Device Administrator）、短信（SMS/OTP）、通讯录（contacts）、存储（storage）、前后置摄像头（camera）、无障碍服务（Accessibility Service）及屏幕录制接口 `MediaProjection` API
  * **样本哈希**：ngCERT 通告正文未直接列出 APK SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方文件平台侧载投递

* **行为序列与强迫交互**：
  1. `Mantax Otax` 完全不经由官方 Google Play 商店上架，而是专门托管于第三方文件分享平台（third-party file-sharing platforms），通过社交消息、短信、邮件或外链诱导受害者下载并手动侧载安装恶意 APK。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内六维高危权限连环索取与无障碍接管

* **行为序列与强迫交互**：
  1. 恶意 APK 在端侧安装启动后，依次请求并诱导用户授予一系列高度敏感的系统权限：设备管理器权限（Device Administrator）、短信读取权限（SMS）、通讯录访问权限（contacts）、设备存储读写权限（storage）与摄像头权限（camera）。
  2. 随后进一步诱导开启作为最终控制核心的 Android 无障碍服务（Accessibility Service）权限，借此获得对设备界面与操作的广泛控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`MediaProjection` 录屏、双摄静默拍照与假系统锁屏覆盖窃密

* **行为序列与强迫交互**：
  1. **录屏与静默偷拍**：恶意软件滥用 Android `MediaProjection` API 秘密截取屏幕画面并持续录制屏幕视频流，同时调用前置与后置摄像头静默拍摄照片。
  2. **假系统锁屏覆盖窃取 PIN**：通过渲染高仿系统锁屏界面覆盖层（fake system-lock overlay），诱骗受害者输入真实设备锁屏 PIN 码并予以窃取。
  3. **多渠道凭据与聊天收割**：同步拦截短信（含一次性验证码 OTP），并全面收割设备内的通讯录及 WhatsApp、Telegram 聊天消息内容，支撑后续金融欺诈与二次敲诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨版本差异化勒索（文件加密、触控阻断与 Firebase 谈判）

* **行为序列与强迫交互**：
  1. **Android 9 及以下文件加密**：在受系统存储限制较宽松的 Android 9 及更早版本设备上，`Mantax Otax` 递归遍历设备上的图片、视频、文档等各类用户文件，使用 AES 算法加密后删除原始文件，并为密文文件统一追加 `.enc` 扩展名（而在 Android 10 及以上版本中，分区存储 Scoped Storage 机制显著限制了该加密模块的波及面）。
  2. **强制弹出端内勒索谈判界面**：完成加密或锁控后，恶意应用直接在设备上弹出基于 Firebase 托管的实时聊天界面（Firebase-hosted chat interface），迫使受害者与攻击者就赎金展开直接谈判。
  3. **第二代版本加强端侧锁死与骚扰**：升级后的第二代样本结合 WebSocket C2 与 GitHub 动态域名解析（`apimantax.otax.fun`），进一步新增屏幕锁定（screen locking）、应用屏蔽（app blocking）、全屏触控拦截覆盖层（touch-blocking overlays）以及持续性骚扰功能（harassment features），即便在分区存储受限的新系统上仍可造成实质性的设备失控与敲诈勒索。
* **真实诱骗原话 / 界面文案**：原文未披露端内 Firebase 聊天窗口与勒索界面具体文字。

---

### 真实样本静态逆向与代码对抗特征

* **动态 C2 寻址与演进机制**：`Mantax Otax` 不再仅依赖单一静态硬编码服务器，而是从 GitHub 仓库动态解析活跃 C2 域名（`apimantax.otax.fun`）；第二代变种将交互通道升级为实时 WebSocket C2，结合设备管理器防卸载与无障碍/悬浮窗触控拦截覆盖层实现长期设备锁死与双栖控制。
* **Android 版本自适应变现策略**：在 Android 9 及以下直接执行递归 AES 加密并删除原文件（后缀 `.enc`）；面对 Android 10+ 引入的分区存储（Scoped Storage）导致文件加密受阻，则依托 `MediaProjection` 录屏、假系统锁屏 PIN 窃取、应用屏蔽与触控阻断覆盖层配合 Firebase 实时谈判界面继续完成勒索与金融窃密闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ngCERT Advisory — Mantax Otax: New Android Hybrid Ransomware and Spyware Threat](https://cert.gov.ng/advisories/mantax-otax-new-android-hybrid-ransomware-and-spyware-threat)
