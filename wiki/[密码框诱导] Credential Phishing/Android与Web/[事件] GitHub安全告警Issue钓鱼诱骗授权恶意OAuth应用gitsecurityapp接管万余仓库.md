# [事件] GitHub安全告警Issue钓鱼诱骗授权恶意OAuth应用gitsecurityapp接管万余仓库

* **攻击类型**：密码框诱导 / 恶意 OAuth 应用授权钓鱼（批量创建伪造 GitHub 官方安全告警 Issue 诱导开发者在 GitHub 真实授权页批准高危 OAuth 权限并回调窃取访问令牌）
* **活跃时间与地区**：2025-03-16（美东时间 06:52 AM 启动，当日 02:36 PM 披露时仍持续活跃并伴随 GitHub 平台拦截处置） · 面向全球 GitHub 开发者与开源/私有代码仓库 · 约 12,000 个 GitHub 仓库被自动化批量投递相同文本的钓鱼 Issue（受影响数量随平台清理实时波动）
* **涉事软件与样本**：滥用平台为 GitHub Issues 与 GitHub OAuth 授权机制；恶意 OAuth 应用名称为 `gitsecurityapp`；OAuth 授权回调（Callback）基础设施托管于 `onrender.com`（Render）多个网页；钓鱼告警中虚构的异常登录源为冰岛雷克雅未克（Reykjavik, Iceland）与 IP 地址 `53.253.117.8`；请求的高危 OAuth 权限作用域（Scopes）包括 `repo`、`user`、`read:org`、`read:discussion`、`write:discussion`、`gist`、`delete_repo`、`workflows`、`workflow`、`write:workflow`、`read:workflow`、`update:workflow`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（向近 1.2 万个 GitHub 仓库批量投递统一模板安全告警 Issue）

* **行为序列与强迫交互**：
  1. 2025 年 3 月 16 日美东时间早晨 6:52 起，攻击者发起自动化大规模活动（由安全研究员 Luc4m 率先发现），向接近 12,000 个 GitHub 仓库批量创建内容完全一致的公开 Issue。
  2. 该钓鱼 Issue 借用 GitHub 平台通知机制触发仓库维护者与开发者的邮件及站内提醒，伪装成来自 GitHub 的账户异常登录安全警告，声称检测到来自陌生设备或地理位置的登录尝试（统一标注为冰岛雷克雅未克与 IP `53.253.117.8`）。
  3. 随着攻击持续与 GitHub 安全团队介入处置，受影响仓库的现存告警数量在披露当日呈现动态波动。
* **真实诱骗原话 / 界面文案**：

> **【GitHub 钓鱼 Issue 逐字标题与正文原话】**
> * `"Security Alert: Unusual Access Attempt We have detected a login attempt on your GitHub account that appears to be from a new location or device"`（安全警报：异常访问尝试 我们检测到您的 GitHub 账户存在疑似来自新位置或新设备的登录尝试）
>
> **【原文转述话术（钓鱼 Issue 内包含的伪造源信息与紧急处置指引）】**
> * 所有钓鱼 Issue 均包含完全相同的告警细节，警告用户其账户在冰岛雷克雅未克（Reykjavik, Iceland）及 IP `53.253.117.8` 处存在异常活动，声称账户已被入侵，并催促受害者立即点击文中提供的操作链接，以“更新密码、检查并管理活跃会话（active sessions）以及启用双因素认证（2FA）”。

#### 阶段 2：诱导跳转（将全部“安全处置”超链接导向 GitHub 官方 OAuth 授权页面）

* **行为序列与强迫交互**：
  1. 受害开发者在恐慌心理驱使下点击钓鱼 Issue 中看似用于“修改密码”、“管理会话”或“开启 2FA”的任意操作链接。
  2. 所有操作链接均未跳转至真正的密码重置或安全设置页，而是全部指向托管在 GitHub 官方域名下的恶意 OAuth 应用 `gitsecurityapp` 授权请求页面（URL 中携带指向 Render 平台 `onrender.com` 的回调地址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除 Issue 引导链接外的额外过渡页文字。

#### 阶段 3：端内强迫交互与权限授权（诱导在官方授权页批准 `gitsecurityapp` 全部高危 Scopes）

* **行为序列与强迫交互**：
  1. 页面展示 GitHub 官方 OAuth 授权确认界面，要求开发者登录 GitHub 账户（若尚未登录）并点击授权批准 `gitsecurityapp` 访问其账户。
  2. 该恶意 OAuth 应用一次性申请了覆盖代码库、组织信息、讨论区、代码片段与自动化流水线的全量高危权限作用域（Scopes）：
     * `repo`：授予对所有公开与私有仓库的完全访问权；
     * `user`：读写用户个人资料的权限；
     * `read:org`：读取组织成员资格、组织项目与团队成员信息；
     * `read:discussion`、`write:discussion`：读写 GitHub Discussions 讨论区；
     * `gist`：访问 GitHub Gists；
     * `delete_repo`：删除代码仓库的权限；
     * `workflows`、`workflow`、`write:workflow`、`read:workflow`、`update:workflow`：全面控制 GitHub Actions 工作流。
* **真实诱骗原话 / 界面文案**：原文未披露授权确认页除应用名称 `gitsecurityapp` 与上述权限作用域标识符外的具体页面提示语。

#### 阶段 4：令牌回调窃取与账户/代码库接管

* **行为序列与强迫交互**：
  1. 一旦开发者在 GitHub 授权页面完成登录并点击批准 `gitsecurityapp`，GitHub 即会生成具备上述全部高危权限的 OAuth 访问令牌（Access Token），并将其发送回攻击者预先配置的回调地址——即部署在 `onrender.com`（Render）上的多个恶意接收页面。
  2. 攻击者截获 OAuth 访问令牌后，即可绕过常规密码登录界面直接通过 GitHub API 完全控制受害者账户及关联代码仓库（包括读写公私有代码、修改 GitHub Actions 工作流、创建或访问私有 Gist 及删除仓库）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BleepingComputer: Fake 'Security Alert' Issues on GitHub Use OAuth App to Hijack Accounts](https://www.bleepingcomputer.com/news/security/fake-security-alert-issues-on-github-use-oauth-app-to-hijack-accounts)
