# [事件] 邮件HTML附件伪造企业加密语音信箱声波播放器全页超链接诱输M365密码

* **攻击类型**：邮件 HTML 附件钓鱼 / 假冒企业加密语音门户与凭据窃取（Spearphishing Attachment / Credential Phishing）
* **活跃时间与地区**：2026 年 7 月至 11 月（诱饵页面标注投递日期 `7/6/2026`，Barracuda 于 2026 年 11 月 20 日更新、11 月 23 日披露） · 面向企业邮箱用户的跨区域攻击波次（原文未披露具体受害规模或损失金额）
* **涉事软件与样本**：伪装品牌 `LUMEN`（界面标注 `LUMEN ENTERPRISE SECURE COMMUNICATIONS` / `LUMEN VOICE SECURE`）；载体为纯 HTML/CSS 电子邮件附件（无 JavaScript、Base64 载荷、HTML Smuggling 或混淆代码）；涉诈外跳地址 `hxxps://_Ubteam_[.]coachjosuecosta[.]com/...`；原文未披露附件哈希，无本地归档样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规业务语气邮件投递与诱导打开 HTML 附件

* **行为序列与强迫交互**：
  1. 攻击者向目标企业收件人发送伪装为“安全语音信箱通知（fake secure-voicemail notification）”的钓鱼邮件，并随信附带一个 `.html` 格式附件。
  2. 邮件刻意回避常见钓鱼活动制造紧迫感的催促语言，转而采用类似密码重置或发票之外的“常规业务工作流”口吻，强调安全投递、加密语音留言与已认证通信，仅引导收件人执行唯一动作：打开随附的 HTML 文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 邮件正文围绕常规业务流程展开，避免使用典型钓鱼邮件的紧迫语气，通过提及“安全投递（secure delivery）”、“加密语音邮件（encrypted voicemail）”与“已认证通信（authenticated communication）”建立信任，诱导收件人打开随附的 HTML 附件。

#### 阶段 2：本地打开 HTML 附件并呈现高仿加密语音播放器界面

* **行为序列与强迫交互**：
  1. 受害者在本地打开 `.html` 附件后，页面仅利用 HTML 与 CSS 渲染出高度逼真的企业级加密语音信箱门户界面，顶部横幅标注 `LUMEN ENTERPRISE SECURE COMMUNICATIONS` 与绿色状态指示 `VERIFIED SESSION`。
  2. 页面左侧栏展示伪造的语音留言元数据卡片，包括投递日期（`DELIVERED 7/6/2026`）、录音时长（`DURATION 00:46`）、安全状态（`SECURITY Authenticated`）与密级标识（`CLASSIFICATION Confidential`）。
  3. 页面右侧主体顶部陈列 `SECURE MESSAGE`、`VERIFIED DELIVERY` 与 `AES-256 ENCRYPTION` 三枚认证徽章，中央放置带发光圆环的播放按钮与黄色音频声波图（waveform graphics），底部则通过 `Encrypted`、`Verified`、`Protected` 三张图标卡片强化可信外观，诱导受害者点击收听录音。
* **真实诱骗原话 / 界面文案**：

> **【假冒 LUMEN 加密语音门户界面文案】**
> * `"LUMEN ENTERPRISE SECURE COMMUNICATIONS"`（LUMEN 企业安全通信）
> * `"VERIFIED SESSION"`（已验证会话）
> * `"LUMEN VOICE SECURE — DELIVERED 7/6/2026 | DURATION 00:46 | SECURITY: Authenticated | CLASSIFICATION: Confidential"`（LUMEN 安全语音 — 投递时间 7/6/2026 | 时长 00:46 | 安全性：已认证 | 密级：机密）
> * `"SECURE MESSAGE"` / `"VERIFIED DELIVERY"` / `"AES-256 ENCRYPTION"`（安全消息 / 已验证投递 / AES-256 加密）
> * `"Your Secure Audio Message Is Ready"`（您的安全音频消息已就绪）
> * `"Your private voice communication has been securely delivered using enterprise-grade encryption and authenticated delivery."`（您的私人语音通信已使用企业级加密和已认证投递方式安全送达。）
> * `"PLAY SECURE RECORDING"`（播放安全录音）
> * `"Encrypted: AES-256 protected communication."` / `"Verified: Authenticated sender identity."` / `"Protected: Enterprise secure delivery."`（已加密：AES-256 保护的通信 / 已验证：已认证的发件人身份 / 受保护：企业级安全投递）

![阶段 2 实景（报告原图）：伪造 LUMEN 企业加密语音信箱 HTML 页面与声波播放器界面](../../assets/report_screenshots/p2_cred/blog-barracuda-com-c3fd597c1c_fe287212.png)

#### 阶段 3：全页单超链接捕获任意点击并重定向至外部服务器

* **行为序列与强迫交互**：
  1. 攻击者并未为播放按钮单独绑定跳转链接，而是使用一个 `<a class="page-link">` 超链接标签将整个页面的 `<div class="container">` 容器完全包裹。
  2. 界面上呈现的播放按键、录音插图、安全徽章与元数据卡片均为纯视觉装饰元素；无论受害者点击播放按钮、声波插图、信息框还是页面上的任意空白区域，均会触发同一隐藏外链。
  3. 点击动作立即将受害者浏览器从本地 `.html` 附件重定向至攻击者控制的外部域名（如 `hxxps://_Ubteam_[.]coachjosuecosta[.]com/...`）。
* **真实诱骗原话 / 界面文案**：原文未披露重定向跳转过程本身的额外界面文案。

#### 阶段 4：跳转外部身份验证页与后续凭据窃取风险（含实测边界说明）

* **行为序列与强迫交互**：
  1. 根据 Barracuda 对该攻击链的还原，外部跳转页面旨在加载“身份验证页面（identity verification page）”，提示受害者输入账户凭据以完成身份核验。
  2. **实测观测边界**：Barracuda 研究人员在测试该跳转流程时，当时并未观察到后续凭据收割页面（亦未映射 MITRE ATT&CK 的 Credential Access 技术）；但从基础设施配置与活动架构判断，该攻击链随时可切换用于投递凭据窃取页面或其他恶意内容，一旦受害者输入凭据，攻击者即可未授权访问企业邮箱与内部资源。
* **真实诱骗原话 / 界面文案**：原文未披露外部跳转后登录框的具体界面文案（研究人员实测期间未观测到后续凭据收割页面）。

---

### 真实样本静态逆向与代码对抗特征

* **全页包裹单一外跳超链接结构**：攻击者放弃将超链接绑定到特定按钮的传统写法，直接以单一 `<a class="page-link">` 包裹整页主容器 `<div class="container">`，使页面任意坐标的点击均等效于触发跳转：
```html
<a class="page-link"
href="hxxps://_Ubteam_[.]coachjosuecosta[.]com/...">
<div class="container">
...
</div>
</a>
```
* **无脚本纯静态对抗特征**：经 Barracuda 静态分析，该 HTML 附件不含任何 JavaScript 脚本、Base64 编码数据、HTML Smuggling 载荷释放逻辑、命令执行代码、代码混淆或动态载荷生成机制；完全依靠静态 HTML/CSS 视觉伪装与全页超链接交互陷阱完成引流，规避依赖脚本行为或混淆特征的静态邮件/端侧检测规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Barracuda Networks: HTML Voicemail Phishing Scam Any Click Is a Trap](https://blog.barracuda.com/2026/11/23/html-voicemail-phishing-trap)
