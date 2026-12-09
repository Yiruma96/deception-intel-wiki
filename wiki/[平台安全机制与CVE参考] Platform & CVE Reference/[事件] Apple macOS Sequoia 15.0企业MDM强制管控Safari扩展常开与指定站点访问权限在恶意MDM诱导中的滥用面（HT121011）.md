# [事件] Apple macOS Sequoia 15.0企业MDM强制管控Safari扩展常开与指定站点访问权限在恶意MDM诱导中的滥用面（HT121011）

* **攻击类型**：企业配置与浏览器权限滥用（恶意 MDM 移动设备管理描述文件诱导安装、`macOS Sequoia 15.0` 新增 Safari 扩展强制常开与站点白名单策略滥用、`PrivacyPreferencesPolicyControl` 预授权高危系统目录及防禁用系统扩展）
* **活跃时间与地区**：2025 年 7 月 29 日（Apple 官方企业特性说明文档 HT121011 英文版发布日期，覆盖 macOS Sequoia 15.0 至 15.6） · 全球 macOS Sequoia 15.0 及以上版本终端 · 官方企业文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及系统为 macOS Sequoia（15.0+）；核心机制为 Apple MDM（移动设备管理）与 Safari 浏览器扩展管控策略（官方文档提及系统路径与命令行包括「System Settings > General > Device Management」、旧称「Profiles」、`profiles renew -type enrollment`、`PrivacyPreferencesPolicyControl` 载荷及 `SystemPolicySysAdminFiles` 权限标识、`launchd` 配置文件及 `System Settings > Privacy > Local Network`）；官方文档未披露具体在野恶意 `.mobileconfig`、涉诈扩展包名、TeamID、钓鱼域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装企业/网络配置引流

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方企业特性文档 HT121011（*What's new for enterprise in macOS Sequoia*）梳理 `macOS Sequoia 15.0+` 新增 MDM 设备管理能力在恶意配置诱导场景下的高危滥用面；Apple 官方文档为系统能力说明，未记录具体在野钓鱼页面话术、伪装 IT 支持品牌或外部投递域名。
  2. 在恶意 MDM 诱导攻击模型中，攻击者通常将恶意 `.mobileconfig` 配置描述文件或注册包伪装为企业 IT 合规配置、安全证书、VPN 配置或网络接入凭证，诱骗个人或非受管 Mac 用户下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导前往“设备管理”完成恶意 MDM 描述文件注册

* **行为序列与强迫交互**：
  1. 依据 HT121011 披露的界面与机制变更，自 `macOS Sequoia 15.0` 起，系统设置中原先的「Profiles（描述文件）」入口正式更名为「Device Management（设备管理）」，并迁移至「System Settings > General > Device Management（系统设置 → 通用 → 设备管理）」下。
  2. 此外，官方文档明确若设备尚未注册 MDM，执行 `profiles renew -type enrollment` 命令不再需要管理员凭据（admin credentials）；同时 `macOS 15` 不再支持基于描述文件的 User Enrollment（用户须在设置中登录 Managed Apple Account）。
  3. 攻击者借指引用户打开「System Settings > General > Device Management」确认安装并完成设备管理授权，使恶意 MDM 服务器获得整机配置下发控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用 Sequoia 新增 MDM 策略强制开启 Safari 扩展并预授系统权限

* **行为序列与强迫交互**：
  1. 根据 HT121011 中 `macOS Sequoia 15.0` 的 `Device Management` 章节说明，MDM 可直接管控哪些 Safari 扩展被允许（allowed）、强制常开（always on）或常关（always off），并直接指定这些扩展可访问的网站清单（what websites they can access）。在恶意 MDM 控制下，攻击者可无需用户在 Safari 扩展设置中逐一勾选确认或逐站授权，直接强制常驻窃密扩展并放开敏感网站访问范围。
  2. 同一版本新增的多项高权 MDM 能力亦可被串联用于巩固控制与隐匿告警：
     * MDM 可直接安装可执行文件、脚本及 `launchd` 配置文件，并将其存放在安全且防篡改的系统位置（secure and tamper-resistant location）；
     * MDM 可禁止用户在「System Settings」中禁用系统扩展（prevent system extensions from being disabled）；
     * 通过 `PrivacyPreferencesPolicyControl` 载荷，MDM 可对特定应用预审批 `SystemPolicySysAdminFiles` 访问权限（HT121011 同时指出在受 MDM 管理设备上尝试通过 `dscl` 与 `dsimport` 修改用户主目录时将触发隐私提示）；
     * 自 `macOS Sequoia 15.1` 起，MDM 还可抑制使用已弃用内容捕获技术的应用所触发的系统弹窗提示（prevent prompts triggered by apps using deprecated content capture technologies）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默浏览器会话劫持与持久化驻留

* **行为序列与强迫交互**：
  1. 当恶意 Safari 扩展被 MDM 强制设为常开（always on）并获授目标网站访问权后，受害者在日常浏览网银、企业邮箱、云服务或 Web3 站点时，其登录凭据、表单输入与会话 Cookie 均可被扩展静默截获。
  2. 配合 MDM 下发的防篡改 `launchd` 驻留任务、不可禁用系统扩展以及 `PrivacyPreferencesPolicyControl` 预授权策略，攻击者能够在不依赖反复人工点按弹窗的情况下维持长期持久化控制与隐蔽数据回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's new for enterprise in macOS Sequoia (HT121011) - Apple Support](https://support.apple.com/en-mk/121011)
