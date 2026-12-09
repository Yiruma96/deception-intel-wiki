# [事件] Tycoon 2FA与EvilProxy反向代理AiTM钓鱼套件规模化绕过传统MFA

* **攻击类型**：密码框诱导 · 基于反向代理型中间人（AiTM）架构的钓鱼即服务（PhaaS）套件实时截获凭据与会话 Cookie 绕过传统 MFA
* **活跃时间与地区**：2022 年起 EvilProxy 现身暗网市场，Okta 追踪的 `O-UNC-035` 行动至少自 2025 年 3 月起持续活跃；`Tycoon2FA` 自 2023 年 8 月起活跃至 2026 年 3 月 4 日遭微软数字犯罪打击部门（DCU）联合欧洲刑警组织（Europol）及行业伙伴查封基础设施 · 全球企业与机构（覆盖金融/保险/银行、科技与 IT 服务、医疗/制药/生物技术、航空/差旅/物流、制造与汽车、零售与消费品、政府、教育与非营利部门） · `Tycoon2FA` 峰值期每月发送数千万封钓鱼邮件，触达全球超过 500,000 家机构；其服务按订阅计费，10 天权限 \$120 美元起、月付 \$350 美元
* **涉事软件与样本**：
  * 钓鱼套件与威胁编号：`Tycoon2FA`（开发者与运营威胁行为体：`Storm-1747`）、`EvilProxy`（Okta 编号：`O-TA-041`，关联行动：`O-UNC-035`）
  * 仿冒品牌与平台：`Microsoft 365`（`OneDrive`、`Outlook`、`SharePoint`、`Azure`）、`Okta`、`Gmail`、`SAP Concur`、`Coupa`、`DocuSign`、`Adobe Acrobat` / `Adobe Sign` / `EchoSign`、`KnowBe4`、在线会议平台
  * 分销与回传通道：Telegram、Signal 兜售及客服支持；`Tycoon2FA` 通过 Telegram Bot 实时回传窃得的账号凭据、会话 Cookie、浏览器及地理位置元数据
  * 诱饵与中转载体：`.svg`、`.pdf`、`.html`、`.docx`、`.eml` 附件及二维码；中转链借用 Cloudflare Workers、Azure Blob Storage、Firebase、Wix、TikTok 与 Google 资源托管跳转
  * 涉事钓鱼与中转域名特征：
    * `Tycoon2FA`：多数托管于 Cloudflare，单条 FQDN 生命周期通常仅 24–72 小时；早期偏好 `.es`、`.ru`，后期转向 `.space`、`.email`、`.solutions`、`.live`、`.today`、`.calendar` 等低门槛通用顶级域及 `.sa[.]com`、`.in[.]net`、`.com[.]de` 等二级域，代表域名包括 `wnrathttb[.]ru`、`ariitdc[.]es`、`efwzxgd[.]es`、`kzagniw[.]es`、`nathacha[.]digital`、`zuyistoo[.]today`、`thorousha[.]ru`、`cricomai[.]sa[.]com`、`vecedoo[.]online`、`vmfuiojitnlb[.]es`
    * `EvilProxy`（`O-UNC-035`）：`expensereport[.]ch`、`sapconcursolutions[.]pl`、`sapconcur[.]sa[.]com`、`laurimarierefling[.]com`、`concurmgt[.]pl`、`concursolutions[.]asia`、`concursecure[.]pl`、`concursystem[.]cv`、`reports[.]sa[.]com`、`concursolution[.]de`、`echosign[.]uk[.]com`、`acrobatsign[.]es`、`adobeacrobat[.]sa[.]com`、`adobesign[.]ceelegal[.]com`、`adobesign[.]pl`、`adobesign[.]us[.]com`、`coupahost[.]pl`、`eumai1-docusign[.]com`、`knowbe4[.]es`、`meeting[.]sa[.]com`、`myapps[.]sa[.]com`、`sharepoint[.]za[.]com`、`saferedirect[.]pages[.]dev` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装办公审批、电子签与安全培训邮件投递）

* **行为序列与强迫交互**：
  1. `Tycoon2FA` 客户通过自建或第三方投递渠道大规模发送钓鱼邮件，重点采用四类载体：内嵌二维码的 PDF 或 DOC/DOCX 附件、内嵌重定向逻辑的 SVG 文件、短文本 HTML 附件，以及看似源自可信云服务的跳转链接；邮件模板高度仿冒 Microsoft 365、Azure、Okta、OneDrive、DocuSign 与 SharePoint，并常劫持已沦陷企业邮箱在既有往来邮件线程中回复投递，以降低收件人戒心。
  2. `EvilProxy`（`O-UNC-035`）同样围绕企业高频协作场景制作诱饵：最高频主题为冒充 SAP Concur 或 Coupa 差旅与费用报销平台，催促员工审批报告或核对报销；其次为冒充 DocuSign、Adobe Acrobat/Sign/EchoSign 发送共享文档与电子签名请求、冒充 Microsoft SharePoint 文档分享、发送在线会议邀请，甚至冒充安全意识培训厂商 KnowBe4（诱导目标误以为是公司官方钓鱼测试而点击）。
  3. 在 `EvilProxy` 投递的初始短链（如 `hxxps://expensereport[.]ch/<coded_string>` 或 `hxxps://sapconcursolutions[.]pl/<coded_string>`）路径末尾，攻击者预先将受害者企业邮箱编码嵌入 URL，使后续链路自动绑定并追踪特定目标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Tycoon2FA` 钓鱼邮件模板涵盖通用通知（如语音信箱提醒、共享文档访问）以及定向业务流程（如人力资源更新、企业内部文档、财务报表）。
> * `EvilProxy`（`O-UNC-035`）诱饵以承诺共享文档或电子签名请求吸引点击，或在仿冒 SAP Concur / Coupa 邮件中提示员工审批报销报告、复核费用明细（泛用域名常包含 `expense`、`expensereport`、`expensesolutions` 或 `meeting` 等字样），以及伪装成 KnowBe4 官方安全意识钓鱼演练。

#### 阶段 2：多层重定向、反分析门禁与目标品牌动态装配

* **行为序列与强迫交互**：
  1. 受害者点击邮件链接或扫描附件二维码后，并不会直达钓鱼页，而是先经过多层中转：`Tycoon2FA` 将受害者依次路由至 Azure Blob Storage、Firebase、Wix、TikTok 或 Google 等合法平台托管的中间跳转页及 Cloudflare Workers 节点，并配合多层 URI 编码隐藏真实落地域名；`EvilProxy` 则由初始短链跳往以目标企业简称作为子域名的定制重定向器（如 `hxxps://sf[.]sapconcur[.]sa[.]com/expense/`、`hxxps://tfl[.]sapconcur[.]sa[.]com/expense/` 或 `hxxps://mcafee[.]concursystem[.]cv/auth/`）。
  2. 在重定向与加载门禁处，套件同步执行严格的反爬虫与环境筛选：
     * `Tycoon2FA` 首先展示高频轮换的自研 HTML5 Canvas CAPTCHA 挑战页（早期多采用 Cloudflare Turnstile），既拦截自动化安全扫描器，又以「安全检查」姿态诱导受害者继续；后台同步比对访问者地理位置、数据中心 IP 段与可疑 User-Agent，并检测 PhantomJS、Burp Suite 等自动化与代理调试工具，同时禁用右键菜单、复制粘贴及浏览器开发者工具快捷键；一旦检测到分析环境或非目标地域，立即替换展示无害诱饵页或返回 404 错误。
     * `EvilProxy` 重定向器脚本在前端执行 `isBot()` 检测，检查 `navigator.webdriver`、`navigator.plugins.length === 0`、空 `navigator.languages` 及爬虫关键字；同时调用 `api.ipify.org` 获取访问者公网 IP 并比对黑名单网段，若命中爬虫特征或命中预设屏蔽域名列表（如 `belfius`、`baringa`），则直接硬跳转至真实微软登录地址 `https://login.microsoftonline.com/common/login` 掩人耳目；此外，其域名根路径伪装为名为 `"Artistic One Page"` 或 `"Archery Master"` 的无害单页小游戏（输入非 `admin`/`test` 用户名即可开启射箭游戏与排行榜），干扰人工与沙箱排查。
  3. 仅当确认为真实受害者后，`EvilProxy` 脚本从初始路径解码出受害者邮箱，将其重新编码写入 `uid`、`hid`、`document`、`token` 与时间戳 `t` 参数，并在最终钓鱼域名（32 位随机字符子域）渲染伪装登录界面。
* **真实诱骗原话 / 界面文案**：

> **【高仿页加载与诱饵站界面文案】**
> * 仿冒登录加载过场提示：`"please wait"`（请稍候）
> * 根域名伪装小游戏诱饵页标题：`"Artistic One Page"` / `"Archery Master"`（单页射箭小游戏诱饵，要求访客先输入用户名再开始游戏）

#### 阶段 3：高仿企业登录框预填账号与实时 AiTM 凭据及 MFA 中继

* **行为序列与强迫交互**：
  1. 通过前置验证后，浏览器呈现高度仿真的 Microsoft 365、Outlook、OneDrive、SharePoint、Okta 联合身份认证或 Gmail 登录页面（`EvilProxy` 中可见以目标公司名称与 Logo 定制的前端页面，以及模拟 ADFS `/adfs/ls/` 与 Okta 联邦登录 `/app/office365/.../wsfed/passive` 路径的界面）。
  2. 钓鱼页面利用 URL 中携带的解码信息，自动将受害者企业邮箱地址预填至用户名输入框，并伴随熟悉的微软背景图、图标及短暂 `"please wait"` 加载动画，让受害者误以为正处于正常企业单点登录流程。
  3. 受害者输入密码后，反向代理服务器在毫秒级内将邮箱与密码实时中继至微软或 Google 真实认证服务器完成首轮校验。
  4. 真实服务端随后向受害者账户下发真实的多因素认证（MFA）质询（包括短信验证码、一次性动态口令 OTP、Authenticator 推送批准或数字匹配），`Tycoon2FA` 与 `EvilProxy` 同步在钓鱼网页中渲染对应的 MFA 输入框或数字匹配提示，诱导受害者在伪造页面内输入验证码或批准手机端推送。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体引号台词（页面完整复刻微软、ADFS 及 Okta 原生登录框与真实云端返回的 MFA 提示）。

#### 阶段 4：会话 Cookie 实时截获与账号持久化接管

* **行为序列与强迫交互**：
  1. 一旦受害者完成 MFA 验证，真实云厂商向代理服务器返回已通过多因素认证的活跃会话 Cookie 与认证令牌。`Tycoon2FA` 与 `EvilProxy` 同步截获上述会话凭据，将受害者跳转至无害目标页以结束交互；`Tycoon2FA` 随即把账号属性、目标服务、浏览器指纹、地理位置及会话 Cookie 推送至操作员控制面板并经 Telegram Bot 实时外发。
  2. 攻击者将窃得的会话 Cookie 直接导入自身浏览器，即可无需密码和 MFA 接管受害者 Microsoft 365、Google 或 Okta 账号；即使受害者事后修改账户密码，只要服务端未显式吊销活跃会话与令牌，攻击者仍可持续维持访问。
  3. 接管账号后，攻击者进一步修改邮箱收件箱转发/隐藏规则、为受害账户绑定攻击者自有的新 MFA 验证器以实现长期持久化控制，并大肆窃取财务数据、个人身份信息（PII）及企业专有商业机密，开展商业邮件欺诈（BEC），或利用被控高信任邮箱继续向外群发钓鱼链接扩大渗透，甚至在黑市转售 M365 权限或植入勒索软件等后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`EvilProxy`（`O-UNC-035`）路径邮箱多阶段解码与置换映射表（Okta 逆向披露）**：
  * 初始重定向脚本提取 URL 末段路径后，依次尝试自定义三字符置换表、十六进制、Base32 与 Base64 解码，直至结果包含 `"@"` 字符作为受害者邮箱并自动预填至登录页：
```javascript
let encodedValue = window.location.pathname.split('/').pop();
...
email = decodeEmail(encodedValue); // custom tri-gram map
...
if (!decodingSuccessful && isHexadecimal(encodedValue)) email = hexToString(encodedValue);
if (!decodingSuccessful && isBase32(encodedValue)) email = base32ToString(encodedValue);
if (!decodingSuccessful && isBase64(encodedValue)) email = base64ToString(encodedValue);

const encodingMap = {
    "@":"MN3",".":"OP4","a":"QR5","e":"ST6","i":"UV7",
    "o":"WX8","u":"YZ9","s":"ABO","n":"CD1","r":"EF2",
    "d":"GH3","I":"JK4"
};
```
  * 多跳传递参数规范：`uid` 对应 `Base64(email)`，`hid` 对应 `hex(Base64(email))`，`document` 与 `token` 为随机追踪 ID，`t` 为毫秒级 Unix 时间戳；最终落地 URL 采用 32 位随机字符子域，如 `hxxps[://]6b81e59848ba4a9d8cc3b4570b303a24[.]reports[.]sa[.]com/adfs/ls/?login_hint=...&wa=wsignin1[.]0`。
* **`EvilProxy` 反爬虫、WebDriver 检测与屏蔽域名静默逃逸代码**：
```javascript
function isBot() {
    const botPatterns = ['bot','spider','crawl','slurp','baidu','yandex',
        'wget','curl','lighthouse','pagespeed','prerender','screaming frog',
        'semrush','ahrefs','duckduckgo'];
if (navigator.webdriver || navigator.plugins.length === 0 ||
    navigator.languages === "" || navigator.languages === undefined)
return true;
...
}

const blockedDomains = ['belfius', 'baringa'];
const emailDomain = email.split('@')[1].toLowerCase();

for (const blocked of blockedDomains) {
    if (emailDomain.startsWith(blocked)) {
        window.location.href = "https://login.microsoftonline.com/common/login";
return;
    }
}
```
* **`Tycoon2FA` 基础设施子域语义伪装与前端强混淆特征（Microsoft 披露）**：
  * **子域演进**：2025 年 7 月仍大量使用随机高熵子域（如 `qonnfp.wnrathttb[.]ru/Fe2yiyoKvg3YTfV!/$EMAIL_ADDRESS`）；至 2025 年 12 月全面转向更具迷惑性的日常或技术词汇子域（如 `immutable.`、`mock.`、`astro.`、`branch.`、`mysql.`、`backend.`，以及 `cloud`、`desktop`、`application`、`survey`、`python`、`terminal`、`xml`、`faq` 与 `docker`、`zendesk`、`azure`、`microsoft`、`sharepoint`、`onedrive`、`nordvpn` 等 SaaS 品牌词），配合 URL 片段 `#?EMAIL_ADDRESS` 或路径尾部注入目标邮箱以绕过熵值检测。
  * **前端对抗手法**：结合 Base64 与 Base91 编码、字符串拆分拼接、插入不可见 Unicode 字符、多层 URL/URI 编码及填充无效死代码（dead script）干扰静态指纹提取；交互层监听击键并封锁右键、复制/粘贴及常见开发者工具快捷键。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Inside Tycoon2FA AiTM Phishing Kit](https://www.microsoft.com/en-us/security/blog/2026/03/04/inside-tycoon2fa-how-a-leading-aitm-phishing-kit-operated-at-scale)
  * [Okta Threat Intelligence: EvilProxy Phishing Campaign](https://www.okta.com/blog/threat-intelligence/evil-proxy-phishing-campaign)
