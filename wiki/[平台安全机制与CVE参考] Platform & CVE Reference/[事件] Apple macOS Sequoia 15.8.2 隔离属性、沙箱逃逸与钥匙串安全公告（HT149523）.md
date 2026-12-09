# [事件] Apple macOS Sequoia 15.8.2 隔离属性、沙箱逃逸与钥匙串安全公告（HT149523）

* **攻击类型**：高危权限诱导与系统权限边界绕过 · 隔离属性校验绕过 Gatekeeper（`CVE-2026-64789`）、App Sandbox 沙箱逃逸（`CVE-2026-112569` 等）、用户钥匙串（Keychain）本地越权访问（`CVE-2026-28864`）、无授权击键监听（`CVE-2026-112575`）及本地 Root 提权（`CVE-2026-112668` 等）（系统安全公告与漏洞机制背景）
* **活跃时间与地区**：2026 年 10 月 26 日发布 macOS Sequoia 15.8.2（部分条目于 2026 年 11 月 20 日追加或更新；公告页面发布日期为 2026 年 11 月 20 日） · 全球范围（影响 macOS Sequoia 15.8.2 之前版本；原文未披露具体野外观测感染量、发案数或涉案金额）
* **涉事软件与样本**：受影响系统为 Apple macOS Sequoia（15.8.2 之前版本）。本公告未绑定特定在野恶意软件样本、包名、签名证书或 C2，集中修复覆盖“Gatekeeper 绕过 → 沙箱逃逸 → 钥匙串/隐私越权 → Root 提权”的关键组件及 CVE 编号：
  * **quarantine（文件属性与沙箱限制）**：`CVE-2026-64789`（文件属性校验缺陷导致恶意应用绕过 Gatekeeper 检查，Nosebeard Labs 的 Andreas Jaegersberger 与 Ro Achterberg 及匿名研究者报告）、`CVE-2026-112569`（访问控制缺陷允许应用突破沙箱，Iru 的 Csaba Fitzl `@theevilbit` 及匿名研究者报告）、`CVE-2026-112498`（沙箱逃逸，匿名研究者报告）
  * **其他 Gatekeeper 检查绕过组件**：`ArchiveService`（`CVE-2026-86937`、`CVE-2026-112568`）、`BOM`（`CVE-2026-84610` 文件隔离绕过、`CVE-2026-112672`）、`Carbon Core`（`CVE-2026-86941` 文件隔离绕过）、`CoreServicesUIAgent`（`CVE-2026-65368` 恶意构造磁盘镜像绕过 Gatekeeper）、`DesktopServices`（`CVE-2026-112428`）、`System Settings`（`CVE-2026-112512` 路径处理绕过 Gatekeeper；`CVE-2026-112556` 篡改已签名应用以在其上下文执行任意代码）
  * **其他沙箱逃逸与越界读写组件**：`AppleAVD`（`CVE-2026-112704`）、`App Store`（`CVE-2026-112690` WebContent 沙箱逃逸）、`CUPS`（`CVE-2026-84545` 沙箱逃逸并以 root 权限执行代码）、`DiskArbitration`（`CVE-2026-112570`）、`dyld`（`CVE-2026-112534`）、`Game Center`（`CVE-2026-64740`）、`Kernel`（`CVE-2026-112543`）、`libxpc`（`CVE-2026-112497`）、`Metal`（`CVE-2026-84542` 读取沙箱外文件）、`Printing`（`CVE-2026-112562`）、`Security`（`CVE-2026-65363`、`CVE-2026-112521`）、`System Settings`（`CVE-2026-112453`）、`zsh`（`CVE-2026-112555`）
  * **Security & SecurityAgent & WindowServer（钥匙串、证书校验、击键监听与 Root 提权）**：`Security`（`CVE-2026-28864` 本地攻击者获取用户 Keychain 条目，Alex Radocea 报告；`CVE-2026-112668`、`CVE-2026-86936`、`CVE-2026-112437`、`CVE-2026-112434`、`CVE-2026-112430` 获取 root 权限；`CVE-2026-112652` 绕过证书校验）、`SecurityAgent`（`CVE-2026-112493` 降级漏洞获取 root 权限，Mickey Jin 报告）、`WindowServer`（`CVE-2026-112575` 未经用户许可监听击键，Ricardo Prado 报告）
  * **隐私偏好绕过与敏感数据/提权组件**：`Accounts`（`CVE-2026-113898`）、`Control Center`（`CVE-2026-112462`）、`Kernel`（`CVE-2026-112624` 绕过隐私偏好；`CVE-2026-113900`、`CVE-2026-112438` root 提权）、`Photos Storage`（`CVE-2026-112660` 绕过隐私偏好、`CVE-2026-112676` 访问照片图库）、`Spotlight`（`CVE-2026-112567`、`CVE-2026-112557` 绕过隐私偏好、`CVE-2026-112441` 移除脆弱代码修复）、`Time Machine`（`CVE-2026-112447` 绕过隐私偏好）、`Siri`（`CVE-2026-86984` 通讯录信息、`CVE-2026-20648` 其他 iCloud 设备通知）、`Wi-Fi`（`CVE-2026-112537` 敏感位置信息）、`Storage` / `StorageKit` / `CloudKit` / `configd` / `CVMS` / `RemoteManagement` / `Screen Sharing Server`（root 提权或系统权限任意代码执行）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

*(注：本条目对应信源为 Apple 官方安全更新公告（HT149523），核心内容为系统组件漏洞的影响界定与修补方式，未记载具体在野攻击活动中的社工话术或终端弹窗界面截图。以下按公告披露的漏洞影响面还原从“Gatekeeper 绕过”到“钥匙串窃密与 Root 提权”的四层权限边界穿透路径。)*

#### 阶段 1：绕过文件隔离与 Gatekeeper 检查落地执行

* **行为序列与强迫交互**：
  1. 攻击者面向未升级至 macOS Sequoia 15.8.2 的目标主机投递恶意构造的 ZIP 归档、磁盘镜像或应用载荷。
  2. 根据 Apple 安全公告（HT149523），载荷可借助 `quarantine` 文件属性校验缺陷（`CVE-2026-64789`）、`CoreServicesUIAgent` 磁盘镜像处理逻辑缺陷（`CVE-2026-65368`）、`ArchiveService`（`CVE-2026-86937`、`CVE-2026-112568`）、`BOM`（`CVE-2026-84610`、`CVE-2026-112672`）、`Carbon Core`（`CVE-2026-86941`）、`DesktopServices`（`CVE-2026-112428`）或 `System Settings`（`CVE-2026-112512`）直接绕过 Gatekeeper 检查，免拦截进入执行态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：逃逸 App Sandbox 沙箱容器限制

* **行为序列与强迫交互**：
  1. 进入运行态后，恶意进程可进一步触发 `quarantine` 访问控制缺陷（`CVE-2026-112569`、`CVE-2026-112498`），或利用 `Security`（`CVE-2026-65363`、`CVE-2026-112521`）、`DiskArbitration`（`CVE-2026-112570`）、`dyld`（`CVE-2026-112534`）、`libxpc`（`CVE-2026-112497`）、`Kernel`（`CVE-2026-112543`）、`System Settings`（`CVE-2026-112453`）、`zsh`（`CVE-2026-112555`）及 `CUPS`（`CVE-2026-84545`）等漏洞逃逸 App Sandbox 容器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免交互越权触达用户钥匙串、隐私偏好与击键输入

* **行为序列与强迫交互**：
  1. 根据公告，`Security` 组件存在权限校验缺陷（`CVE-2026-28864`），允许本地攻击者越权访问用户的 Keychain（钥匙串）条目，无需通过高仿系统密码弹窗诱导用户输入口令。
  2. 同时，应用可利用 `WindowServer` 安全输入状态处理缺陷（`CVE-2026-112575`）在未经用户许可的情况下监听击键（monitor keystrokes without user permission），并借助 `Accounts`（`CVE-2026-113898`）、`Control Center`（`CVE-2026-112462`）、`Kernel`（`CVE-2026-112624`）、`Photos Storage`（`CVE-2026-112660`、`CVE-2026-112676`）、`Spotlight`（`CVE-2026-112567`、`CVE-2026-112557`）及 `Time Machine`（`CVE-2026-112447`）绕过系统隐私偏好限制读取敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：提权至 Root 与系统级持久化驻留

* **行为序列与强迫交互**：
  1. 在权限提升收割阶段，本地恶意应用可触发 `Security` 逻辑与用户属性校验缺陷（`CVE-2026-112668`、`CVE-2026-86936`、`CVE-2026-112437`、`CVE-2026-112434`、`CVE-2026-112430`）或 `SecurityAgent` 降级缺陷（`CVE-2026-112493`）直接获取 root 权限。
  2. 结合 `CUPS`（`CVE-2026-84545`）、`Kernel`（`CVE-2026-113900`、`CVE-2026-112438`）、`Storage`（`CVE-2026-112487`）、`StorageKit`（`CVE-2026-112541`、`CVE-2026-112492`、`CVE-2026-112548`）及 `System Settings` 已签名应用篡改缺陷（`CVE-2026-112556`），攻击者可完成全机敏感凭据收割与系统级持久驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apple Support — About the security content of macOS Sequoia 15.8.2 (HT149523)](https://support.apple.com/en-mo/149523)
