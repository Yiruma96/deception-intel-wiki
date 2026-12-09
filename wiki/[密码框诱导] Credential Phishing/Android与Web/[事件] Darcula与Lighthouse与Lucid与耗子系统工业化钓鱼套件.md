# [事件] Darcula、Lighthouse、Lucid 与耗子系统（Haozi）及 CoGUI 工业化钓鱼套件

* **攻击类型**：密码框诱导（PhaaS 钓鱼即服务平台：iMessage / RCS / 邮件钓鱼、实时双向同步窃取账户凭据、信用卡号及 2FA/OTP 验证码）
* **活跃时间与地区**：2023 年 12 月–2026 年 10 月 · 覆盖全球至少 121 个国家与地区（约占全球现代基础设施国家的三分之二，涵盖北美、南美、欧洲、中东、非洲及亚太，含中国香港、澳门及日本等），横跨邮政快递（USPS、Royal Mail、La Poste、Posten Norway、DHL、FedEx、UPS、Yamato Transport）、高速公路电子收费（FasTrak、The Toll Roads、HKeToll、西班牙 DGT、东日本高速 E-NEXCO）、电信（Telcel、Telkomsel、AIS Thailand、Maxis）、能源与政务（东京电力 TEPCO、秘鲁劳工部、迪拜警方）及金融银行（PayPal、Mastercard、Visa、Stripe、HSBC、CitiGroup、澳新银行、澳大利亚联邦银行、西太平洋银行、SMBC Card、JACCS、松井证券等） · 定量指标：`Smishing Triad` 累计启用约 200,000 个域名（跨 8,800+ 唯一 IP、200+ ASN，过半托管于 Tencent AS132203 与 Alibaba AS45102，常用 `.top`、`.xin`、`.vip`、`.world`、`.cc`、`.com`、`.xyz`、`.icu`、`.cfd`、`.ink` 等 187 种 TLD），任意 8 天内约 25,000 个域名在线，Silent Push 扫描 9,270 个去重域名提取 105,500 行访问日志并估算 20 天内获超 1,000,000 次页面访问（日均 50,000 次）；`Darcula / Magic Cat` 在 10 个月内被 Netcraft 拦截 96,600 个域名、30,900 个 IP 并下线 20,200 个站点，且已售出数千份软件授权；`Lighthouse` 周订阅 88 美元至年订阅 1,588 美元，宣称配备全球“300+ 前台人员”，2025 年 9 月与 `Lucid` 合计使用 17,500+ 域名针对 74 国 316 个品牌；`耗子系统（Haozi / Hàozǐ xìtǒng）` 面板安装于数千个主机名，原 Telegram 社群峰值近 7,000 人（2025 年 4 月底重建后迅速获 1,700+ 关注），年订阅约 2,000 美元，其中介广告 Tether (USDT) 钱包在 5 个月内收款超 280,000 美元；`CoGUI / CoAceV / CoFish_Ws` 自 2024 年底至 2026 年 10 月共仿冒 66 个品牌（主要为日本品牌），累计使用约 17,000 个唯一域名（CoGUI 1,081 场战役 13,586 域名、CoAceV 242 场 2,812 域名、CoFish_Ws 19 场 191 域名；2026-07-01 至 09-17 期间即轮换 3,788 个 FQDN；Proofpoint 每月拦截超 1 亿封 `CoGUI` 邮件；连同 `YAM Store`、`Iron Man` 自 2026 年 1 月起针对全球超 75,000 家组织投递超 10 亿封恶意消息），于 2026 年 10 月被 Microsoft、Health-ISAC、Proofpoint 与 JC3 等联合民事诉讼与域名扣押阻断。
* **涉事软件与样本**：`Darcula`（底层 Node.js 套件 `Magic Cat`、`darcula-suite 3.0`）、`Lighthouse`（开发者“王多余 / Wang Duo Yu”，Telegram `@wangduoyu0` / `wangduoyu06`、频道 `t[.]me/laowang_notice` / `t[.]me/dy_tongbu`，测试域 `test-24[.]top`、`haozi[.]test-24[.]top`，C2 域 `appexpress[.]top`、`ceshi[.]appexpress[.]top`，核心脚本 `index-D76-mPwS[.]js`）、`Lucid`（关联 `XinXin Group`，模板如 `kuda295`）、`耗子系统（Haozi / Hàozǐ xìtǒng / ZE-ADMIN）`、`CoGUI`（特征流量标记 `coguicogui`）、`CoAceV`、`CoFish_Ws`、`YAM Store`、`Iron Man`；关联基础设施与钓鱼样本域名：`post[.]lol`、`v3[.]magic-cat[.]world`、`registry[.]magic-cat[.]world`、`magic-cat[.]net`、`info-trackingcoi[.]cc`、`evriuk[.]top`、`smbc-card[.]shop`、`hketoll-etc-hk[.]top`、`tepco-co-jp[.]online`、`kenandy[.]shop/paidy/ubmisionsjp/`、`paidy[.]farradae.com/paidy/ubmissionsjp`、`lygyaou[.]com/9AioLNhtdi.kumamoto-city[.]jp`、`ylhgkj[.]com/BCuXkTPfKZ.kumamoto-city[.]jp`、`new-app-haixing[.]com/1DWSd1DeDf.kumamoto-city[.]jp`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与加密通道 / 邮件工业化引流

* **行为序列与强迫交互**：
  1. **移动即时通讯群发引流（`Darcula` / `Lighthouse` / `Lucid` / `耗子系统`）**：团伙使用实体手机机架、调制解调器、多国实体 SIM 卡池与虚拟化 Android 模拟器群发 `RCS`，并利用第三方邮箱（Hotmail、Gmail、Yahoo）批量注册 Apple ID 以伪造发件人通过 `iMessage` 投递，完全绕过传统运营商短信防火墙与按条计费；`耗子系统` 甚至在 Telegram 社群中作为中间商收取 USDT 广告费，直接撮合钓鱼买家对接第三方群发短信商。针对 iOS 对陌生联系人默认屏蔽超链接点击的机制，文本内明确诱导收件人先回复字符 `Y` 或 `1` 激活链接。
  2. **大规模邮件投放引流（`CoGUI` / `CoAceV` / `CoFish_Ws`）**：自 2024 年底起面向日本（及少量美国、澳大利亚、意大利）用户每月投递超 1 亿封仿冒邮件，假冒 JACCS、Amazon、PayPay、MyJCB、Apple、Orico、Rakuten、SMBC、Saison Card、AEON Card、UC Card、松井证券、DHL 与雅玛多运输等，以账户异常、积分过期或配送受阻制造紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【iMessage 陌生发件人链接激活指令】**
> * `"Please reply to Y"`（请回复 Y）
> * `"Please reply to 1"`（请回复 1）
>
> **【原文转述话术】**
> * **物流滞留与小额补费诱饵**（`Magic Cat` / 挪威邮政 Posten、USPS 等案例）：消息自称当地邮政服务机构，告知收件人有一个包裹因“地址信息缺失（missing address details）”被滞留暂停派送，要求点击链接补充收货地址并支付一笔小额欠缴邮费（missing postage fee）或高速公路欠费。
> * **金融积分到期催促**（`CoFish_ws` 仿冒 JACCS 案例）：邮件谎称受害人账户内有 `9,331` 积分将于 `2026 年 4 月 12 日` 过期失效，诱导点击链接登录会员系统核验与处理。

---

#### 阶段 2：一键建站部署与动态反测绘伪装（Cloaking）

* **行为序列与强迫交互**：
  1. **零门槛后台部署**：`Magic Cat` 通过一条安装命令在 Docker 中拉起节点并支持按域名/主机名激活；`darcula-suite 3.0` 通过 Puppeteer 无头浏览器抓取任意目标官网并利用内置 AI 生成多语言表单；`耗子系统` 更进一步推出“免命令行网页安装面板”，买家仅需填入自购服务器凭据即可远程全自动完成环境部署并生成管理后台；`CoGUI / CoAceV / CoFish_Ws` 则配备动态域名轮换机制。
  2. **多维度反分析过滤（Cloaking）**：
     * `Magic Cat` 严格限制仅允许**蜂窝移动网络 IP** 与**移动端 User-Agent** 访问，桌面端或常规代理（即使篡改移动端 UA）均返回 `404 Not Found`。
     * `Lighthouse` 与 `Lucid` 支持在后台配置自定义前端入口子路径（如 `/servicios`）、目标国家 IP 白名单以及是否允许桌面端访问开关；未命中条件或安全爬虫访问时，两平台均会返回高度相似的假零售商店伪装页（如 `"LOAFING OUT LOUD"` 假鞋店/女装店）。
     * `CoFish_ws` 等日本钓鱼套件则在邮件跳转后先呈现带盾牌图标的日文人机安全验证（CAPTCHA），若不满足浏览条件则将浏览器重定向至 `www.a.com`、`www.b.com` 或 `www.c.com` 等诱饵地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体面向受害者的文字话术（`CoFish_ws` 过滤页展示盾牌图标与蓝色人机确认按钮）。

---

#### 阶段 3：端内强迫交互与实时双向同步 2FA / OTP 劫持

* **行为序列与强迫交互**：
  1. **逐字符实时回传与页面追踪**：受害人在移动端浏览器打开仿冒官网（如邮政缴费页、PayPal 登录页、HSBC Mastercard 页面或 JACCS Intercom Club 会员与支付更新页）并开始输入姓名、地址、登录凭据、信用卡号、有效期与 CVV 时，`Magic Cat` 通过加密 Socket.IO 通道将输入内容**逐字符实时流式同步**至后台操作员屏幕；`Lighthouse` 后台则实时标示受害人当前所在流程节点（`"当前正在首页"`、`"当前正在地址页面"`、`"当前正在填卡页面"`、`"当前已填写完成"`）。
  2. **卡组织动态分支与加载动画锁屏**：提交卡信息后，`耗子系统` 与 `Lighthouse` 均在前端显示持续加载等待页面，由后台操作员实时测试该卡并手动下发下一步前端指令：
     * **正常放行或报错换卡**：若卡信息无效则向前端返回拒付报错要求更换卡片，或跳过二次验证。
     * **按卡组织/银行定制强迫核验**：`Lighthouse` 可识别卡头并弹出对应卡组织提示（如 American Express 专属 CVV 提示），或要求扫描页面展示的二维码、在 HSBC 手机银行 App 内确认支付并输入交易 PIN 码，或像 PayPal 模板那样在盗取账号密码的同时同步索取短信验证码与双因素认证码；`Lighthouse` 宣传文案直接将其概括为支持「实时同步、一键配置、自动分流、卡头备注、OTP 验证、APP 验证、PIN 验证、3DS 验证、扫码验证、联系银行、换卡支付、网银验证、积分定制产品」等全套实时交互。
* **真实诱骗原话 / 界面文案**：

> **【Lighthouse 后台管理与宣传核心文案（中文原文 / 英文报告译文）】**
> * 受害人前端进度实时回传字段：`"当前正在首页"`、`"当前正在地址页面"`、`"当前正在填卡页面"`、`"当前已填写完成"`
> * 平台能力广告（英译来源回溯）：`"【Lighthouse】E-commerce Demo: The most powerful synchronization backend: supports real-time synchronization, one-click setup, one-click update, automatic diversion, card header notes, OTP verification, APP verification, PIN verification, 3DS verification, code scanning verification, contacting banks, card replacement payment, online banking verification, points customized products, multiple customized verifications, etc. ... 300+ front desk staff worldwide"`（号称最强大的同步后台：支持实时同步、一键搭建、一键更新、自动分流、卡头备注、OTP 验证、App 验证、PIN 验证、3DS 验证、扫码验证、联系银行、换卡支付、网银验证、积分定制产品与多重定制验证，配备全球 300+ 前台人员）
> * PayPal 套件宣传语：`"【Lighthouse】E-commerce PayPal Update — Supports simultaneous fishing of accounts and cards"`（支持同步钓取账户与银行卡）
>
> **【原文转述话术】**
> * 受害人填写地址与银行卡资料提交后，伪装网站先以“验证/加载等待页面（loading screen）”留住用户，随后按后台操作员下发指令，仿冒银行风控或 App 安全确认界面要求补充输入动态短信验证码（OTP / 2FA）、交易 PIN 码、App 授权或扫描特定二维码，或假冒卡片失效诱导换用另一张银行卡重新提交。

---

#### 阶段 4：数字钱包预绑盗刷、线下 POS 变现与证券账户资金洗出

* **行为序列与强迫交互**：
  1. **移动钱包预绑与设备转售**：操作员利用即时截获的卡号与受害人误填的绑卡 OTP，将窃取卡片实时添加至受控物理 iPhone/Android 设备的 Apple Pay 或 Google Wallet 中；Krebs 与 Silent Push 捕获的 Telegram 频道销售截图显示，团伙公开兜售已预加载 4–6 张不同英国金融机构数字钱包卡（甚至单机 20+ 张）的二手手机，用于线下实体终端挥卡消费或电商套现。
  2. **跨平台金融账户接管与证券异常交易**：针对日本金融与证券目标，日本金融厅（FSA）2025 年风险通报显示，攻击者利用 `CoGUI` 等同类凭据钓鱼套件窃取券商与金融机构登录凭据后，直接接管受害人账户实施未授权资金转移（常见手法包括动用账户资金买入特定中国股票进行市场操控与获利了结）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体面向受害者的文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Magic Cat`（Darcula 底层套件）通信协议与反混淆特征**：
  * **Socket.IO 客户端加密协议**：前端引入 Node.js `crypto-js` 库并采用 `Rabbit` 流加密算法加密 `data` 载荷（Base64 解码后以 `"Salted_"` 开头），同步将消息类型与目标房间名以 MD5 哈希形式封装（例如 `"type": "824d02e7cf6ec64a44710b06ef8cfa0e"` 对应 `"sync-data"`，`"room": ["21232f297a57a5a743894a0e4a801fc3"]` 对应 `"admin"`），以此对抗中间人抓包审计；受害人每次打开钓鱼页加入默认房间，键入数据则实时流向 `"admin"` 房间。
  * **后端混淆与授权设计**：Node.js 后端使用开源 `JavaScript Obfuscator` 进行混淆，经 `synchrony` 工具反混淆后可见其内置完整的激活密钥签发服务（配置特定主机名即可激活隐藏菜单并记录所有请求激活的钓鱼服务器 IP）及一套特定 HTTP 请求参数免登录绕过逻辑。
* **`Lighthouse` / `Lucid` / `耗子系统` 源码与日志特征**：
  * **共享 C2 与关联证据**：`Lighthouse` 演示视频意外泄露测试后台与 C2 域名 `appexpress[.]top`（子域 `ceshi[.]appexpress[.]top`，关联邮箱 `ceshi@gmail[.]com`），前端 JS 文件 `index-D76-mPwS[.]js` 硬编码 20 余家澳大利亚及国际金融机构列表；`test-24[.]top` 下曾检出 `haozi[.]test-24[.]top` 子域，且耗子系统管理员同在王多余管理的 `laowangLiveGroup` 群组内。
  * **服务器弱配置泄漏**：Silent Push 在 9,270 个相关域名上捕获的暴露 JSON 日志包含“删除所有卡数据（Delete all card data）”与“导出所有卡数据（Export all card data）”等中文后台操作记录。
  * **面板演进**：`耗子系统` 早期亦使用 `'ZE-ADMIN'` 管理面板界面，并已迭代至零命令行远程自动装机模式。
* **`CoGUI` / `CoAceV` / `CoFish_Ws` 基础设施重叠特征**：
  * 公开报告数日后，`CoGUI` 开发者在网络通信中加入 `"coguicogui"` 字符串特征；三款套件不仅共享相似诱饵跳转逻辑（`www.a.com` / `www.b.com` / `www.c.com`），还共享近似 URL 路径结构（如 `CoGUI` 的 `/MoldWnfEpQOjMnhOpLnumth/help` 与 `CoAceV` 的 `/SmbdWnfEp7OjMnhEVdyubtCl/help`，以及三者均出现的 `/<随机串>.kumamoto-city[.]jp` 路径模式）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Netcraft: Out of the Shadows — 'darcula' iMessage & RCS Smishing (2024-03-27)](https://www.netcraft.com/blog/darcula-smishing-attacks-target-usps-and-global-postal-services)
  * [Netcraft: darcula-suite 3.0 Enables DIY Phishing of Any Brand (2025-02-20)](https://www.netcraft.com/blog/darcula-v3-phishing-kits-targeting-any-brand)
  * [mnemonic: Exposing Darcula & Magic Cat Backend (2025-05-04)](https://www.mnemonic.io/resources/blog/exposing-darcula-a-rare-look-behind-the-scenes-of-a-global-phishing-as-a-service-operation)
  * [Netcraft: Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands (2025-09-17)](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
  * [Silent Push: Smishing Triad Targets 121+ Countries & Pre-Loaded Digital Wallet Burner Phones (2025-04-10)](https://www.silentpush.com/blog/smishing-triad)
  * [Netcraft: Haozi's Plug-and-Play PhaaS ($280K+ USDT) (2025-05-29)](https://www.netcraft.com/blog/haozi-s-plug-and-play-phishing-as-a-service-has-facilitated-280-000-of-criminal-transactions)
  * [Proofpoint: Disruption Targets CoGUI, CoAceV, CoFish_Ws & YAM Store (2026-10-14)](https://www.proofpoint.com/jp/blog/threat-protection/disruption-targets-major-chinese-phishing-kits-japanese-focus)
