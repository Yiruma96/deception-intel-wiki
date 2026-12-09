# [事件] Android Play Integrity API反滥用与App Access Risk判定：识别侧载篡改、截屏录屏与无障碍控屏会话

* **攻击类型**：端侧运行环境篡改、侧载重打包与运行时屏幕窃取/无障碍控屏风险识别与反滥用防护机制
* **活跃时间与地区**：全球 Android 生态（支持 Android 6.0 / API 级别 23 及更高版本；库 v1.3.0 及更早版本支持 Android 5.0 / 4.4；`MEETS_STRONG_INTEGRITY` 适用于 Android 13 及更高版本；覆盖手机、平板电脑、可折叠设备、Android Auto、Android TV、Android XR、ChromeOS、Wear OS 与 Google Play 游戏电脑版；默认每款应用每日总请求上限 10,000 次，可申请提高）
* **涉事软件与样本**：
  * **核心防护与判定组件**：Google Play Integrity API（库 `v1.4.0` 及更高版本 / `v1.3.0` 及更早版本）、Google Play 保护机制（Play Protect）、reCAPTCHA Enterprise（适用于 Android 的 SDK）、Google Cloud 项目与 Play 管理中心
  * **演示参考应用**：官方 GitHub 开源示例应用（含流式微应用、游戏微应用、银行微应用及 Node 后端服务器）
  * **核心判定与防重放字段**：`requestDetails`（`requestHash`、`nonce`）、`appIntegrity`（`appRecognitionVerdict: PLAY_RECOGNIZED`）、`accountDetails`（`appLicensingVerdict: LICENSED`）、`deviceIntegrity`（`MEETS_STRONG_INTEGRITY`、`MEETS_DEVICE_INTEGRITY`、`MEETS_BASIC_INTEGRITY`）、`deviceAttributes`、`appAccessRiskVerdict`、`playProtectVerdict`、`recentDeviceActivity`、`deviceRecall`（Beta 版，含 `writeDates`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：攻击者构造高风险设备环境与后台控屏威胁

* **行为序列与强迫交互**：
  1. 攻击者或欺诈者通过侧载分发经过代码篡改的二进制文件、利用未应用近期安全补丁的设备、在已取得 Root 权限的设备或模拟环境中运行应用，或从正常设备批量生成有效证明结果并供给自动化机器人实施大规模滥用与代理攻击。
  2. 在受害者设备上，攻击者诱导或利用未授权的第三方应用在后台驻留运行，意图在目标应用（如网银、游戏或流媒体应用）受保护会话期间截取屏幕画面、显示恶意叠加层，或通过滥用 Android 无障碍权限直接控制设备交互；部分高风险环境中设备还可能处于已关闭 Google Play 保护机制或已安装已知危险应用的状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：敏感操作节点触发内容绑定的按需完整性请求

* **行为序列与强迫交互**：
  1. 当用户在受保护应用（例如银行微应用的高价值操作、游戏微应用的受保护会话、流式微应用的服务器端资源访问）发起关键操作或服务器请求时，应用不在本地缓存旧判定结果，而是在操作发生瞬间向 Play Integrity API 按需发起请求，防止诈骗者绕过或重放先前正常的完整性检查。
  2. 应用优先采用标准 API 请求（需提前几秒预热，典型延迟几百毫秒，支持频繁按需检查且由 Google Play 自动缓解重放），或针对极低频核心操作采用传统 API 请求（无需预热，典型延迟几秒）。
  3. 发起请求前，应用先对所有相关请求字段进行加密或哈希摘要处理，再将其写入标准请求的 `requestHash` 字段（内容绑定）或传统请求的 `nonce` 字段，确保请求无法被明文窃用或跨请求复制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Play Integrity API 概览流程——用户操作触发评估请求、Google Play 返回设备/应用/账号判定、后端服务器决策后续动作](../assets/report_screenshots/p1_perm/developer-android-com-1f81d59d25_476c46bf.png)

#### 阶段 3：后端核验硬件安全信号与 App Access Risk 风险判定

* **行为序列与强迫交互**：
  1. Play Integrity API 基于由硬件支持的安全信号，抽象屏蔽不同 Android SDK 版本、设备型号与厂商认证密钥差异，向应用后端服务器回传分层完整性判定响应。
  2. 后端服务器首先执行基准与防重放校验：核对 `requestDetails` 中的 `requestHash` 或 `nonce` 是否与服务端预期值匹配；确认 `appRecognitionVerdict` 为 `PLAY_RECOGNIZED`（证明签名证书受 Google Play 识别且二进制文件未被篡改）；确认 `appLicensingVerdict` 为 `LICENSED`（证明应用从 Google Play 安装或更新）。
  3. 随后评估设备可信层级与运行时威胁信号：通过 `deviceIntegrity` 与 `deviceAttributes` 区分 `MEETS_STRONG_INTEGRITY`、`MEETS_DEVICE_INTEGRITY` 与 `MEETS_BASIC_INTEGRITY`；通过 `appAccessRiskVerdict` 实时判断设备上是否存在正在运行的、可能截取屏幕、显示叠加层或借助无障碍权限控制设备的其他应用；通过 `playProtectVerdict` 核查 Play 保护机制是否开启及是否检出已知危险应用；结合 `recentDeviceActivity` 排查过去一小时内请求异常大量令牌的自动化滥用设备，并利用 `deviceRecall`（Beta 版，支持 3 个自定义布尔标志或最多 8 个状态标签及 `writeDates`）识别即使卸载重装或重置设备后仍重复作恶的标记设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后端分层策略处置与高风险会话查验阻断

* **行为序列与强迫交互**：
  1. 应用后端不返回简单的“允许/拒绝”二元结果，而是依据整体反滥用策略输出一系列分层响应（例如“允许”“允许但有限制”“CAPTCHA 完成后允许但有限制”与“拒绝”），大幅提高攻击者逆向复制难度。
  2. 当访问高价值或敏感功能的流量被标记为存在风险时，应用先进行查验而非直接放行：例如一旦 `appAccessRiskVerdict` 表明存在可截屏或无障碍控屏的应用正在运行，应用会阻断敏感操作并要求用户先停用或卸载该风险应用，然后再允许继续使用受保护功能；若基准校验失败或遇到错误码，则通过应用内 Play 修复对话框及退避重试策略向用户提供可执行指引。
  3. 对于不支持 Play Integrity API 的设备或需要更完整的欺诈管理场景，开发者可叠加移动版 reCAPTCHA Enterprise（Android SDK）综合评估欺诈风险评分，并预先针对服务中断或平台密钥被撤销制定后端降级处置方案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Play Integrity API 概览 - Android Developers](https://developer.android.com/google/play/integrity/overview?hl=zh-cn)
  * [Play Integrity API 文档 - Android Developers](https://developer.android.com/google/play/integrity?hl=zh-cn)
  * [演示 Play Integrity API - Android Developers](https://developer.android.com/google/play/integrity/demo?hl=zh-cn)
