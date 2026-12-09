# [事件] 假GitHub Issue安全漏洞通知与遮蔽式reCAPTCHA ClickFix投毒

* **攻击类型**：ClickFix 社会工程学命令诱导（滥用 GitHub 官方通知邮件机制绕过网关，结合开源 `reCAPTCHA Phish` 假人机验证页与 Run 对话框尾部文本遮蔽投递 Lumma Stealer）
* **活跃时间与地区**：2024 年 9 月 18 日由 Proofpoint 首次发现（开源工具 `reCAPTCHA Phish` 发布仅数日即被大规模投入实战；同期整体 ClickFix 活动于 2024 年 9 月达到观测高峰） · 全球范围波及至少 300 家组织（覆盖大量公开 GitHub 代码仓库的维护者、Issue 发起人及项目协作者）
* **涉事软件与样本**：
  * **滥用平台与工具包**：GitHub Issue/评论邮件通知系统、开源演示工具 `reCAPTCHA Phish`
  * **仿冒与载荷 URL**：`github-scanner[.]com`、`hxxps://github-scanner[.]com/l6E.exe`
  * **恶意家族**：Lumma Stealer（通过 PowerShell 下载并安装）
  * **Lumma Stealer C2 基础设施**：`eemmbryequo[.]shop`、`reggwardssdqw[.]shop`、`relaxatinownio[.]shop`、`tesecuuweqo[.]shop`、`tendencctywop[.]shop`、`licenseodqwmqn[.]shop`、`keennylrwmqlw[.]shop`、`hxxps://steamcommunity[.]com/profiles/76561199724331900`
  * **披露样本 SHA-256**：
    * `d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`
    * `d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用 GitHub 仓库 Issue/评论机制触发官方安全警告邮件

* **行为序列与强迫交互**：
  1. 攻击者在大量公开 GitHub 代码仓库中批量创建或评论带有“安全漏洞”主题的 Issue。
  2. 只要仓库所有者、Issue 创建者或相关协作者开启了 GitHub 邮件通知，就会收到由 GitHub 官方系统发出的真实通知邮件，邮件正文中直接嵌入攻击者编写的评论或 Issue 内容，从而天然绕过常规邮件网关的发件人信誉与反钓鱼校验。
  3. 通知内容仿冒来自 GitHub 的官方安全告警，催促开发者点击其中的链接前往处理或查看漏洞修复详情。
* **真实诱骗原话 / 界面文案**：

> **【通知主题与链接诱饵】**
> * `"Security Vulnerability"`（安全漏洞）
>
> **【原文转述话术】**
> * 邮件内嵌入的通知内容仿冒 GitHub 官方发出的安全警告，声称目标仓库存在安全漏洞问题，并附带指向仿冒 GitHub 安全扫描站点（`github-scanner[.]com`）的核查/修复链接。

#### 阶段 2：落入高仿 GitHub 安全页面与假 reCAPTCHA 人机验证

* **行为序列与强迫交互**：
  1. 开发者点击官方通知邮件中的链接后，被跳转至高仿 GitHub 视觉风格的钓鱼落地页（`github-scanner[.]com`）。
  2. 落地页部署了基于开源工具 `reCAPTCHA Phish` 改造的 ClickFix 社交工程模块，以访问前需完成 `"Verify You Are Human"` 人机校验为由，要求用户点击验证交互并按页面列出的“验证步骤”操作。
* **真实诱骗原话 / 界面文案**：

> **【假人机验证主题文案】**
> * `"Verify You Are Human"`（验证您是人类）
>
> **【原文转述话术】**
> * 仿冒 GitHub 站点弹出类似 reCAPTCHA 的验证提示，要求访客按照页面展示的“verification steps”（验证步骤）完成人工校验，以继续查看安全警告信息。

#### 阶段 3：剪贴板尾部伪装文本遮蔽 Win+R 窄框执行恶意 PowerShell

* **行为序列与强迫交互**：
  1. 用户按页面引导触发复制操作后，网页脚本自动将一段包含恶意 PowerShell 下载指令的命令写入系统剪贴板。
  2. 为防止开发者在系统运行框（`Win + R`）粘贴时察觉异常，攻击者在复制命令的末尾特意拼接了长段虚假的 reCAPTCHA 验证提示文本；由于 Run 对话框可见宽度有限，粘贴后界面上仅呈现末尾的假验证消息，前端真正的 PowerShell 下载指令被挤出可视区域之外。
  3. 受害者按步骤打开 Run 对话框并粘贴回车执行后，后台 PowerShell 静默运行并从 `hxxps://github-scanner[.]com/l6E.exe` 拉取可执行载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 落地页在复制进剪贴板的命令末尾附加了伪造的 reCAPTCHA 验证状态文本，使目标用户在运行框中粘贴时只能看到人机验证确认提示而无法直接看到前端的恶意命令。

#### 阶段 4：Lumma Stealer 落地窃密与多域名/Steam 主页 C2 回连

* **行为序列与强迫交互**：
  1. PowerShell 成功下载并启动 `l6E.exe` 后，在受害者终端完成 **Lumma Stealer** 的安装与运行。
  2. 窃密木马采集开发者终端上的浏览器凭据、敏感会话及各类高价值资产信息，随后向 `.shop` 批量注册的 C2 域名或托管在 Steam 社区个人主页（`steamcommunity[.]com/profiles/76561199724331900`）的中继配置回传窃密数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合法平台通知机制借壳投递**：攻击者不直接群发携带恶意附件或链接的钓鱼邮件，而是利用 GitHub 官方通知管道自动代发含钓鱼外链的 Issue 评论通知，使邮件通过 SPF/DKIM/DMARC 校验并降低安全意识用户的防备心。
* **`reCAPTCHA Phish` 开源工具武器化与视觉遮蔽**：研究指出该工具于 2024 年 9 月中旬由安全研究员在 GitHub 公开用于教学演示，数日内即被威胁团伙复用。其核心对抗点在于利用 Windows Run 对话框单行窄输入框的展示截断特性，在 PowerShell 命令尾部追加可读的假 reCAPTCHA 验证字串，从视觉上隐藏前置命令主体。
* **C2 隐蔽与快速轮换**：载荷通过单一仿冒域 `github-scanner[.]com` 分发后，Lumma Stealer 同时配置多组随机拼写风格的 `.shop` C2 域名与合法游戏社区 Steam 个人资料页作为 C2 解析/回连节点，提升网络侧封堵难度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security Brief: ClickFix Social Engineering Technique Floods Threat Landscape - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
