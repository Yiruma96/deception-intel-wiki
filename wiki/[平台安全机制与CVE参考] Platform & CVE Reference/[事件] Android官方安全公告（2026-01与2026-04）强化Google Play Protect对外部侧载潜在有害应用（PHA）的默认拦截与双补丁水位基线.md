# [事件] Android官方安全公告（2026-01与2026-04）强化Google Play Protect对外部侧载潜在有害应用（PHA）的默认拦截与双补丁水位基线

* **攻击类型**：高危权限诱导与侧载防护对抗 · 外部侧载潜在有害应用（PHA）默认拦截机制及双安全补丁水位治理基线
* **活跃时间与地区**：2026年1月5日发布（2026年1月公告）与 2026年4月6日发布、2026年4月8日更新 AOSP 链接（2026年4月公告） · 全球搭载 Android 10 及以上与 Google Mobile Services（GMS）的设备生态 · 两份公告重申 `Google Play Protect` 在 GMS 设备默认开启并对从 Google Play 之外安装应用的用户发出 PHA 风险警告，同时明确月度 `01` 日与 `05` 日双安全补丁水位字符串标准与 Project Mainline 协同修补规则
* **涉事软件与样本**：
  * **核心平台防护与更新机制**：
    * `Google Play Protect`：在所有搭载 `Google Mobile Services` 的设备上默认开启，持续监测滥用行为并针对潜在有害应用（`Potentially Harmful Applications, PHA`）发出警告，官方特别强调其对从 `Google Play` 商店外部侧载安装应用的用户尤为关键
    * `Project Mainline`（Google Play 系统更新）：针对 Android 10 及以上设备提供独立于完整 OTA 的核心组件安全更新，其日期字符串对齐当月 `01` 日安全补丁水位（如 `2026-01-01`、`2026-04-01`）
    * **双补丁水位字符串（`ro.build.version.security_patch`）**：`[ro.build.version.security_patch]:[2026-01-05]`（2026-01 公告全量水位）、`[ro.build.version.security_patch]:[2026-04-01]`（2026-04 核心 AOSP 水位）及 `[ro.build.version.security_patch]:[2026-04-05]`（2026-04 含硬件与合作方全量水位）
  * **当期公告修补的代表性漏洞组件**：
    * **2026年1月公告（`2026-01-05` 水位）**：`CVE-2025-54957`（`A-438955204`，Dolby `DD+ Codec` 子组件，Critical 级；Google Play 系统更新无当月新增条目）
    * **2026年4月公告（`2026-04-01` / `2026-04-05` 水位）**：`CVE-2026-0049`（`A-456471290`，Framework 组件，DoS，Critical，覆盖 AOSP `14, 15, 16, 16-qpr2`，无需额外执行权限且无需用户交互）；`CVE-2025-48651`（`StrongBox` 子组件，High，分别关联 Google `A-434039170`、NXP `A-467765081`、STMicroelectronics `A-467765894` 及 Thales `A-467762899`）
  * **样本与域名归档**：本公告为 AOSP 官方安全通告，未披露具体在野恶意 APK 包名、签名证书、钓鱼域名、C2 地址或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：引导脱离官方应用商店进行外部侧载

* **行为序列与强迫交互**：
  1. 在野恶意分发链路通常避开 Google Play 商店审核，通过仿冒网页、短信链接或即时通讯工具向目标用户投递独立 APK 安装包，引导用户从 Google Play 之外的来源执行侧载安装。
  2. 正如 2026-01 与 2026-04 两期公告共同指出的生态风险分布：商店外安装通道（install apps from outside of Google Play）是终端遭遇潜在有害应用（PHA）接触的主要高风险入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发 Google Play Protect 默认 PHA 拦截与风险提示

* **行为序列与强迫交互**：
  1. 在搭载 Google Mobile Services（GMS）的终端上，默认启用的 Google Play Protect 会针对外部侧载行为执行实时监测与扫描校验。
  2. 当检测到潜在有害应用（PHA）或未认证高风险安装源时，端侧系统主动弹出警示拦截用户直接完成安装或运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：对抗端侧默认防护（诱导关闭 Play Protect 或系统安全扫描）

* **行为序列与强迫交互**：
  1. 由于 Play Protect 在 GMS 设备上处于默认启用状态且重点覆盖外部侧载场景，未关闭该防护前恶意侧载应用往往难以直接完成落地与后续持久化。
  2. 攻击者在实网对抗中常围绕该默认防护机制展开社工绕过，诱导用户手动停用 Play Protect 扫描或信任未知来源应用，从而削弱平台侧事前阻断能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用 `01/05` 双补丁水位滞后窗口扩大端侧影响

* **行为序列与强迫交互**：
  1. 在设备未同步升级至对应月份的 `01` 级 AOSP 核心补丁或 `05` 级含芯片/StrongBox 等全量补丁（且未通过 Android 10+ 的 Google Play 系统更新补齐组件）时，终端暴露于已披露的高危与严重级漏洞窗口（如免额外权限、免交互即可触发的 Framework 拒绝服务 `CVE-2026-0049` 或硬件密钥管理 `StrongBox` 缺陷 `CVE-2025-48651`）。
  2. 攻击载荷在解除端侧默认侧载拦截后，可进一步结合未修补漏洞面及高危权限诱导链路完成窃密、持久化或设备可用性破坏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Security Bulletin—January 2026 - AOSP](https://source.android.com/docs/security/bulletin/2026/2026-01-01)
  * [Android Security Bulletin—April 2026 - AOSP](https://source.android.com/docs/security/bulletin/2026/2026-04-01)
