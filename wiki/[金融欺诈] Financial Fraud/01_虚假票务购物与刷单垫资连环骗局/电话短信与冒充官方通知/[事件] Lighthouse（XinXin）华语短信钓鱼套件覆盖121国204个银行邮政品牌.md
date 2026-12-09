# [事件] Lighthouse（XinXin）华语短信钓鱼套件覆盖121国204个银行邮政品牌

* **攻击类型**：商业化网络钓鱼即服务（PhaaS / Phishing-as-a-Service）与跨国移动短信钓鱼（Smishing / Credential & Payment Card Phishing）
* **活跃时间与地区**：Smishing Triad 自 2023 年起持续活跃，2025 年 1 月起后台新品牌 `Lighthouse` 现身，2025 年 3 月 18 日开发者公开新 Telegram 推广频道，2025 年 4 月 Silent Push 与 2025 年 9 月 Netcraft 陆续披露全貌 · 覆盖全球至少 **121 个国家**（约占全球 2/3 国家，含北美、南美、欧洲、中东、非洲、亚太及中国香港、澳门特别行政区；其中 `Lighthouse` 套件直接命中 **50 国 204 个品牌**） · 全周期动用约 **200,000 个域名**（早期已测绘超 90,000 个，任意 8 天周期在线约 **25,000** 个）、**8,800+ 个独立 IP**、**200+ 个 ASN**（超半数托管于 Tencent `AS132203` 与 Alibaba `AS45102`）；服务器泄漏日志显示仅对 9,270 个域名的部分扫描即录得 **20 天内超 1,000,000 次** 页面访问（日均 **50,000 次**），宣称配备 **300+ 名全球前台人员**，2025 年 6 月 PhaaS 类主机名占 Netcraft 全网钓鱼检出量的 **13.5%**
* **涉事软件与样本**：
  * **恶意家族与关联体系**：Smishing Triad 生态下 **`Lighthouse`** PhaaS 套件（周付 \$88 / 年付 \$1,588），与 **`Lucid`** PhaaS（如 `kuda295` 主题）及 **`Haozi`** 团伙共享基础设施或管理社群关联
  * **开发者与运营标识**：开发者 **“王多余”**（Wang Duo Yu / `WDY`），Telegram 账号 `wangduuoyu0` / `@wangduoyu0`（`t[.]me/wangduoyu06`），新频道 `t[.]me/laowang_notice`（原 `t[.]me/dy_tongbu` 已被封禁），群组 `laowangLiveGroup`，测试邮箱 `ceshi@gmail[.]com`（关联泄露库硬编码口令 `wuppypuppy1`）
  * **核心 C2 与测试基础设施**：`appexpress[.]top`、`ceshi.appexpress[.]top`、`test-24[.]top`、`haozi[.]test-24[.]top`、核心 JS 脚本 `index-D76-mPwS[.]js`
  * **仿冒目标品牌（含 50 国 204 个银行、支付、邮政、收费公路与公共机构）**：PayPal、Mastercard、Visa、Stripe、HSBC、HSBC Bank Australia、CitiGroup、ANZ（Australia and New Zealand Banking Group）、Commonwealth Bank of Australia、National Australia Bank、Westpac Banking Corporation、Macquarie Bank、ING Bank (Australia)、Bendigo and Adelaide Bank、Bank of Sydney、Bank Australia、Bank of Queensland、Bank of Nova Scotia、Cuscal LTD、George Bank、Newcastle Permanent Building Society、Police Bank、SMBC Card；USPS、Royal Mail、La Poste、Australia Post、Canada Post、Poste Italiana、Posta Shqiptare、DHL、FedEx、UPS、Evri、InPost、India Post、Singapore Post、New Zealand Post、Yamato Transport；Bay Area FasTrak、The Toll Roads、E-ZPass、HKeToll、Macau Pass、DGT（西班牙）、E-NEXCO（日本）、TEPCO、Dubai Police、Peruvian Ministry of Labor 等
  * **代表性钓鱼域名与常用顶级域**：187 种 TLD 后缀（高频为 `.top`、`.xin`、`.vip`、`.world`、`.cc`、`.com`、`.xyz`、`.icu`、`.cfd`、`.ink`），实测域名如 `info-trackingcoi[.]cc`、`usps-packages-dc[.]com`、`uspssud[.]info`、`psocygb[.]xin`、`auspoust[.]cc`、`posten[.]top`、`smbc-card[.]shop`、`hketoll-etc-hk[.]top`、`thetollroadsll[.]lol`、`thetollroads-errp[.]top` 等
  * **反监测斗篷模板**：假鞋店、假女装店及与 Lucid 共用的 `'LOAFING OUT LOUD'` 假商店模板

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用第三方邮箱 Apple ID 及本地号码群发跨国短信诱饵

* **行为序列与强迫交互**：
  1. 攻击者在早期投放阶段利用被盗 iCloud 账号，或利用 Apple 允许使用第三方邮箱（如 Hotmail、Gmail、Yahoo）注册 Apple ID 并开通 iMessage 的机制，绕过传统运营商短信网关向目标手机批量发送 iMessage 钓鱼信息；随后进一步演进为直接购买使用带有目标国家区号（及美加地区区号）的本地电话号码进行精准地域投放。
  2. 短信诱饵紧扣接收者所在国家的日常生活服务场景，伪装成国家邮政快递投递失败、地址不详、高速公路未缴通行费（如加州 FasTrak / E-ZPass / 香港 HKeToll）或银行账户异常通知，附带高仿真短寿新注册钓鱼域名链接。
  3. 依据 Silent Push 获取的服务器部分日志推算，仅部分节点在 20 天内便产生超过 100 万次页面点击（日均 5 万次），实际日短信投放规模远超此前业界估算的每日 10 万条。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼短信（Smishing）实测诱饵文案】**
> * `"USPS package address incomplete"`（USPS 包裹地址不完整）
> * `"USPS package delivery incomplete"`（USPS 包裹投递未完成）
> * `"Toll payment due"`（过路费待缴）

#### 阶段 2：多维访问校验斗篷（路径、IP 白名单、移动端 UA）规避分析与下架

* **行为序列与强迫交互**：
  1. 受害者点击短信中的钓鱼链接后，Lighthouse 与同源套件（Lucid）后端首先依据购买者在管理控制台预设的多项反监测策略对访客进行静默筛选：
     * **自定义隐藏入口路径**：仅当请求携带欺诈者自定义的特定路径（例如 `/servicios`）时才激活钓鱼视图；
     * **国家 IP 白名单**：核验访客出口 IP 是否位于欺诈者锁定的目标国家或特定代理国家范围内；
     * **移动端 User-Agent 强制校验**：默认仅向移动端浏览器（iOS / Android）加载真实钓鱼页，桌面浏览器需管理员手动开启开关（`toggle to allow desktop access`）方可放行。
  2. 任何安全扫描爬虫、非目标地区研究者或直接访问根域名的流量，均会被后端无缝分流至完全无关的“反监测伪装电商网站”（如假鞋店、假女装店），Netcraft 实测证实 `Lighthouse` 与 `Lucid` 甚至共用同一套名为 `'LOAFING OUT LOUD'` 的假商店模板以干扰自动化下架。
* **真实诱骗原话 / 界面文案**：

> **【反监测斗篷页面模板特征】**
> * 针对非目标访客统一展示虚假零售电商界面，包含 `'LOAFING OUT LOUD'` 商店模板及假鞋店、假女装店商品页。

#### 阶段 3：204 品牌本地化表单与银行卡类型感知型 CVV / PIN 分步窃密

* **行为序列与强迫交互**：
  1. 通过反监测校验的移动端受害者，将看到经过重度 HTML 混淆渲染的高仿真品牌登录或缴费页面（覆盖 50 个国家的 204 个品牌，包括 USPS、阿尔巴尼亚邮政 Posta Shqiptare、PayPal、HSBC Mastercard 以及 ANZ、CBA、NAB、Westpac 等澳大利亚主流金融机构）。
  2. 受害者按页面指引依次填写收货地址、平台账户密码（如 PayPal 套件主打“账密与银行卡双收”）以及待支付信用卡卡号，界面显示管理员预先配置的扣款金额（`Payment price`）。
  3. 当受害者填入信用卡号后，前端脚本依据卡组织类型（如 American Express 或 Visa）动态切换至定制的二次卡片核验界面，要求输入信用卡安全码 **CVV**；在遇到银行卡风控拦截场景时，页面进一步弹窗诱导受害者通过手机银行 App（如 HSBC App）批准交易、填写交易 **PIN** 码，或扫描页面展示的二维码获取一次性验证口令。
* **真实诱骗原话 / 界面文案**：

> **【Lighthouse 套件功能宣传与后台状态机文案】**
> * `"【Lighthouse】E-commerce Demo"` / `"【Lighthouse】E-commerce PayPal Update"`（【Lighthouse】电商演示 / PayPal 更新）
> * `"Supports simultaneous fishing of accounts and cards"`（支持账密与银行卡同步钓鱼）
> * 前端 JavaScript 状态同步文案：`「当前正在首页」`、`「当前正在地址页面」`、`「当前正在填卡页面」`、`「当前已填写完成」`
>
> **【原文转述话术】**
> * 针对卡支付受阻或银行风控场景，USPS 与 HSBC 钓鱼页面会提示受害者扫描页面二维码从移动端获取验证码，或直接在 HSBC 手机银行 App 内批准付款并提交交易 PIN 码。

#### 阶段 4：实时同步截码（OTP / 3DS / APP 核验）、300+ 前台协作与数字钱包绑定盗刷

* **行为序列与强迫交互**：
  1. 受害者在前端表单输入的每一项字段均被实时推送至 Lighthouse 后台控制端（实测测试 C2 域名包含 `appexpress[.]top` 及 `ceshi.appexpress[.]top`），后台同步展示受害者当前停留页面与输入进度。
  2. 套件支持实时交互式截码与人工协同接管：开发者在 Telegram 频道公开招揽时强调拥有 **“300+ front desk staff worldwide”**（300 余名全球前台接码人员），前端可按需实时下发 **OTP 短信验证码、APP 验证、PIN 验证、3DS 验证、扫码验证、联系银行核验、换卡支付、网银验证** 等多套定制化验证界面，由前台人员同步拦截并消费受害者提交的动态令牌。
  3. 盗取的信用卡数据与验证码随后流入跨国套现链条：如 Brian Krebs 在 2025 年 2 月披露的变现模式，黑产人员将窃得的银行卡批量绑定至多台转卖用 Apple iPhone 的 Apple/Google 数字钱包中（Telegram 频道曾公开展示待售的 10 台手机，每台预装 4–6 张不同英国金融机构的数字钱包卡片），进而用于实体或线上盗刷套现。
* **真实诱骗原话 / 界面文案**：

> **【Lighthouse 同步后台能力招揽原话（Silent Push 译文）】**
> * `"The most powerful synchronization backend: supports real-time synchronization, one-click setup, one-click update, automatic diversion, card header notes, OTP verification, APP verification, PIN verification, 3DS verification, code scanning verification, contacting banks, card replacement payment, online banking verification, points customized products, multiple customized verifications, etc., with a real interface, high bit rate, and stable operation"`（最强大的同步后台：支持实时同步、一键搭建、一键更新、自动分流、卡头备注、OTP 验证、APP 验证、PIN 验证、3DS 验证、扫码验证、联系银行、换卡支付、网银验证、积分定制商品、多重定制验证等，界面真实、高并发稳定运行）
> * `"300+ front desk staff worldwide"`（全球 300+ 前台人员）
> * `"Enjoy the silky smoothness, powerful beyond your imagination, with a backdoor to kill your whole family!"`（注：开发者在宣传文案尾部附带的防破解/后门声明）
> * `"It is better to teach a man how to fish than to give him a fish. The only TG: @wangduoyu0"`（授人以鱼不如授人以渔，唯一 TG：@wangduoyu0）
> * `"Made with <heart> By WDY"`（由 WDY 制作）

---

### 真实样本静态逆向与代码对抗特征

* **前端脚本硬编码目标与中文状态机痕迹**：Silent Push 提取并分析了与 C2 域 `appexpress[.]top` 关联的 JavaScript 文件 **`index-D76-mPwS[.]js`**，发现其中硬编码了 PayPal、Mastercard、Visa、HSBC、ANZ、Commonwealth Bank of Australia、National Australia Bank、Westpac、Macquarie Bank 等数十家金融机构目标，且代码及同步逻辑中直接嵌有中文状态提示：
```text
"当前正在首页"      -> Currently on the home page
"当前已填写完成"    -> Currently completed filling out
"当前正在填卡页面"  -> Currently on the card filling page
"当前正在地址页面"  -> Currently on the address page
```
* **服务器弱配置泄漏 JSON 日志特征**：Silent Push 扫描 9,270 个独立域名（收拢至 450 个 IP）时，从弱配置站点获取了原始 JSON 日志文件，其中包含从中文翻译出的明确管理操作记录与受害者路径追踪条目：
```text
"Delete all card data"
"Export all card data"
```
* **管理后台 5 项核心配置与代码混淆**：
  * 后台支持配置：（1）自定义前端入口目录路径；（2）国家 IP 白名单；（3）桌面端访问放行开关；（4）受害者扣款金额（`Payment price`）；（5）自定义前端验证页。
  * Netcraft 指出 Lighthouse 在分发页面中普遍实施重度 HTML 混淆，且其测试域 `test-24[.]top` 出现关联子域 `haozi[.]test-24[.]top`（与 Haozi PhaaS 及 `laowangLiveGroup` 群组产生交集），同时与 Lucid PhaaS 共享 `'LOAFING OUT LOUD'` 反监测假商店页面（仅 HTML 存在细微差异）。
* **部分实测仿冒品牌 Favicon MD5 与钓鱼域名样本**：
```text
USPS (usps[.]com)                     | MD5: 3f0f72ed57a54b97cda500bcf0545efb | info-trackingcoi[.]cc
Royal Mail (royalmail[.]com)          | MD5: 3b1e1a3f7ea2c1ae22748f963728cba6 | psocygb[.]xin
Australia Post (auspost[.]com[.]au)   | MD5: 5848f96af0da17512255e056da67263d | auspoust[.]cc
La Poste (laposte[.]fr)               | MD5: 2e7b6d178a0468f6beaf184e854d773e | posten[.]top
HKeToll (hketoll[.]gov[.]hk)          | MD5: 8617548fca9c005670313f8199c91b54 | hketoll-etc-hk[.]top
SMBC Card (smbc-card[.]com)           | MD5: 67ac939271735622b07d41dbcc90300b | smbc-card[.]shop
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Smishing Triad: Chinese eCrime Group Targets 121+ Countries, Intros New Banking Phishing Kit (Lighthouse) - Silent Push](https://www.silentpush.com/blog/smishing-triad)
  * [Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands - Netcraft](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
