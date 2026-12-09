# [事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案

* **攻击类型**：高危权限诱导 · 恶意 `.pkg` 封装 `.mobileconfig` 诱导 macOS 管理员授权完成流氓 MDM 纳管并植入受信任私有根证书（Mythic Orthrus / MicroMDM 范式）
* **活跃时间与地区**：2024 年 11 月纳入梳理（HackTricks macOS 红队技术文档与企业 MDM 攻防研究披露） · 全球 macOS 个人及企业终端 · 原文未披露具体发案数量、感染总量或涉案金额
* **涉事软件与样本**：伪装及滥用组件涵盖 Mythic 框架 `Orthrus` 代理、Mythic `Typhon` 监听器、自建 `MicroMDM` 服务器、第三方签发辅助站 `mdmcert.download`、恶意 `.mobileconfig` 描述文件、`.pkg` 安装包（含嵌套实样 `FPMPlayer.pkg`）；目标及仿冒企业 MDM 生态包括 `Jamf Pro`（`jamf` 二进制、`/Library/Preferences/com.jamfsoftware.jamf.plist`、`/Library/LaunchAgents/com.jamf.management.agent.plist`、`/Library/Application Support/Jamf/JAMF.keychain`、`https://<company-name>.jamfcloud.com/enroll/`）与 `Kandji`；关联在野本地恶意 PKG 实样（家族 `Signed-PKG-Dropper`）：有效 Apple 安装包开发者证书 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)` 签发，SHA-256 `302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567`（加密归档 SHA-256 `1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835`，体积 `25,860` 字节；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Signed-PKG-Dropper_302ad1644228_302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Signed-PKG-Dropper_302ad1644228fadb.unknown`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：基础设施预置与 Safari 自动解压投递伪装 PKG

* **行为序列与强迫交互**：
  1. 攻击者预先搭建自控 MDM 服务端（如部署开源 `MicroMDM`），并通过供应商签发机制（如借助 `https://mdmcert.download/` 获取由厂商签名的 CSR）取得合规签发能力，准备用于设备纳管的恶意 `.mobileconfig` 描述文件。
  2. 为绕过常规应用安装拦截并降低用户戒心，攻击者将内嵌 `.mobileconfig` 的恶意 `.pkg` 安装包压缩为 `.zip` 归档投递给目标；当受害者使用 macOS Safari 浏览器下载该 `.zip` 文件时，因 Safari 默认将压缩包视为“安全”文件并在下载后自动打开解压，恶意 `.pkg` 直接暴露在下载目录中。
  3. 在对应在野关联实样（`302ad1644228`）中，攻击者进一步使用有效 Apple 开发者证书 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)` 对仅 `25,860` 字节的 XAR 格式 PKG 进行签名，外层 PKG 内部嵌套 `FPMPlayer.pkg` 伪装为播放器安装程序，以合法签名状态零警告通过 Gatekeeper 校验。
  4. 若针对已部署 Jamf Pro 的企业环境，攻击者亦可能通过 `https://<company-name>.jamfcloud.com/enroll/` 自助注册入口（配合 `JamfSniper.py` 密码喷洒或账号枚举表单）窃取或滥用管理凭据。
* **真实诱骗原话 / 界面文案**：

> **【Jamf 自助设备注册（Self-Enrolment）网页表单界面文案（HackTricks 报告实景截图）】**
> * `"Assign to user"`（直译：「分配给用户」）
> * `"Select the site to use for enrolling this computer or mobile device."`（直译：「选择用于注册此计算机或移动设备的站点。」）
> * `"Company-Name"`（直译：「公司名称」——站点下拉选择框占位文本）
> * `"Enroll"`（直译：「注册」——提交按钮）

![阶段 1 实景（报告原图）：HackTricks 报告展示的 Jamf Pro 自助注册表单界面，包含“Assign to user”输入框、“Select the site to use for enrolling this computer or mobile device.”提示、“Company-Name”站点下拉框及蓝色“Enroll”按钮](../../../../assets/report_screenshots/p1_perm/angelica-gitbook-io-54449c3e25_ad6b1655.png)

#### 阶段 2：诱导双击 PKG 并在系统安装器输入管理员密码以 root 上下文执行

* **行为序列与强迫交互**：
  1. 受害者双击下载并自动解压出的 `.pkg` 文件，macOS 原生安装器（Installer）加载包内的 `Distribution` 与 `welcome.html` 等欢迎界面资源，引导用户点击继续安装。
  2. 原生安装器向导在安装确认环节弹出系统级管理员授权密码框，要求受害者输入本机管理员用户名与密码；该弹窗为 macOS Installer 原生提权界面而非伪造输入框，受害者输入密码后即赋予安装流程 `root` 执行上下文。
  3. 在 `root` 权限下，安装包通过安装脚本或内嵌载荷触发 `.mobileconfig` 的安装与 MDM 注册（Enrollment）流程（Mythic 代理 `Orthrus` 即采用此类由 PKG 投递 `mobileconfig` 并以 `root` 权限安装的机制）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原权威文档与关联档案记述：攻击者将恶意 MDM 注册 `.mobileconfig` 封装进压缩包内的 `.pkg` 安装包，伪装为常规软件或播放器（如关联实样 TOC 中的 `FPMPlayer.pkg`），诱导用户在系统安装向导中输入管理员密码以 `root` 权限触发安装。

#### 阶段 3：完成流氓 MDM 纳管并自动将私有 SSL 证书写入受信任根 CA

* **行为序列与强迫交互**：
  1. 受害者在系统提示中确认安装描述文件并完成设备注册后，该 Mac 被正式纳管至攻击者控制的 `MicroMDM` 等流氓 MDM 服务器。
  2. 根据 macOS MDM 注册机制，设备在完成 MDM 注册的瞬间会自动将该 MDM 服务器的 SSL 证书添加为系统的**受信任证书颁发机构（Trusted CA）**。
  3. 借由这一信任锚点注入，攻击者无需再依赖公开或被盗的 Apple 开发者账号签名，即可使用自建 CA 为后续任意应用程序自行签发证书并通过系统信任校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：复用 MDM 通道作合法 C2，远程静默装包、建管理员与接管 FileVault

* **行为序列与强迫交互**：
  1. 纳管成功后，攻击者直接复用 macOS MDM 协议作为加密且隐蔽的命令与控制（C2）通道，向受控主机持续下发管理指令。
  2. 依托 MDM 最高设备管理权限，攻击者可远程执行多项高危操作：查询、安装或卸载系统配置描述文件（Profiles）；静默安装由流氓 CA 自签名的任意恶意应用程序；创建隐藏的本地管理员账户；设置固件（EFI）密码；以及查询或修改全盘加密 FileVault 的恢复密钥。
  3. 在针对已有 Jamf 环境终端的同类接管变体中，攻击者亦可通过恶意 `.pkg` 覆盖 `/Library/Preferences/com.jamfsoftware.jamf.plist` 中的 JSS 服务器 URL，将原有合法 Jamf 代理（以 `LaunchDaemon` / `/Library/LaunchAgents/com.jamf.management.agent.plist` 持久化）劫持指向 Mythic `Typhon` 监听器，或提取 Hardware UUID 与 `/Library/Application Support/Jamf/JAMF.keychain` 仿冒设备通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简双层 XAR/PKG 结构（关联实样 `302ad1644228`）**：
  * 实样字节校验为标准 XAR 容器（文件头魔数 `78617221 001c0001`，即 `"xar!"` 头部 28 字节、版本 1），全包体积仅 `25,860` 字节，远小于常规桌面应用安装包（通常为数兆至数十兆），属于纯脚本/微型载荷触发器特征。
  * XAR 目录结构（TOC）实测包含：`Distribution`、`Resources`、`welcome.html`、嵌套子包 `FPMPlayer.pkg` 以及标准安装包组件 `Bom`、`Payload`、`Scripts`、`PackageInfo`，形成外层 XAR 嵌套子 `.pkg` 的双层安装结构。
* **合法开发者证书白签名对抗与持久化路径**：
  * 样本记录签名主体为有效 Apple 安装包证书 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`，可直接绕过未签名软件的 Gatekeeper 拦截警告。
  * 注意边界：本地静态字节检查已证实 `302ad1644228` 的 XAR 容器格式、25,860 字节体积与 `FPMPlayer.pkg` 双层 TOC 结构；但当前本地样本归档尚未单独解包提取 `Scripts` 内文、`codesign` 完整输出或内部 `.mobileconfig` 实体，相关 `mobileconfig` MDM 纳管链与签名主体归属结合 HackTricks 权威研究与原样本档案记录联动印证。
* **Jamf 劫持与凭证提取关键系统路径（HackTricks 披露）**：
  * 配置文件与持久化路径：`/Library/Preferences/com.jamfsoftware.jamf.plist`、`/Library/LaunchAgents/com.jamf.management.agent.plist`、`/Library/Application Support/Jamf/JAMF.keychain`、`/Library/Application Support/Jamf/tmp/`。
  * 硬件 UUID 读取特征：`ioreg -d2 -c IOPlatformExpertDevice` 提取 `IOPlatformUUID`；本地账户与组信息路径 `/var/db/dslocal/nodes/Default/users/` 与 `/var/db/dslocal/nodes/Default/groups/admin.plist`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Abusing macOS MDMs as C2 via PKG-Delivered mobileconfig Enrollment (Mythic Orthrus Technique) - HackTricks](https://angelica.gitbook.io/hacktricks/macos-hardening/macos-red-teaming)
* **真实下载样本**：
  * 关联本地样本报告：[macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164.md)
  * 完整 SHA-256：`302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567`（加密归档 SHA-256：`1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Signed-PKG-Dropper_302ad1644228_302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Signed-PKG-Dropper_302ad1644228fadb.unknown`
