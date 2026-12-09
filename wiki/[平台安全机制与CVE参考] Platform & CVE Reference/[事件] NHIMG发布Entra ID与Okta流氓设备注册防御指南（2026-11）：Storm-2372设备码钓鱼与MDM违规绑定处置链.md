# [事件] NHIMG发布Entra ID与Okta流氓设备注册防御指南（2026-11）：Storm-2372设备码钓鱼与MDM违规绑定处置链

* **攻击类型**：云身份平台流氓设备注册与持久化权限建立（设备码钓鱼 / 休眠账户自助注册、绕过 MFA 与设备合规信任边界、主刷新令牌 PRT 持久化接管）
* **活跃时间与地区**：指南发布于 **2026 年 11 月 8 日**（引用 Microsoft 2025 年 2 月公开的 `Storm-2372` 战役及 `APT29`、`Scattered Spider` 历史作案模式）；波及全球企业 Microsoft Entra ID（含 Intune / MDM for Microsoft 365）与 Okta Identity Engine 生态，覆盖 Windows、macOS、iOS 与 Android BYOD 及企业托管终端。
* **涉事软件与样本**：
  * **受影响身份与设备管理组件**：Microsoft Entra ID 设备注册服务（Device Registration Service, DRS）、`Microsoft Authentication Broker` 客户端 ID、Microsoft Intune / MDM for Microsoft 365、Okta Identity Engine 与 `Okta Verify`（含 FastPass）。
  * **关联威胁组织**：`Storm-2372`（设备码钓鱼后绑定受控设备获取 PRT）、`APT29`（针对休眠账户仅凭密码自助绑定 MFA 设备）、`Scattered Spider`。
  * **关键滥用默认配置与凭据产物**：Entra ID 默认允许全员加入设备（`All`）、启用 Intune/MDM 时强制允许全员注册 BYOD 设备（`All`）、默认单用户设备配额 `50` 台（上限 `100` 台；Intune 注册限制可选 `1–15` 台）、默认不强制注册 MFA（`No`）；滥用产物为主刷新令牌（Primary Refresh Token, PRT）及新的 `Okta Verify` 认证因子绑定。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始凭据/令牌窃取与设备码授权触发

* **行为序列与强迫交互**：
  1. **`Storm-2372` 设备码路径**：威胁组织在一天内转向以 `Microsoft Authentication Broker` 客户端 ID 发起设备码（Device Code）请求，待目标用户在合法身份验证流程中完成授权后，获取带有身份与 MFA 声明的短期刷新令牌（Refresh Token）。
  2. **自助注册 / 休眠账户路径**：在 Okta 及部分默认允许自助注册的 MFA 平台中，攻击者利用“首次绑定认证器仅需密码”的宽松流程，针对新员工或长期无登录记录的休眠账户发起非授权注册（对应 `APT29` 等组织常用手法）。
* **真实诱骗原话 / 界面文案**：原文聚焦于令牌获权后的设备注册持久化与身份工程防御，明确指出前置设备码钓鱼诱骗细节另见专题指南（`"The initial phishing technique that usually precedes this is covered in the Device Code Phishing Guide, and this page does not repeat it"`），故未收录本阶段诱骗话术。

#### 阶段 2：利用默认宽松策略完成流氓设备绑定（Entra ID / MDM / Okta Verify）

* **行为序列与强迫交互**：
  1. **换取 DRS 令牌并注册受控设备**：`Storm-2372` 利用窃得的刷新令牌向 `Device Registration Service` 申请访问令牌，将攻击者控制的终端直接登记为企业 Entra ID 目录中的“Entra registered”或“Entra joined”设备。
  2. **租户默认配置与策略冲突掩护**：在默认未收紧的 Entra ID 租户中，任何普通用户最多可注册 `50` 台设备（且启用 Intune/MDM 后“允许用户注册设备”会被强制锁定为 `All`）；由于设备码钓鱼所得令牌本身已携带 MFA 声明，仅依赖传统注册 MFA 开关无法阻止绑定，甚至当旧版 MFA 开关与条件访问“Register or join devices”用户动作同时开启时，还会导致条件访问策略无法正确生效。
  3. **Okta 认证器绑定**：若 Okta 未在认证器注册策略中强制要求既有强因子前置核验，攻击者可自行登记新的 `Okta Verify` 设备，或尝试重新激活此前被停用的旧设备对象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术或端内弹窗文案。

#### 阶段 3：获取主刷新令牌（PRT）与绕过设备信任边界持久化驻留

* **行为序列与强迫交互**：
  1. **获取跨密码重置的长期凭证**：在 Entra ID 中注册或加入设备后，设备对象即与攻击者持有的密钥绑定，攻击者可凭新设备身份请求**主刷新令牌（PRT）**，借此对用户有权访问的全部企业应用实现单点登录；该设备级会话与密码独立，即便用户随后重置密码，令牌仍可持续有效。
  2. **绕过合规与已知设备策略**：流氓设备无需真正纳入 MDM 托管或满足设备合规状态，只要企业访问策略将“registered（已注册）”或“known device（已知设备）”作为信任条件或据此免除 MFA，攻击者设备即可直接享受可信终端待遇。
  3. **附加特权风险**：若以 `Microsoft Entra joined` 形式绑定，注册用户默认可进入该设备本地管理员组，并可能通过自助通道读取关联的 BitLocker 恢复密钥；在 Okta 中，新登记的 `Okta Verify` 设备直接成为攻击者掌控的持久化 MFA 因子。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数据访问、横向扩散与错误处置导致的残留复活

* **行为序列与强迫交互**：
  1. **高权限资源收割与衍生滥用**：攻击者持 PRT 或受控 MFA 因子批量访问企业邮箱并收集邮件、访问 SharePoint 文件，或借受信任的注册设备上下文在企业内部发送钓鱼信息，亦可利用高配额上限批量注册设备以耗尽租户设备配额。
  2. **运维处置顺序陷阱（先删设备后撤令牌）**：若响应人员仅将流氓设备视为普通资产异常而直接删除设备对象、未提前执行会话与刷新令牌吊销（如 Microsoft Graph `revokeSignInSessions` 或 Okta 清理用户会话），残留的刷新令牌仍可保持有效并被用于再次访问或重新注册，使处置失败。正确处置顺序须严格执行“取证留存 → 禁用设备 → 吊销会话与重置密码 → 清理异常认证方式 → 排查影响范围 → 删除设备”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rogue Device Registration: Entra ID and Okta Defence - NHIMG](https://nhimg.org/device-registration-abuse-guide)
