# [事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银

* **攻击类型**：凭据窃取（Credential Phishing）/ 高仿支付与快递钓鱼网页 / 加密即时通信（iMessage / RCS）链接激活绕过与移动网银覆盖劫持
* **活跃时间与地区**：2024 年 12 月至 2026 年 10 月持续活跃（本地 Android `TWINT` 假包捕获于 2024 年 12 月 14 日；NCSC/BACS 分别于 2025 年 8 月 26 日与 2026 年 10 月 20 日发布通报） · 瑞士（德语、法语、意大利语区用户） · 定量指标：瑞士国家网络安全中心（NCSC/BACS）2025 年第 34 周通报假包裹短信举报量显著激增；被仿冒的瑞士国民级支付应用 `TWINT` 覆盖瑞士超 500 万用户；RCS 恶意群聊单次可同时拉入包含受害者在内的 19 名成员（“dich und 18 anderen”）
* **涉事软件与样本**：
  * **被仿冒机构与支付平台**：瑞士邮政（`Swiss Post` / `Schweizerische Post`）、`DPD`（`DPD®`）、瑞士国民即时支付平台 `TWINT`、瑞士多家本地商业银行网银系统及失陷酒店预订/邮件系统
  * **投递通道**：Apple `iMessage`、Android 富通信服务（`RCS` 群聊，如命名群组 `'Post delivery info'`，发件号码含 `+63`、`+97`、`+91`、`+37` 等境外号段）、高仿酒店与快递官网（注册相似度域名克隆官网）、二手分类信息平台私聊链接与二维码
  * **本地关联实测样本（Android `Hook` 仿冒 `TWINT` 安装包）**：
    * 家族 / 包名：`Hook` / `com.ygkaxidkh.ffldaorgq`（应用显示名 `TWINT`，`4,738,967` 字节，无桌面图标 `launchers=0`，泄露 AOSP 测试钥签发，内置 HTML/JS 覆盖层资产）
    * SHA-256：`2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6`
    * 本地样本归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2da377529967_2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2da377529967c57c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（加密消息绕过过滤、二手/酒店场景精准投递）

* **行为序列与强迫交互**：
  1. **快递包裹通知诱饵（2025 年 8 月通报，重点针对 Apple 与 Android 用户）**：攻击者利用 Apple `iMessage` 与 Android `RCS` 端到端加密特性规避移动运营商的短信恶意链接扫描。在 Android 端利用 RCS 群聊自定义名称功能（如创建 `'Post delivery info'` 群聊并拉入 18 名其他用户），伪装成瑞士邮政或 DPD 官方投递通知，以“地址不完整无法投递”“需要本人签收”“12 小时内未修改将产生仓储费或销毁包裹”制造紧迫感；针对智能手机默认禁用陌生号码短信内超链接的防护机制，**专门诱骗用户回复 `'Y'` 触发系统信任机制从而激活钓鱼链接**（或引导直接复制链接粘贴至 Safari 浏览器）。
  2. **分类信息买家“Swiss Post 代收打款至 TWINT”诱饵（2026 年 10 月通报）**：诈骗分子在瑞士线上分类广告平台物色卖家，假扮意向买家提出希望通过 `Swiss Post` 提供的服务付款，随即向卖家发送虚假二维码或链接，谎称扫码或打开链接即可将货款直接收进卖家的 `TWINT` 账户。
  3. **失陷酒店预订系统“7.5% 现金返还至 TWINT”诱饵（2026 年 10 月通报）**：攻击者先攻陷酒店预订或邮件系统获取真实住客姓名、邮箱、入住日期及酒店详情，随后注册高仿域名并克隆酒店官网，向新老住客发送高度个性化的邮件，谎称其已付款的住宿可领取 **7.5% 现金返还（Cashback）** 并直接退回 `TWINT` 账户。
* **真实诱骗原话 / 界面文案**：

> **【iMessage 仿冒 DPD 与瑞士邮政短信原文（Swiss NCSC 2025w34 披露截图原话）】**
> * `DPD®` 变体：`"DPD® Umbuchung von Lieferabrufen. Wir haben versucht, Ihr DPD-Paket am 8. Juli zuzustellen, konnten Sie aber nicht erreichen, so dass die Zustellung nicht möglich war. Ihr Paket muss von Ihnen persönlich unterschrieben werden. Bitte folgen Sie den nachstehenden Schritten, um die Zustellung zu verschieben."`（“DPD® 派送改期通知。我们尝试于 7 月 8 日派送您的 DPD 包裹，但未能联系到您导致无法投递。您的包裹必须由您本人签收。请按以下步骤改期派送。”）
> * 瑞士邮政变体：`"am 24.Juli. haben wir versucht, Ihr Schweizer Post Paket zuzustellen. Leider konnten wir Sie persönlich nicht erreichen und das Paket benötigt eine Unterschrift bei der Übergabe. Deshalb konnte die Zustellung nicht abgeschlossen werden. Bitte vereinbaren Sie jetzt einen neuen Zustelltermin."`（“7 月 24 日我们尝试派送您的瑞士邮政包裹。遗憾的是未能联系到您本人，且包裹交付时需要签字，因此未能完成投递。请立即预约新的派送时间。”）
> * **强制绕过系统禁链指令**：`"Antworte einfach mit ‚Y‘, schließe die SMS und öffne sie neu – dann wird der Link aktiviert. Falls er nicht klappt, kopier den Link und füg ihn direkt in Safari ein"`（“只需回复 ‘Y’，关闭短信再重新打开——链接就会被激活。如果不起作用，请复制链接并直接粘贴到 Safari 中。”）
> * 截止日期施压：`"Wichtiger Hinweis: • Ihr Paket wird in unserem lokalen Lager bis zum 27. Juli aufbewahrt."`（“重要提示：您的包裹将在我们当地仓库保留至 7 月 27 日。”）
>
> **【Android RCS 群聊仿冒瑞士邮政原文（Swiss NCSC 2025w34 披露截图原话）】**
> * 群聊系统横幅与正文：`"[Schweizerische Post] Die Schweizerische Post – Zustellbenachrichtigung. Sehr geehrte Kundin, sehr geehrter Kunde, Ihr Paket konnte wegen unvollständiger Adressangaben nicht zugestellt werden. Es liegt heute am Paketpunkt und wartet auf Ihre Rückmeldung. Bitte aktualisieren Sie Ihre Adresse innerhalb von 12 Stunden, um eine Rücksendung zu vermeiden. Sollte keine Aktualisierung erfolgen, fallen Lagergebühren an."`（“[瑞士邮政] 瑞士邮政投递通知。尊敬的客户，由于地址信息不完整，您的包裹无法投递……请在 12 小时内更新您的地址以避免退回。若未更新将产生仓储费。”）
> * 销毁免责威慑：`"Die von Ihnen gekauften Waren sind im Sortierzentrum gestrandet, vor allem wegen der abnormalen Informationen der Empfängeradresse, und die Bestellung kann nicht erfolgreich unterzeichnet werden. Bitte nehmen Sie die Änderung innerhalb von 12 Stunden vor ... Haftungsausschluss: Das Sortierzentrum ist nicht in der Lage, langfristige Lagerungsdienste anzubieten, und wir sind nicht verantwortlich für den späteren Verlust oder die Zerstörung des Pakets, wenn Sie es versäumen, die Adressdaten zu ändern!"`（“您购买的商品滞留在分拣中心……请在 12 小时内进行修改……免责声明：分拣中心无法提供长期仓储服务，若您未能修改地址信息，对包裹后续丢失或销毁概不负责！”）
>
> **【酒店返现与二手收款诱饵文案（Swiss NCSC 2026w42 披露）】**
> * 酒店克隆网页显示 7.5% 房费返现（`"7.5% cashback"`）优惠，引导受害者点击 `"claim"`（“领取”）并选择将款项直接打入其 TWINT 账户。
> * 分类信息卖家诈骗中，假买家声称将通过瑞士邮政服务付款，并发送二维码或链接供卖家直接收款至 TWINT 账户。

![阶段 1 实景（报告原图）：Apple iMessage 仿冒 DPD 与瑞士邮政包裹派送通知，引导用户回复 Y 重新打开短信以激活被系统禁用的钓鱼链接](../../assets/report_screenshots/p2_cred/www-bacs-admin-ch-db2c507b3c_3f0bf981.png)

![阶段 1 实景（报告原图）：Android RCS 仿冒瑞士邮政投递通知，利用 19 人群聊与 12 小时倒计时仓储费及销毁免责声明制造紧迫感](../../assets/report_screenshots/p2_cred/www-bacs-admin-ch-db2c507b3c_b66a9dba.png)

#### 阶段 2：诱导进入与克隆网站/恶意包分发

* **行为序列与强迫交互**：
  1. **高仿官网落地页（Web 链路）**：受害者回复 `'Y'` 激活链接或扫描二维码后，进入做工逼真的仿冒网站（高仿瑞士邮政/DPD 包裹改派页、克隆酒店返现页或 TWINT 收款确认页）；在返现/收款链路中，页面提供 `"TWINT"` 收款选项并要求受害者先从银行列表选择自己的开户银行。
  2. **侧载仿冒 `TWINT` 恶意 APK（Android `Hook` 链路）**：在关联的移动端恶意软件攻击链路中（如样本 `2da377529967`），受害者被诱导下载安装伪装为国民支付应用 `"TWINT"` 的恶意安装包 `com.ygkaxidkh.ffldaorgq.apk`（`4,738,967` 字节），该安装包安装后隐藏桌面入口图标（`launchers=0`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立的跳转中间页文字（主要承接阶段 1 的返现领取 `"claim"` 与包裹改派按钮）。

#### 阶段 3：端内强迫交互、卡密/网银凭据与 2FA 实时劫持

* **行为序列与强迫交互**：
  1. **假快递页套取信用卡与个人信息**：打开仿冒瑞士邮政或 DPD 官网后，页面以支付极小额度的“重新派送费（redelivery fee）”为由，要求受害者填写信用卡卡号、有效期、安全码等完整银行卡信息与个人身份资料。
  2. **TWINT 银行选择与网银双因素认证同步中继**：受害者在假酒店返现或假 Swiss Post 收款网页选择所属银行后，被跳转至高仿对应银行的网银登录页并输入网银账号密码。攻击者立即在后台同步尝试登录受害者真实网银账户；为突破银行双因素认证（2FA），钓鱼网页通过虚假返现/收款进度拖住受害者，当真实银行触发二次确认时，钓鱼页以虚假理由要求受害者批准登录弹窗、输入短信确认码，或甚至要求受害者使用实体银行读卡器（Card reader）生成验证码报给假冒“客服人员”。
  3. **Android 恶意 `TWINT` 抢占默认短信应用并触发覆盖层**：在关联实样 `Hook`（`2da377529967`）中，应用冷启动后直接弹出系统对话框要求将假冒 `TWINT` 设为默认短信应用（拦截短信验证码），并诱导开启无障碍服务、设备管理器与通知监听权限，待用户打开瑞士本地银行或正版 TWINT 时在顶层叠加高仿 WebView 登录页窃取 PIN 与卡密。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Swiss NCSC 2025w34 / 2026w42 披露）】**
> * 假包裹页面以“支付小额重新派送费（small redelivery fee）”为借口索取信用卡号与个人资料。
> * 假银行登录与 2FA 页面在受害者提交网银凭据后继续呈现虚假退款流程，当后台真实网银触发二次认证时，以核验退款/收款为由诱导受害者批准登录请求、填入短信确认码，或使用读卡器生成校验码并转交所谓“客服人员”。
>
> **【本地实测 Android `Hook` 样本实拍系统授权框原话（SHA-256 `2da377529967`）】**
> * `"Set TWINT as your default SMS app?"`（“将 TWINT 设为您的默认短信应用吗？”）→ 选项 `"Messages"` / `"TWINT"` → 按钮 `"Cancel"` / `"Set as default"`

![阶段 3 实景（本机实拍）：Android Hook 样本 2da377529967 实测运行界面，伪装国民支付 TWINT 诱导用户将其设为默认短信应用以截获银行与 TWINT 验证码](../../assets/samples/android/2da377529967_emu_step1.png)

#### 阶段 4：窃密、TWINT 绑定手机篡改与网银盗刷

* **行为序列与强迫交互**：
  1. **接管 TWINT 账号绑定手机号**：获取网银登录凭据与 2FA 授权后，诈骗分子的首要目标是修改受害者 `TWINT` 账户关联的手机号码，从而将整个 TWINT 钱包控制权转移至攻击者设备。
  2. **网银直接欺诈转账与信用卡盗刷**：同时利用接管的网银会话直接发起欺诈性转账付款，或利用假快递页套取的信用卡信息进行盗刷变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向受害者展示的额外界面话术（资金与账号控制权在后台完成转移）。

---

### 真实样本静态逆向与代码对抗特征

* **Android `Hook` 仿冒 `TWINT` 实样特征（SHA-256：`2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6`）**：
  * **高危品牌与随机包名背离**：应用显示名称直指瑞士国民支付应用 `TWINT`，但包名使用随机字符串 `com.ygkaxidkh.ffldaorgq`，且由泄露的 AOSP 测试密钥签发。
  * **零桌面图标隐身与高危权限/资产组合**：安装包未声明标准桌面启动器入口（`launchers=0`），通过抢占默认短信应用（实机弹窗实证 `Set TWINT as your default SMS app?`）与高敏系统组件权限隐藏后台，并在包内预置 2 份用于动态渲染钓鱼界面的 HTML/JS 资产，配合远端指令完成目标金融应用前台覆盖劫持。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Week 42: New hotel booking phishing scam targets TWINT accounts - NCSC/BACS](https://www.bacs.admin.ch/en/26w42-en)
  * [Week 34: Phishing text messages about fake parcel notifications - NCSC/BACS](https://www.bacs.admin.ch/en/25w34-en)
* **真实下载样本**：
  * MalwareBazaar 捕获样本（`Hook` 仿冒 `TWINT`）| SHA-256：`2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2da377529967_2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip`
  * 本地解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2da377529967c57c.apk`
