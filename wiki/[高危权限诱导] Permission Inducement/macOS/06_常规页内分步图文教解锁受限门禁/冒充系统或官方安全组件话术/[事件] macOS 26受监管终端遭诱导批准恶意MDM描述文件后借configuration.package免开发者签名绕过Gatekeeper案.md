# [事件] macOS 26受监管终端遭诱导批准恶意MDM描述文件后借configuration.package免开发者签名绕过Gatekeeper案

* **攻击类型**：高危权限诱导 · 恶意 MDM 描述文件纳管与声明式软件包 Gatekeeper 豁免机制滥用
* **活跃时间与地区**：2026 年 10 月收录分析 · 全球（波及 macOS 15 Sequoia 至 macOS 26 Tahoe 及更高版本受监管终端；原文未披露具体发案数及经济损失）
* **涉事软件与样本**：恶意 `.mobileconfig` MDM 注册描述文件、攻击者私有 CA 根证书与中间证书、系统作用域声明式配置 `com.apple.configuration.package`；相关企业设备管理分析涉及 Jamf Pro、Kandji、MicroMDM 等生态组件（原文未提供活跃样本哈希或钓鱼域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导下载恶意 MDM 注册描述文件

* **行为序列与强迫交互**：
  1. 现代 macOS 已阻断仅凭本地安装包或浏览器自动解压静默完成 MDM 纳管的路径，攻击者需借远程办公入网、安全合规或设备配置等名义，诱骗用户主动下载 `.mobileconfig` 注册描述文件。
  2. 在企业自助注册场景中，攻击者亦可利用仿冒或开放的 MDM 自助注册网页表单收集凭据并引导设备纳入管理。
* **真实诱骗原话 / 界面文案**：

> **【MDM 自助注册门户界面文案（报告原图）】**
> * `"Assign to user"`（分配给用户）
> * `"Select the site to use for enrolling this computer or mobile device."`（选择用于注册此电脑或移动设备的站点。）
> * `"Enroll"`（注册）

![阶段 1 实景（报告原图）：MDM 自助注册表单界面（含用户分配、站点选择与 Enroll 注册按钮）](../../../../assets/report_screenshots/p1_perm/hacktricks-wiki-b26506e4d8_78fe4de9.png)

#### 阶段 2：引导手动批准描述文件并植入私有信任链

* **行为序列与强迫交互**：
  1. 用户按引导进入「系统设置 → 通用 → 设备管理（`System Settings → General → Device Management`）」，手动打开并批准已下载的 `.mobileconfig` 描述文件。
  2. 由于 MDM 注册本身不会自动将服务端 TLS 证书设为受信任根证书，攻击者需在注册描述文件或配套信任描述文件中同步附带私有 CA 根证书与中间证书，以建立受终端信任的证书链及设备身份认证通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：设备管理服务端（JSS）密钥生成、设备证书签发与请求签名认证机制示意图](../../../../assets/report_screenshots/p1_perm/hacktricks-wiki-b26506e4d8_913e0eef.png)

#### 阶段 3：借受监管 MDM 通道推送声明式软件包

* **行为序列与强迫交互**：
  1. 在受监管（Supervised）的 macOS 26 及更高版本终端上，已接管 MDM 服务的攻击者可在系统作用域下发 `com.apple.configuration.package` 声明式软件包配置。
  2. 该声明指向 HTTPS 托管的安装包清单（`ManifestURL`）及具备设备可验证签名的安装包，并将安装策略设为强制（`Required`），通过 `package.list` 状态项确认部署结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免 Apple Developer ID 签名绕过 Gatekeeper 执行

* **行为序列与强迫交互**：
  1. macOS Gatekeeper 对通过设备管理通道部署的应用不执行 Apple Developer ID 签名及公证校验。
  2. 只要外层软件包签名能够通过设备信任链验证，其中封装的无官方开发者签名应用即可绕过常规拦截静默落地执行，同时攻击者还可借 MDM 通道获得配置管理、应用分发与本地账户管控等整机控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **证书与信任锚分离机制**：MDM 服务端 TLS 证书、客户端认证身份证书与代码/包签名证书分属不同用途；仅持有受信任的服务器 TLS 证书无法直接签发安装包，必须额外具备受终端信任的私有 CA 与相应签名身份。
* **声明式软件包豁免特性**：macOS 26+ 系统作用域的 `com.apple.configuration.package` 声明依赖清单文件校验包体摘要与唯一应用标识，并在设备管理特权路径下豁免 Gatekeeper 的 Developer ID 校验。
* **合法管理通道信任边界**：若企业已有 MDM 控制台管理凭据失陷或终端本地管理配置被篡改，攻击者可复用既有设备管理信任链实现高权限载荷分发，防御侧需重点审计非白名单 `.mobileconfig` 及自定义根证书导入行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS 26 MDM Enrollment Profile Approval & com.apple.configuration.package Gatekeeper Exemption - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-red-teaming/index.html)
