# [事件] CryptoChameleon前置真验证码与语音协同SSO钓鱼套件

* **攻击类型**：密码框诱导（移动端像素级克隆 SSO 与交易所登录页 · 前置真实 hCaptcha 反爬与增信 · 电话语音 Vishing + 短信 Smishing + 邮件协同 · 后台实时操控动态 MFA/密码重置/手持证件照交互窃密）
* **活跃时间与地区**：2023 年 11 月至 2024 年 2 月（2023 年 11–12 月托管于 Hostwinds 与 Hostinger，2024 年 1–2 月迁移至俄罗斯 RetnNet `213.178.155[.]194`、QWARTA LLC `185.12.127[.]233` 与 OOO Westcall Ltd `81.94.159[.]46`，2 月 21 日起启用新 C2 `original-backend[.]com`；Lookout 于 2024 年 2 月 29 日披露，VMware 于 2024 年 3 月 26 日披露）· 美国及全球（绝大多数受害者位于美国，主要针对 iOS 与 Android 移动端用户）· Lookout 在短暂访问后台日志时观测到已成功钓鱼窃取超过 `100` 名受害者（总体波及数百名受害者）的高质量真实凭据与证件照片
* **涉事软件与样本**：
  * **钓鱼套件与威胁行为体**：**CryptoChameleon**（PRODAFT 追踪代号 **`LARVA-147` / `UNK-12` / `Perm`**；Lookout 指出其模仿 Scattered Spider 的 Okta 域名命名与形近字替换手法，其中 `binance-okta[.]com` 曾与 Scattered Spider 关联，但底层 C2 架构与套件能力存在明显差异）
  * **仿冒与瞄准目标**：针对美国联邦通信委员会（**FCC**）、**Binance**、**Coinbase** 员工；针对 **Binance、Coinbase、Gemini、Kraken、ShakePay、Caleb & Brown、Trezor**（及 IOC 中的 Ledger、Exodus、KuCoin、Uphold、Swan Bitcoin、Nexo 等）加密货币用户；针对 **Okta、LastPass、iCloud、Gmail、Outlook、AOL、Yahoo、Twitter** 等企业 SSO、密码管理与邮件服务
  * **C2 域名**：`official-server[.]com`、`original-backend[.]com`、`commandandcontrolserver[.]com`、`officialbackupserver[.]com`、`thebackendserver[.]com`、`lookoutstop[.]com`、`lookoutsucks[.]com`、`server694590423[.]tech`、`island-placid-bromine.glitch[.]me`、`circular-noon-farmhouse.glitch[.]me`、`talented-friendly-price.glitch[.]me`、`dflfmgsdokasdcpl[.]com`
  * **代表性钓鱼域名**：`fcc-okta[.]com`（与 FCC 官方 Okta SSO 仅一字符之差）、`binance-okta[.]com`、`linkedin-okta[.]com`、`x-okta[.]com`、`authorize-okta[.]com`、`reset-okta[.]com`、`12984-okta[.]com`、`coinbase-login[.]com`、`coinbase-ticketsupport[.]com`、`ticketsupport-coinbase[.]com`、`www-cbwallet[.]com`、`verify-trezor[.]io`、`suite-trezor[.]io`、`verify-ledger[.]com`、`help-lastpass[.]com`、`account-help-icloud[.]com`、`helpdesk-microsoftonline[.]com`、`googie[.]support`、`bofa-help[.]com`（部分域名结合大写 `I` 与小写 `l` 等形近字替换构造）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三通道协同接触、伪造官方客服来电与异地入侵施压

* **行为序列与强迫交互**：
  1. 攻击者综合运用电子邮件、短信钓鱼（Smishing）与实时语音钓鱼（Vishing）三通道对移动端目标发动协同攻击，并将来电号码伪造为目标企业或加密货币平台的官方客服热线。
  2. 受害者反馈电话另一端的说话者带有“美式口音（American）”、表达清晰得体（well spoken），具备“专业呼叫中心级的沟通技巧（professional call-center communication skills）”。
  3. 攻击者在电话中告知受害者其账户遭到黑客入侵，并主动提出协助恢复账户；为制造高度真实感与紧迫感，话术中始终统一声称“非法访问该账户的未授权设备位于犹他州盐湖城（Salt Lake City, Utah）”。
  4. 在与受害者保持通话的同时，攻击者同步向其手机发送包含高仿域名链接的短信（如 `fcc-okta[.]com` 或 Coinbase 主题域名），并在电话中一步步鼓励并引导受害者点开链接完成后续恢复操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充目标公司或加密货币平台客服致电受害者，告知其账户已被黑客入侵（声称检测到来自美国犹他州盐湖城的未授权设备访问），表示可以协助其立即恢复账户安全，并在通话过程中发送短信引导点击恢复链接。

#### 阶段 2：前置真实 hCaptcha 人机验证拦截安全爬虫并建立假象可信度

* **行为序列与强迫交互**：
  1. 受害者在移动端浏览器点击短信中的钓鱼链接后，页面并不直接弹出账号密码输入框，而是首先加载真实的第三方 **`hCaptcha`** 人机验证组件。
  2. 这一前置验证设计同时实现双重目的：一方面彻底拦截自动化安全分析爬虫抓取和识别钓鱼页面；另一方面利用目标群体“只有正规官方网站才会接入人机验证码”的心理认知，在进入登录界面前预先建立合法性假象。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 访问钓鱼站点时弹出标准 `hCaptcha` 人机验证挑战界面，要求访客先行确认自己为真人（confirm they are human），通过验证后方可继续访问登录页。

#### 阶段 3：像素级克隆 SSO/交易所页面与后台操作员实时联动的多态 MFA 诱骗

* **行为序列与强迫交互**：
  1. 通过 `hCaptcha` 验证后，页面加载与目标机构移动端界面像素级一致的 1:1 克隆登录页（如 FCC 的 Okta SSO 登录页或 Coinbase 账户页面）；在 Coinbase 克隆场景中，页面会配合通话与短信内容，定制化显示与“犹他州盐湖城未授权设备”一致的异常设备终止操作说明与确认按钮。
  2. 受害者提交用户名和密码后，每名受害者的交互会话都会在攻击者后台管理控制台（Administrative Console）的实时监控表格中生成一行记录，而受害者端页面则进入一个**“加载中 / 等待（loading / waiting）”状态页**，而非直接报错退出。
  3. 后台操作员立即在真实目标站点上尝试使用刚窃取的账号密码登录，并根据真实站点触发的安全校验类型，在后台控制台通过 Socket（`device_auth` 等指令）实时决定下一步向受害者手机屏幕推送哪一种定制化钓鱼页面：
     * 推送动态验证码输入框，要求输入认证器 App（Authenticator）OTP 或短信验证码（操作员可实时填入受害者真实手机号的**末两位数字**，并自定义界面要求输入 **6 位或 7 位**验证码以高度贴合真实短信样式）；
     * 推送 MFA 推送审批提示、密码重置链接（Password Reset URL）提交页，甚至**驾照等带照片身份证件（Photo IDs）上传页面**；
     * 操作完成后，将受害者跳转至真实官方登录页，或推送一个由操作员指定后续可重试日期/时间的“账户正在审核中（account under review）”过渡页面，拖延受害者察觉异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 克隆页面在登录后展示等待加载界面，或弹出与通话故事一致的可疑设备终止与确认引导（标注设备类型及盐湖城地理位置）；随后由后台按需下发带有真实手机号末两位的 6 位或 7 位短信验证码输入页、认证器验证码页、密码重置链接收集页、驾照照片上传页，或提示“账户正在审核中，请于指定日期时间后再次尝试登录”。

#### 阶段 4：实时接管企业 SSO 内网与绕过交易所 KYC 盗取资产

* **行为序列与强迫交互**：
  1. 后台操作员实时汇集高可信度的受害者邮箱、明文密码、OTP 一次性口令、密码重置 URL 及高清驾照照片。
  2. 攻击者随即在实时会话中突破企业 Okta SSO 防线（威胁联邦机构或交易所内部员工账户），或直接绕过加密货币交易平台的 MFA 与人工 KYC 审核流程，接管账户并清空受害者加密资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前端套件文件结构与实时联动机制（Lookout 分析披露）**：
  * `/js/consts.js`：硬编码或配置指令与控制（C2）服务器地址（多为 `official-server[.]com` 或 `original-backend[.]com` 的子域名）。
  * `/js/init.js`：实现客户端页面跳转状态机与窃密数据回传逻辑；通过 WebSocket / Socket `emit` 与后台管理控制台保持双向实时通信，支持操作员针对 `device_auth` 动作即时下发目标设备类型、地理位置（如 Salt Lake City, Utah）、手机号末两位、6/7 位验证码长度以及审核延后日期等动态 UI 参数。
  * `/css/`：存放针对 Okta、Coinbase、Binance、iCloud、Trezor 等多家目标品牌移动端界面的高仿样式表。
* **对抗安全检测与下线处置机制**：
  * 入口前置第三方 `hCaptcha` 阻断自动化爬虫扫描与静态页面识别；高频切换基础设施（Hostwinds / Hostinger → 俄罗斯 RetnNet → QWARTA LLC → OOO Westcall Ltd）并采用单字符差异及形近字域名（如 `fcc-okta[.]com`、`googie[.]support`）规避人工肉眼核查。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Intelligence: CryptoChameleon — New Phishing Tactics Exhibited in FCC & Crypto Attacks (2024-02-29)](https://www.lookout.com/threat-intelligence/article/cryptochameleon-fcc-phishing-kit)
  * [PRODAFT GitHub IOC: LARVA-147 (CryptoChameleon) Threat Actor Tracking](https://github.com/prodaft/malware-ioc)
  * [VMware Security Blog: Beware of CryptoChameleon Social Engineering Phishing Kit (2024-03-26)](https://blogs.vmware.com/euc/2024/03/beware-of-cryptochameleon-the-new-phishing-threat-that-uses-social-engineering-to-trick-victims.html)
