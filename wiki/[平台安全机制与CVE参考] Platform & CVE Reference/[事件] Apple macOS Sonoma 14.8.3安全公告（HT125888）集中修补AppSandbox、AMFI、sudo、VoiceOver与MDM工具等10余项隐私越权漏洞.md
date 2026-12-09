# [事件] Apple macOS Sonoma 14.8.3安全公告（HT125888）集中修补AppSandbox、AMFI、sudo、VoiceOver与MDM工具等10余项隐私越权漏洞

* **攻击类型**：高危权限诱导 · 系统机制与漏洞公告背景（AppSandbox 越界、AMFI 权限限制绕过、Foundation 拼写检查 API 越权读文件、VoiceOver/Voice Control 辅助功能隐私窃取、MDM 工具位置泄露与 FaceTime 主叫伪装）
* **活跃时间与地区**：2025 年 12 月 12 日发布 macOS Sonoma 14.8.3（2025 年 12 月 18 日公布安全公告页） · 全球 macOS Sonoma 终端 · 原文为 Apple 官方安全公告，未披露具体在野感染量、发案数或涉案金额
* **涉事软件与样本**：受影响系统为 macOS Sonoma（14.8.3 修复前版本）；涉及系统组件与漏洞包括 AppSandbox（文件处理逻辑缺陷读取受保护用户数据 `CVE-2025-46289`，匿名研究者）、AppleMobileFileIntegrity（AMFI）与 SoftwareUpdate（访问限制缺陷读取敏感用户数据 `CVE-2025-43519`，匿名研究者）、`sudo`（逻辑漏洞读取受保护用户数据 `CVE-2025-43416`，Gergely Kalman `@gergely_kalman`）、VoiceOver（校验缺陷读取敏感用户数据 `CVE-2025-43530`，Mickey Jin `@patch1t`）、Voice Control（会话管理缺陷致已启用语音控制的用户转写其他用户活动 `CVE-2025-43516`，Kay Belardinelli）、MDM Configuration Tools（访问权限问题读取敏感位置信息 `CVE-2025-43513`，Nosebeard Labs Andreas Jaegersberger 与 Ro Achterberg）、Foundation（拼写检查 API 逻辑漏洞访问无权限文件 `CVE-2025-43518`，Noah Gregory；数组越界 `CVE-2025-43532`）、Call History（FaceTime 主叫号码界面伪装 `CVE-2025-46287`，匿名研究者与 Riley Walz；日志隐私脱敏不足 `CVE-2025-43517`，Wojciech Regula）、StorageKit（目录路径解析缺陷暴露敏感数据 `CVE-2025-43463`，Mickey Jin 与 Amy）、Screen Time（日志脱敏不足 `CVE-2025-43538`，Iván Savransky）、Messages（隐私管理信息泄露 `CVE-2025-46276`，Rosyna Keller）、Networking（数据保护不足 `CVE-2025-43509`）、Kernel（权限提升 `CVE-2025-43512` 与 64 位时间戳整数溢出致 Root 提权 `CVE-2025-46285`），以及媒体与开源组件漏洞（AppleJPEG `CVE-2025-43539`、Audio `CVE-2025-43482`、`curl` `CVE-2024-7264`/`2025-9086`、`libarchive` `CVE-2025-5918`）；官方公告未披露在野恶意样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低权限应用落地与规避 TCC 交互提示

* **行为序列与强迫交互**：
  1. 攻击者将看似常规或无害的普通软件投递至未升级到 macOS Sonoma 14.8.3 的终端，由于初始阶段不直接向系统申请需要用户点击同意的敏感隐私权限，避免触发 TCC 授权弹窗。
  2. 若配合社会工程学交互，攻击者还可利用 Call History 组件状态管理与界面不一致缺陷（`CVE-2025-46287`），在呼叫场景中伪装 FaceTime 主叫号码以提升欺骗可信度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借辅助功能、拼写 API 与沙箱缺陷跨边界窃密

* **行为序列与强迫交互**：
  1. 在免弹窗条件下，恶意进程可滥用多个底层隐私边界缺陷：通过 AppSandbox 文件处理逻辑缺陷（`CVE-2025-46289`）突破容器保护，或调用 Foundation 框架的拼写检查（Spell-checking）API 绕过权限检查（`CVE-2025-43518`）读取原本无权访问的本地文件。
  2. 攻击者还可借助 AMFI 与 SoftwareUpdate 的访问限制漏洞（`CVE-2025-43519`）、`sudo` 逻辑缺陷（`CVE-2025-43416`）、StorageKit 目录路径解析缺陷（`CVE-2025-43463`）以及 VoiceOver 校验漏洞（`CVE-2025-43530`）越权读取受保护的用户隐私数据；在多用户场景下，Voice Control 会话管理缺陷（`CVE-2025-43516`）甚至允许已开启语音控制的用户转录其他用户的活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：MDM 工具位置泄露与系统日志侧信道采集

* **行为序列与强迫交互**：
  1. 针对位置与通信元数据，低权限应用可通过 MDM Configuration Tools 的脆弱代码路径（`CVE-2025-43513`）直接读取敏感地理位置信息。
  2. 同时读取脱敏不完全的 Call History 日志（`CVE-2025-43517`）、Screen Time 日志（`CVE-2025-43538`）及 Messages/Networking 隐私接口（`CVE-2025-46276`、`CVE-2025-43509`），完成个人通信、使用习惯与位置轨迹的静默拼图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内核提权持久化与外传收割

* **行为序列与强迫交互**：
  1. 当需要进一步扩大控制面时，本地进程可触发 Kernel 逻辑检查漏洞（`CVE-2025-43512`）或整数溢出漏洞（`CVE-2025-46285`）实现权限提升乃至获取 Root 权限。
  2. 最终实现无感知下的跨用户隐私采集、本地受保护文件窃取与长期驻留，直到系统修补至 macOS Sonoma 14.8.3 及以上版本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [About the security content of macOS Sonoma 14.8.3 (HT125888) - Apple Support](https://support.apple.com/ja-jp/125888)
