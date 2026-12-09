# [事件] Apple Platform Security《Managing FileVault in macOS》（2026-01更新）：SecureToken与Bootstrap Token机制及恶意MDM托管磁盘加密风险

* **攻击类型**：高危权限诱导与磁盘密钥劫持风险 · 借助假密码框窃取 macOS 管理员凭据或诱骗注册恶意 MDM，滥用 APFS 卷 SecureToken、Bootstrap Token 与 FileVault 恢复密钥托管机制实施磁盘加密控制权劫持
* **活跃时间与地区**：2026 年 1 月 28 日更新（覆盖 macOS 10.13 APFS 与 macOS 10.15+ Bootstrap Token 演进周期） · 全球范围（Apple 官方平台安全基准文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照机制为 macOS FileVault 全盘加密与密钥授权体系，涵盖 APFS 卷、SecureToken（密钥加密密钥 KEK 封装）、Bootstrap Token、个人恢复密钥（PRK）、机构恢复密钥（IRK）、`AuthenticationAuthority`（`;DisabledTags;SecureToken`）、`dscl`、`profiles` 命令行工具、`fdesetup` 以及 Apple Business Manager / Apple School Manager 受监管 MDM 托管服务（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗窃取管理员凭据或诱导批准流氓 MDM 注册

* **行为序列与强迫交互**：
  1. 在正常 macOS 运维体系中，Apple 2026 年 1 月 28 日更新的《Managing FileVault in macOS》规范通过两层 Token 保护 APFS（macOS 10.13 及更高版本）全盘加密授权链：其一为 **SecureToken**，即由用户密码保护的密钥加密密钥（KEK）封装版本，在创建用户、设置首个用户密码或用户首次登录时生成（自动化配置阶段可通过 `sudo dscl . append /Users/<user name> AuthenticationAuthority ";DisabledTags;SecureToken"` 延迟预登录分配）；其二为 **Bootstrap Token**（macOS 10.15 引入），需 Mac 通过 Apple Business Manager 或 Apple School Manager 注册为受监管的 MDM 设备，在持有 SecureToken 的用户首次登录时自动生成并托管至 MDM（或通过 `profiles` 命令行工具生成），用于为后续本地/移动用户授予 SecureToken 并在 Apple Silicon Mac 上授权内核扩展与软件更新。
  2. 在恶意诱导场景中，攻击者通过高仿系统授权密码框（如 `osascript` 弹窗）诱骗受害者输入 macOS 管理员明文密码，或者通过社会工程学话术诱导个人用户在系统设置中批准安装并信任流氓 MDM 配置描述文件，从而切入 FileVault 密钥授权链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：滥用 SecureToken 或恶意 MDM 策略接管加密配置

* **行为序列与强迫交互**：
  1. 当攻击者窃取到持有 SecureToken 的管理员账号及明文密码后，即可在终端或脚本环境下绕过普通用户权限限制，具备调用 `fdesetup` 等底层管理工具干预 FileVault 状态与密钥授权的能力。
  2. 若受害者被诱骗将 Mac 接入了攻击者控制的流氓 MDM 服务端，恶意 MDM 可下发强制开启 FileVault 的配置策略，设定将个人恢复密钥（PRK）托管至恶意服务端，或接管由系统自动生成并上报的 Bootstrap Token，在无需用户再次显式确认的情况下变更磁盘加密策略与账户解锁授权链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默托管恢复密钥与篡改本地解锁通道

* **行为序列与强迫交互**：
  1. 攻击者借助合法管理员 SecureToken 权限或恶意 MDM 托管通道，在受害者不知情的情况下完成 FileVault 加密策略变更或恢复密钥导出/托管，使原本仅限设备持有者或合规企业 IT 掌握的解锁凭据落入外部控制。
  2. 若同时配合通过 Bootstrap Token 或管理员凭据修改本地账户密码、吊销原用户解锁资格，受害者原有的登录口令将无法解密 APFS 启动卷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：叠加密钥控制与远端锁机形成不可逆资产胁迫

* **行为序列与强迫交互**：
  1. 一旦攻击者同时掌握流氓 MDM 远端锁机能力与 FileVault 恢复密钥控制权，或通过改密结合加密锁死本地启动卷，受害者将面临整盘数据无法解锁、恢复密钥完全被攻击者掌控的不可逆资产胁迫局面。
  2. 在端侧与企业治理侧，需重点监控非受管个人 Mac 上调用 `fdesetup` 修改 FileVault 配置、导出或托管恢复密钥，以及向未知外部 MDM 域名上报 Bootstrap Token 的异常行为，阻断合法全盘加密机制被武器化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Managing FileVault in macOS - Apple Support](https://support.apple.com/guide/security/managing-filevault-sec8447f5049/web)
