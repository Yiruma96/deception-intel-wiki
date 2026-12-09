# [APT] APT28 Operation RoundPress邮箱XSS强制登出重现登录框窃取凭证

* **攻击类型**：凭据钓鱼（Credential Phishing） · 网页邮箱跨站脚本（XSS）强制登出与隐藏表单凭据窃取
* **活跃时间与地区**：2023 年 9 月（Roundcube 初期攻击）至 2024 年 5 月–12 月（扩展至多款网页邮箱；ESET 于 2025 年 5 月 15 日公开披露） · 主要针对东欧（乌克兰、保加利亚、罗马尼亚）政军与国防工业，并波及希腊、塞尔维亚、喀麦隆、厄瓜多尔与塞浦路斯 · 报告披露 2024 年 5 月至 12 月间跨 8 国至少 15 起政军、国防、外交、民航及科研机构定向目标事件
* **涉事软件与样本**：
  * **攻击归因与关联组织**：Sednit（即 APT28 / Fancy Bear / Forest Blizzard / Sofacy）
  * **受利用网页邮箱系统与漏洞**：Roundcube（`CVE-2020-35730`、`CVE-2023-43770`）、MDaemon Email Server（零日漏洞 `CVE-2024-11182`，2024 年 11 月 14 日于 24.5.1 版修复）、Zimbra（`CVE-2024-27443` / `ZBUG-3730`）、Horde Webmail
  * **恶意载荷家族**：`SpyPress.HORDE`、`SpyPress.MDAEMON`、`SpyPress.ROUNDCUBE`、`SpyPress.ZIMBRA`（ESET 检出名：`JS/Agent.RSO`、`JS/Exploit.Agent.NSH`、`HTML/Phishing.Agent.GNZ`、`JS/Agent.SJU`、`HTML/Phishing.Gen`、`JS/Agent.RSP`、`JS/Agent.RSN`、`JS/Agent.RTD`、`JS/Agent.RWO`、`JS/Exploit.Agent.NSG`）
  * **涉案发件人与关联域名**：`katecohen1984@portugalmail[.]pt`、`kyivinfo24@ukr[.]net`、`office@terembg[.]com`、`global-world-news[.]net`、`ceriossl[.]info`
  * **C2 服务器与转发邮箱**：`185.225.69[.]223`（`sqj[.]fr`）、`193.29.104[.]152`（`tgh24[.]xyz`、`tuo[.]world`）、`45.137.222[.]24`（`lsjb[.]digital`）、`91.237.124[.]164`（`jiaw[.]shop`）、`185.195.237[.]106`（`hfuu[.]de`）、`91.237.124[.]153`（`raxia[.]top`）、`146.70.125[.]79`（`rnl[.]world`）、`89.44.9[.]74`（`hijx[.]xyz`）、`111.90.151[.]167`（`ikses[.]net`）；邮件转发目标：`srezoska@skiff[.]com`
  * **样本 SHA-1 哈希（原文披露）**：`41FE2EFB38E0C7DD10E6009A68BD26687D6DBF4C`（SpyPress.ZIMBRA）、`60D592765B0F4E08078D42B2F3DE4F5767F88773`（CVE-2023-43770 利用邮件）、`1078C587FE2B246D618AF74D157F941078477579`（SpyPress.ROUNDCUBE）、`8EBBBC9EB54E216EFFB437A28B9F2C7C9DA3A0FA`（CVE-2024-11182 利用样本）、`F95F26F1C097D4CA38304ECC692DBAC7424A5E8D`（SpyPress.MDAEMON）、`2664593E2F5DCFDA9AAA1A2DF7C4CE7EEB1EDBB6`（Horde 利用样本）、`B6C340549700470C651031865C2772D3A4C81310`（SpyPress.HORDE）、`65A8D221B9ECED76B9C17A3E1992DF9B085CECD7`、`6EF845938F064DE39F4BF6450119A0CDBB61378C`、`8E6C07F38EF920B5154FD081BA252B9295E8184D`、`AD3C590D1C0963D62702445E8108DB025EEBEC70`、`EBF794E421BE60C9532091EB432C1977517D1BE5`、`F81DE9584F0BF3E55C6CF1B465F00B2671DAA230`、`A5948E1E45D50A8DB063D7DFA5B6F6E249F61652`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：时政新闻鱼叉邮件投递

* **行为序列与强迫交互**：
  1. 攻击者预先摸清目标政军、国防或外交机构所使用的网页邮箱系统类型（Roundcube、MDaemon、Zimbra 或 Horde），并构造与当地时政、安全热点高度贴合的鱼叉邮件以绕过垃圾邮件过滤并提高打开率。
  2. 在邮件 HTML 正文或日历邀请头中隐藏跨站脚本（XSS）触发结构，同时正文呈现摘自当地主流新闻媒体的正常图文与外部新闻链接，使收件人在视觉上难以察觉异常。
  3. **真实案例 1（2024 年 9 月 11 日，乌克兰目标）**：发件人 `kyivinfo24@ukr[.]net` 向乌克兰目标投递乌克兰语新闻主题邮件，正文附带乌克兰知名媒体 *Kyiv Post* 的文章摘录与链接。
  4. **真实案例 2（2024 年 11 月 8 日，保加利亚目标）**：发件人 `office@terembg[.]com` 向保加利亚国防相关目标投递保加利亚语时政邮件，正文附带合法媒体 *News.bg* 的文章摘录与链接。
* **真实诱骗原话 / 界面文案**：

> **【乌克兰目标鱼叉邮件标题】**
> * `"СБУ схопила банкіра, який працював на ворожу воєнну розвідку в Харкові"`（乌克兰安全局在哈尔科夫逮捕一名为敌方军事情报部门工作的银行家）
>
> **【保加利亚目标鱼叉邮件标题】**
> * `"Путин се стреми Тръмп да приеме руските условия вдвустранните отношения"`（普京寻求特朗普接受俄方在双边关系中的条件）

![阶段 1 实景（报告原图）：ESET 披露的 2024 年 Operation RoundPress 受害国家与行业分布图](../../assets/report_screenshots/p2_cred/www-welivesecurity-com-67373cd593_c1d0321e.png)

#### 阶段 2：阅读邮件触发漏洞并在邮箱上下文执行脚本

* **行为序列与强迫交互**：
  1. 受害者在存在未修补漏洞的网页邮箱客户端中点击打开上述“新闻邮件”或日历邀请。
  2. 浏览器渲染邮件 HTML 时触发对应网页邮箱的 XSS 漏洞（Roundcube 超链接文本未过滤标签、MDaemon HTML 解析器标签闭合异常、Zimbra 日历 `X-Zimbra-Calendar-Intended-For` 头部未净化等），无需额外点击附件或跳转外链，直接将 `SpyPress` 系列脚本注入当前邮箱页面上下文运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默表单自动填充诱捕与强制登出重现登录框

* **行为序列与强迫交互**：
  1. **静默密码管理器诱捕**：所有 `SpyPress` 变种均在当前页面动态插入与官方登录框字段名完全一致的透明隐藏输入框（宽度与不透明度设为 0%），诱导浏览器自动填充机制或密码管理器在用户无感知的情况下填入账号与密码，一旦输入框触发变更失焦事件即回传。
  2. **强制登出重现登录框**：针对 Roundcube 平台，部分 `SpyPress.ROUNDCUBE` 样本进一步在页面内插入隐藏的退出请求框，读取当前会话令牌并静默执行登出操作。受害者原本正在阅读邮件，网页邮箱突然自动注销并退回登录界面（或呈现出伪造的重新登录页）。
  3. 受害者误以为登录会话意外过期或超时，遂在重新出现的登录框内手动再次输入用户名与密码并点击提交，绑定的事件回调随即拦截明文凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意脚本通过静默注销用户当前网页邮箱会话或展示伪造登录页面，迫使受害者误以为需要重新认证并再次输入账密（原文：`"logs the victim out, forcing them to reenter their credentials"` / `"logging them out of their webmail account and displaying a fake login page"`）。

#### 阶段 4：邮箱全量窃密与持久化绕过

* **行为序列与强迫交互**：
  1. 捕获到的用户账密经 Base64 编码并通过 HTTPS POST 请求外传至硬编码的 C2 服务器。
  2. 脚本利用受害者当前已认证的网页邮箱会话接口，自动遍历并导出通讯录联系人、登录历史记录、系统版本/插件配置信息以及各邮件文件夹中的邮件原文（为降低网络异常特征，部分变种设置单轮最多外传 150 封或每个文件夹前 80 封并按 2 小时/4 小时周期轮询）。
  3. **2FA 密钥窃取与应用专用密码生成（MDaemon）**：`SpyPress.MDAEMON` 利用截取到的密码访问账号安全设置接口，窃取双因素认证密钥（等价于配置验证器所需的二维码），同时无须二次验证即可申请生成新的应用专用密码（App Password），使攻击者此后即便用户修改主密码或更换 2FA 仍可直接通过邮件客户端持续访问邮箱。
  4. **持久化邮件转发规则（Roundcube）**：部分 `SpyPress.ROUNDCUBE` 样本在邮箱后台自动创建 Sieve 转发规则，将此后所有收件自动抄送一份至攻击者控制的加密邮箱（如 `srezoska@skiff[.]com`），从而在受害者关闭邮件页面、脚本停止运行后仍能长期截获邮件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页邮箱 XSS 触发点分布**：
  * **Roundcube**：利用 `rcube_string_replacer.php` 对超链接外层方括号显示文本校验不严的缺陷，在邮件正文嵌入脚本标签实现同源执行。
  * **MDaemon**：利用 HTML 解析器处理 `p` 元素 `title` 属性内特殊闭合标签时的解析歧义，绕过过滤并渲染后续图片元素的错误处理属性以执行解码后的脚本。
  * **Zimbra**：利用 `ZmInviteMsgView.js` 未对邮件头 `X-Zimbra-Calendar-Intended-For` 对应属性进行净化的问题，结合日历邀请正文中 `display:none` 隐藏容器携带的 Base64 编码脚本完成加载。
  * **Horde**：尝试通过图片错误事件触发外层窗口求值，但因 Horde 1.0 起已过滤相关事件属性而未生效。
* **多平台凭据字段对齐与混淆策略**：
  * 各 `SpyPress` 变种共享混淆框架，样本间函数与变量名随机化，C2 与接口 URL 均存放于加密字符串列表中按需解密。
  * 隐藏输入表单字段名精确匹配目标邮箱原生命名以触发密码管理器自动填充：`SpyPress.HORDE` 使用 `horde_user` / `horde_pass`，`SpyPress.MDAEMON` 使用 `User` / `Password`，`SpyPress.ROUNDCUBE` 使用 `_user` / `_pass`，`SpyPress.ZIMBRA` 使用 `username` / `password`。
* **会话劫持与数据外传通道特征**：
  * 强制登出依赖从 Roundcube 全局变量 `rcmail.env.request_token` 读取防跨站令牌并携带于退出请求中，同时利用 `rcmail.env.mailboxes` 与请求头 `X-Roundcube-Request` 遍历邮箱。
  * MDaemon 与 Zimbra 分别调用 `WorldClient.dll` 安全设置接口及 `/service/soap/SearchRequest` SOAP 接口采集联系人、登录历史与邮件正文。
  * 外传通道统一采用浏览器上下文发起的 HTTPS POST 请求，载荷以 Base64 封装，使用固定前缀标识数据类型（如凭据 `px`、强制登出捕获凭据 `pax-fish`、登录历史 `ab`、2FA 密钥 `2fa`、应用密码 `create-app` 及邮件 `mail-<文件夹>-<ID>`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Operation RoundPress Webmail Espionage](https://www.welivesecurity.com/en/eset-research/operation-roundpress)
