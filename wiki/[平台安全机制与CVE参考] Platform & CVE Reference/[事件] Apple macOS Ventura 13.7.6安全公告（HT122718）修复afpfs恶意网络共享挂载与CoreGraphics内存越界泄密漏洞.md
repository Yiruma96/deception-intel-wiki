# [事件] Apple macOS Ventura 13.7.6安全公告（HT122718）修复afpfs恶意网络共享挂载与CoreGraphics内存越界泄密漏洞

* **攻击类型**：高危权限诱导 / 系统底层权限绕过、恶意网络共享挂载诱骗与文件解析内存泄密（系统安全公告）
* **活跃时间与地区**：2025年5月12日发布补丁（macOS Ventura 13.7.6） · 全球（面向 macOS Ventura 存量终端） · Apple 官方公告共修补 28 个组件条目下的 30 个 CVE 漏洞，原文未披露野外具体发案数、感染量或涉案金额
* **涉事软件与样本**：受影响系统为 `macOS Ventura`（13.7.6 之前版本）；核心涉事系统组件与 CVE 包括 `afpfs`（`CVE-2025-31240`、`CVE-2025-31237`）、`CoreGraphics`（`CVE-2025-31196`、`CVE-2025-31209`）、`Sandbox`（`CVE-2025-31224`）、`SharedFileList`（`CVE-2025-31247`）、`DiskArbitration`（`CVE-2025-30453`、`CVE-2025-24258`）、`iCloud Document Sharing`（`CVE-2025-30448`）、`Installer`（`CVE-2025-31232`）、`Mobile Device Service`（`CVE-2025-24274`）、`mDNSResponder`（`CVE-2025-31222`）、`SoftwareUpdate`（`CVE-2025-30442`）、`Notification Center`（`CVE-2025-24142`）、`StoreKit`（`CVE-2025-31242`）、`Security`（`CVE-2025-31221`、`CVE-2025-31213`）、`Weather`（`CVE-2025-31220`）、`AppleJPEG`（`CVE-2025-31251`）、`Audio`（`CVE-2025-31235`）、`CoreAudio`（`CVE-2025-31208`）、`CoreMedia`（`CVE-2025-31239`、`CVE-2025-31233`）、`Kernel`（`CVE-2025-24144`、`CVE-2025-31219`、`CVE-2025-31241`）、`libexpat`（`CVE-2024-8176`）、`Libinfo`（`CVE-2025-30440`）、`Pro Res`（`CVE-2025-31245`）、`WebContentFilter`（`CVE-2025-24155`）；公告未披露特定恶意样本哈希、包名或 C2

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导挂载恶意网络共享或投递特制文件

* **行为序列与强迫交互**：
  1. 攻击者面向未升级至 macOS Ventura 13.7.6 的终端用户或本地受限应用环境，构造恶意 AFP（Apple Filing Protocol）网络共享服务器或特制图形/媒体文件（如用于 `CoreGraphics`、`AppleJPEG`、`CoreMedia`、`CoreAudio` 解析的畸形文件）。
  2. 诱使用户在访达或外部链接中触发挂载恶意 AFP 网络共享卷，或诱导系统/应用打开、预览并解析恶意构造的文件与媒体载荷；同时恶意应用亦可经由安装器或普通应用包形式落地终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发 AFP 挂载校验缺陷或图形解析越界读取

* **行为序列与强迫交互**：
  1. 当用户挂载恶意构造的 AFP 网络共享时，触发 `afpfs` 组件校验不足缺陷（`CVE-2025-31240`、`CVE-2025-31237`），直接导致系统异常终止（System Termination）。
  2. 当终端应用或系统服务解析恶意构造的图形或媒体文件时，触发 `CoreGraphics` 输入校验/边界检查缺陷（`CVE-2025-31196`、`CVE-2025-31209`）发生越界读取（Out-of-bounds Read），导致拒绝服务、泄露进程内存内容或泄露用户信息；同类畸形媒体文件亦可触发 `AppleJPEG`（`CVE-2025-31251`）与 `CoreMedia`（`CVE-2025-31233`、`CVE-2025-31239`）进程内存损坏或应用异常终止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：绕过隐私偏好、沙箱与权限边界

* **行为序列与强迫交互**：
  1. 已落地终端的恶意应用或沙箱应用利用同批次修补的权限与逻辑漏洞进一步突破系统防护边界：通过 `Sandbox` 逻辑缺陷（`CVE-2025-31224`）绕过特定隐私偏好设置（Privacy preferences），或利用 `SharedFileList` 状态管理缺陷（`CVE-2025-31247`）访问文件系统受保护区域。
  2. 在更高权限链路下，恶意应用可利用 `DiskArbitration` 权限检查缺陷（`CVE-2025-30453`、`CVE-2025-24258`）、`Mobile Device Service` 输入验证缺陷（`CVE-2025-24274`）、`SoftwareUpdate` 缺陷（`CVE-2025-30442`）或 `mDNSResponder` 正确性缺陷（`CVE-2025-31222`）获取 `root` 或提升的系统权限，并结合 `Libinfo`（`CVE-2025-30440`）绕过 ASLR。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取敏感数据、钥匙串关联信息或破坏系统可用性

* **行为序列与强迫交互**：
  1. 借助未打补丁系统的隐私与日志脱敏缺陷，恶意或沙箱应用可从 `Installer`（`CVE-2025-31232`）、`Notification Center`（`CVE-2025-24142`）及 `StoreKit`（`CVE-2025-31242`）获取敏感用户数据，通过 `Weather`（`CVE-2025-31220`）读取敏感位置信息，或利用 `Security` 日志脱敏缺陷（`CVE-2025-31213`）读取用户 iCloud 钥匙串（iCloud Keychain）中关联的用户名与网站记录。
  2. 攻击者还可利用 `iCloud Document Sharing` 授权检查缺失（`CVE-2025-30448`）在未经身份验证的情况下开启 iCloud 文件夹共享，或通过 `WebContentFilter`（`CVE-2025-24155`）与 `Kernel`（`CVE-2025-24144`、`CVE-2025-31219`）泄露内核状态与内存甚至损坏内核内存，威胁未升级 macOS Ventura 设备的稳定运行与数据机密性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [About the security content of macOS Ventura 13.7.6 (HT122718) - Apple Support](https://support.apple.com/en-us/122718)
