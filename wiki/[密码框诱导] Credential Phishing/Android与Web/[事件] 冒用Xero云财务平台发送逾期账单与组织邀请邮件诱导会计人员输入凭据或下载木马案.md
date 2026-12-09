# [事件] 冒用Xero云财务平台发送逾期账单与组织邀请邮件诱导会计人员输入凭据或下载木马案

* **攻击类型**：凭据钓鱼与恶意载荷投递（Credential Phishing & Malware Delivery）· 利用单字符仿冒域名（Typosquatting）或伪造官方发件地址投递假冒 Xero 逾期发票通知，诱导财务人员点击混淆外链下载 JavaScript 木马或在仿冒登录页提交企业财务凭据
* **活跃时间与地区**：2016 年 9 月（MailGuard 披露大规模假发票木马样本时间戳为 `2016-09-12`）及持续活跃威胁 · 澳大利亚、新西兰及其他地区 · 单轮波及数千个企业收件箱（`sent to thousands of inboxes`），早期被 MailGuard 首发检出时有 67 家其他安全厂商未能拦截
* **涉事软件与样本**：
  * **被冒用平台**：Xero 云端会计与财务平台
  * **发件伪装地址**：单字符仿冒域名发件地址 `messaging-service@postxero.com`（冒充 Xero 合法发票发件地址 `messaging-service@post.xero.com`，仅少一个点号 `.`）；另据 Xero 安全博客披露，部分钓鱼邮件会直接伪造显示官方地址 `message-service@post.xero.com` 而实际源自完全不同的发件域
  * **恶意载荷**：零日 JavaScript 恶意软件（`.js` 通用后台木马文件）及仿冒 Xero 登录钓鱼站点
  * **哈希与本地实样**：原文未披露 SHA-256/MD5 哈希，无本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：注册单字符近似域名批量群发伪造 Xero 逾期账单邮件（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者注册与 Xero 官方发票发送地址 `messaging-service@post.xero.com` 仅相差一个点号的近似域名邮箱 `messaging-service@postxero.com`（或在部分变体中直接伪造显示发件地址 `message-service@post.xero.com`），向澳大利亚、新西兰等地区的数千个收件箱大规模群发仿冒 Xero 账单通知邮件。
  2. 攻击者重点瞄准掌握企业薪资发放、开票及银行账户权限的会计师、簿记员与财务专业人员，同时广撒网投递给非 Xero 客户以扩大中招基数。
  3. 邮件整体版式刻意模仿真实 Xero 发票通知邮件，并利用视觉上高度相似的域名与品牌标识欺骗收件人信任；在 MailGuard 首次拦截该波次攻击时，市场上另有 67 家安全厂商漏报。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 邮件告知收件人存在一笔未付逾期发票，可通过点击邮件中的链接进行查看（`tells recipients they have an outstanding invoice that can be viewed by clicking the link`）。

#### 阶段 2：诱导点击伪装为 `xero.com` 的混淆外链（诱导进入与跳转）

* **行为序列与强迫交互**：
  1. 与真实 Xero 发票通常直接随邮件附上 PDF 附件的做法不同，诈骗邮件在正文中诱导收件人点击一个经过混淆处理的外部链接。
  2. 该混淆链接在邮件界面文本上伪装为指向 `xero.com` 官方网页，但实际跳转目标为攻击者控制的恶意站点。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体界面弹窗或逐字按钮文案（仅指出混淆链接表面显示指向 `xero.com` 网页）。

#### 阶段 3：落地恶意站点自动下载 JavaScript 木马或弹出高仿登录页（载荷触发 / 凭据输入）

* **行为序列与强迫交互**：
  1. **恶意木马投递路径（2016 年 9 月大规模战役）**：受害者点击邮件中的混淆链接并跳转至恶意网页后，页面自动向受害者计算机触发下载零日 JavaScript（`.js`）恶意文件。
  2. **凭据窃取路径（Xero 安全公告提及的通用仿冒变体）**：在同类冒充 Xero 发件地址的钓鱼攻击中，攻击者将受害者引导至高仿的虚假 Xero 站点，诱导受害者输入其 Xero 登录邮箱与密码以查阅账单或登录控制台。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露仿冒页面具体提示语；据 Xero 安全提示转述，此类钓鱼邮件与仿冒页面旨在诱骗受害者输入其电子邮箱和密码（`trick you to enter your email and password`）。

#### 阶段 4：后台木马驻留窃密或盗用财务系统账密横向变现（窃密与收割）

* **行为序列与强迫交互**：
  1. 一旦下载的 JavaScript 通用木马在终端运行，其会在系统后台静默安装并长期潜伏（有时数周甚至数月都不会被察觉），在未经用户授权的情况下窃取用户名与密码、敏感银行与财务信息，或对企业财务数据进行修改、复制及删除，并允许攻击者在未来随时远程接入失陷主机。
  2. 若受害者在假冒站点提交了 Xero 账号密码，攻击者即可利用窃取的凭据直接登录 Xero 真实网站，或尝试撞库登录受害者的其他业务与金融系统账户，进一步威胁企业薪资、发票与资金安全。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Xero Central - Security noticeboard](https://central.xero.com/0/article/Security-noticeboard)
  * [MailGuard - Cybercriminals launch fake Xero invoice attack delivering malware](https://www.mailguard.com.au/blog/cybercriminals-launch-wide-scale-fake-xero-invoice-attack-delivering-malware)
