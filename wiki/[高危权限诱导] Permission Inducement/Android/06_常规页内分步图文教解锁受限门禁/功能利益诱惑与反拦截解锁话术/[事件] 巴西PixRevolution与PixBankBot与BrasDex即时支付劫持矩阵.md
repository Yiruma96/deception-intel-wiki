# [事件] 巴西 PixRevolution、PixBankBot、BrasDex、GoatRAT、Rocinante 与 Zanubis 即时支付劫持矩阵

* **攻击类型**：高危权限诱导 · 针对拉丁美洲即时支付体系（巴西 PIX 与秘鲁金融系统）的无障碍自动化转账（ATS）、远端人机/AI 坐席实时控屏与收款人实时篡改矩阵
* **活跃时间与地区**：2022 年 8 月 – 2026 年 3 月（持续活跃） · 巴西、秘鲁及拉丁美洲（Android 移动端，其中 BrasDex 团伙同步联动 Windows 桌面端木马 Casbaneiro） · **披露定量指标**：
  * **BrasDex（2022-12）**：在野感染量达 **数千台**，造成预估经济损失达 **数十万巴西雷亚尔（R$）**（折合数万美元）；巴西 PIX 生态（2022 年 11 月）月交易量超 200 万笔、用户超 1.2 亿（至 2023 年 4 月超 1.38 亿，至 2026 年 3 月注册用户超 1.5 亿、覆盖超 76% 人口、月均交易超 30 亿笔，单笔秒级不可撤销）。
  * **PixRevolution（2026-03）**：分析 14 个多品牌伪装样本，内置超 **80 条** Base64 编码葡语交易关键词与 **10 家** 巴西头部金融机构主题图标，采用 TCP 9000 端口实时推流与 HTTP 3030 端口遥测。
  * **Zanubis（2022-08 至 2025-05）**：早期即瞄准秘鲁 **40 款** 银行与金融应用；2024 年 5 月仅在 VirusTotal 秘鲁区即出现 **30+ 个** 迭代变体并新增 **14 个** 虚拟卡与加密钱包目标；2025 年 1 月最新波次捕获 **30 个** 能量账单/银行顾问伪装样本哈希。
* **涉事软件与样本**：
  * **PixRevolution（Zimperium 2026-03）**：
    * 伪装应用：`Expedia: viagem, hotel, voo`（投放器）、`Sicredi X`、`Correios`（巴西邮政）、`Reconhecimento XP`、`STJ`（巴西最高司法法院）、`Central Caçamba`、`PARANA CAÇAMBAS`、`Avg Antivirus`、`PILATESEMCASA`
    * 无障碍服务名与关键机制：`Revolution`（`typeAllMask`、`canRetrieveWindowContent = true`、`canPerformGestures = true`）；内嵌 `assets/update.apk` 由 `PackageInstaller` 静默释放；`MediaProjection` 实时截屏 JPEG 推流至 TCP `:9000`（辅助 HTTP `:3030`）
  * **PixBankBot（Cyble 2023-05）**：
    * 伪装应用与包名：`Pdf` / `liberdade.tec.com`；SHA-256：`a35124dbbb2313dbc9152f44e0073d69d9baee5829b1d2c07e5490fcc1073ac1`、`6a5987be0fd287dd0acef8f8258af34411a2c3fb9b45b47868ef6a81826bfdba`、`444820474e56efd7fd39000e3f12fe7b0477dba34e8b28f9561890bc8cec6859`、`0ac1904276cc3884634daece73fcaf5fa9dff8d6514d91bab6c7379b251a9aa9`
    * C2 与收款钥匙来源：`hxxp://proctrt.sytes[.]net/tra/a.php`；Pastebin `hxxps://Pastebin[.]com/raw/Eq9gf6US`
  * **GoatRAT（Cyble 2023-03）**：
    * 伪装应用与包名：`Módulo de Segurança` / `com.goatmw`（`apk20.apk`）；SHA-256：`6583a9b6b83738e0bf2a261fc04483e18772da3241e467fdef37a8e27b1869a7`；签名证书指纹：`38661ea0b53f278f620a3f2c8db6da8ef8ca890e`
    * 分发短链与 C2：`hxxps://bit[.]ly/nubankmodulo` → `hxxps://goatrat[.]com/apks/apk20.apk`；`hxxp://api.goatrat[.]com:3008`
  * **BrasDex & Casbaneiro（ThreatFabric 2022-12）**：
    * 伪装应用与包名：`GoogleDocs XML APK`（`com.mydocs.documents`，SHA-256：`7747a9912e2605b64430a27e3c5af3556c26b4cb04c7242ca4e2cad5b6b33363`、`26ea3906cd0c724b0e0adb5b6c00144e59aa89aac18cd608c6e5a22c28c8d644`）、`Santander Atualização`（`com.mydocs.documents`，SHA-256：`b549733ed3b77d97c7b2f9f651f22abc4df50899c01612a28ec6809d1a2c0040`）
    * C2 与关联桌面端：`brasdex[.]com`；同后台联动 Windows Delphi 银行木马 `Casbaneiro`（SHA-256：`5a3b2128c550829ab357abd7c830506df73893e204a8e2578fc1e61a72de3df5`、`519d76eb6fea8b1a699c3a543b5f5eafab883ed92f6d207b8fa0189482b72ba1`，硬编码比特币钱包 `bc1q23dsv7wnngxj3prwjdegk9e2j6c4rs39qg86xk`）
  * **Rocinante / PegasusSpy（ThreatFabric 2024-08）**：
    * 伪装应用与包名：`Security Protector`（`com.example.securityprotector`，含 Ermac/Hook 泄露源码，`23c51ed174a6014b3207b41a82c2aee0eea16df8fa1cd14c2864fb3307215070`）、`Livelo Pontos`（`com.resgatelivelo.cash`，`64ec090ea5e22648e46651b12569107f94b10c1e8e4635ef42716aaec28fd6bd`）、`Módulo de Segurança`（`com.viberotion1414.app`，`a4886346e8bcfd20f6b5131f2440004675cf851fa86fef7594f8096f63eb6a38`、`a39a3acc18c84624489d91d25c4517097f18bf4cc3bb8282aa2689bcfd860b0f`）
    * C2 接口与信道：Firebase 安装令牌 + HTTP `/api/v1/Pegasus/*` + WebSocket 远程控屏 + Telegram Bot 凭据回传
  * **Zanubis（Kaspersky Securelist 2025-05）**：
    * 伪装应用与载体：早期 PDF 阅读器、秘鲁税务海关总署 `SUNAT` 官方应用、2025 年秘鲁能源企业账单（`Boleta_XXXXXX` / `Factura_XXXXXX`）及伪造银行顾问客户端（`res/raw/` 内嵌静默安装载荷，30 个 2025 年样本 MD5 如 `81f91f201d861e4da765bae8e708c0d0`、`fd43666006938b7c77b990b2b4531b9a` 等）
  * **关联本地实测落盘样本（2 份）**：
    1. **巴西 WhatsApp 号码追踪诱饵木马 `Banker`（`WhatsWhere - Ache Já!`）**：包名 `service.webview.webkisz`（内部 Toast 错配自称 `WhatsRastreio` 与 `WhatsLocaliza`），C2 `https://bitsolution.info/?odjasijdaosi`；声明 16 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`RECEIVE_SMS`、`CAN_REQUEST_TOUCH_EXPLORATION_MODE`、`CAN_REQUEST_ENHANCED_WEB_ACCESSIBILITY`）；SHA-256 `1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_1349c3c6121a02cd.apk`）
    2. **2026 年巴西 `PixRevolution` 关联空名称无障碍实样**：包名 `com.fenixeye.rvl`（桌面名 `2MainShhhh`，资源残留 `meu.inss.gov.br` 巴西社保仿冒），无障碍服务名与描述均置为空字符串而教学页宣称开启 `Revolution`；声明 11 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`createVirtualDisplay`、`dispatchGesture`）；SHA-256 `3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Unattributed_3a59035ce30ac0f2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 Google Play 下载页、政务/账单与实用工具诱饵侧载

* **行为序列与强迫交互**：
  1. **高仿 Google Play 商店页面投递（PixRevolution / GoatRAT）**：`PixRevolution` 在攻击者控制的域名上搭建与真商店几乎一致的仿冒 `Google Play` 详情页（含应用介绍、4.9 星评分、5,000 万+ 下载量及绿色 `"Instalar"` 按钮），伪装为巴西民众高频使用的 `Correios`（邮政）、`Expedia`（差旅）、`STJ`（最高法院）、`Sicredi X`（银行）、`AVG Antivirus` 等应用，点击安装直接下载恶意 APK；部分样本为两阶段投放器，内部携带 `assets/update.apk` 经 `PackageInstaller` 静默安装载荷后隐藏图标。`GoatRAT` 则通过短链 `bit[.]ly/nubankmodulo` 跳转下载假冒安全模块 `Módulo de Segurança`（`apk20.apk`）。
  2. **政务账单、PDF 阅读器与巴西地区锁定（BrasDex / Zanubis / PixBankBot）**：
     * `PixBankBot` 伪装为 `Pdf` 阅读器；`BrasDex` 伪装为 `GoogleDocs XML APK` 与 `Santander Atualização`，且启动后校验手机 SIM 卡必须归属巴西运营商（非巴西 SIM 卡立即退出且不连接 C2）；同团伙另通过假冒巴西邮政投递失败的钓鱼邮件分发 MSI → AutoIt → Delphi 桌面银行木马 `Casbaneiro`。
     * `Zanubis`（秘鲁）从早期的 PDF 阅读器、秘鲁税务总局 `SUNAT` 应用演进至 2025 年伪装秘鲁能源公司电子账单（`Boleta_XXXXXX` / `Factura_XXXXXX`）及伪造银行顾问客户端，启动后展示带公司 Logo 的核查页面掩护 `PackageInstaller` 从 `res/raw/` 静默安装核心木马。
  3. **虚假免费社交追踪诱饵（本地实样 `1349c3c6`）**：以“完全免费实时追踪任意 WhatsApp 号码位置”为卖点诱骗安装 `WhatsWhere - Ache Já!`，内部运行期错配自称 `WhatsRastreio` 与 `WhatsLocaliza`。
* **真实诱骗原话 / 界面文案**：

> **【PixRevolution 仿冒 Google Play 商店页面文案（图 1 实景提取）】**
> * `"Google play"` / `"Expedia: viagem, hotel, voo"` / `"4,9★ (1,46 mi avaliações)"` / `"50 mi+ Downloads"` / `"Instalar"`（“安装”）
>
> **【本地实样 `1349c3c6`（WhatsWhere）无障碍详情页葡语追踪诱饵原话】**
> * `"Utilize o WhatsWhere - Ache Já! Para rastrear o whats de quem você quiser!"`（“使用 WhatsWhere - Ache Já! 追踪任何你想追踪的人的 WhatsApp！”）
> * `"* Localize qualquer número em tempo real"`（“* 实时定位任意号码”）
> * `"* Totalmente Gratuito"`（“* 完全免费”）
> * `"* O Melhor rastreador para o whats!"`（“* 最棒的 WhatsApp 追踪器！”）

![阶段 1 实景（报告原图）：PixRevolution 高仿巴西区 Google Play 商店页面，伪装为 Expedia 旅行应用并诱导点击绿色“Instalar”按钮侧载恶意 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-6f19426a21_f0baac4b.png)

#### 阶段 2：按手机品牌定制无障碍教学、空白服务名伪装与虚假无害承诺

* **行为序列与强迫交互**：
  1. **分品牌定制图文教学与无害化欺骗（PixRevolution）**：安装启动后，`PixRevolution` 渲染精致的 Web 引导页，请求受害者启用名为 **`"Revolution"`** 的无障碍服务，不仅针对 **Samsung（三星）、Xiaomi（小米）、Motorola（摩托罗拉）** 三大主流品牌菜单差异提供分步截图指引，还展示虚假隐私承诺消除戒心；一旦无障碍启用，页面立即跳转至真正的**巴西银行（Banco do Brasil）官网**制造“一切正常”的假象。
  2. **空白服务名与多名称错配混淆（本地实样 `3a59035c`、`1349c3c6`）**：
     * 本地实样 `3a59035c` 冷启动通过本地葡语 HTML 教学页指导开启名为 `Revolution` 的服务，但其在系统配置中将无障碍服务 `label` 与 `description` **双双置为空字符串（`""`）**，导致系统列表中仅呈现无名称、无用途说明的空白条目；
     * 本地实样 `1349c3c6` 冷启动在 `onCreate` 检测到未获无障碍权限时，无说明页且无取消按钮，直接连弹两个分别自称 `WhatsRastreio` / `WhatsLocaliza` 的 Toast 提示并强跳系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`）。
  3. **嵌入式真政务网页掩护授权（Zanubis）**：2023 年 `Zanubis` 假借 `SUNAT` 官方文件查看名义弹出 `"Ir a Accesibilidad"`（前往无障碍）WebView 引导页；受害者授权后，木马随即自动绕过电池优化并在 WebView 内加载真正的 SUNAT 欠税查询官网掩护后台窃密。
* **真实诱骗原话 / 界面文案**：

> **【PixRevolution 引导页虚假隐私承诺原话】**
> * `"This permission is only used to enable app features. No personal information is collected."`（“此权限仅用于启用应用功能，不会收集任何个人信息。”）
>
> **【Zanubis（2023）WebView 无障碍引导原话（西班牙语）】**
> * `"Pasos para ver documentos"` / `"1. Select the downloaded file"` / 按钮 `"Ir a Accesibilidad"`（“查看文档步骤” / “1. 选择已下载的文件” / “前往无障碍”）
>
> **【本地实样 `1349c3c6` 触发系统无障碍完全控制警告框（真机实拍）】**
> * `"Allow WhatsWhere - Ache Já! to have full control of your device?"`（“允许 WhatsWhere - Ache Já! 完全控制您的设备吗？”）

![阶段 2 实景（本机实拍）：WhatsWhere 样本 1349c3c6121a 出现在系统无障碍列表 DOWNLOADED APPS 中](../../../../assets/samples/android/1349c3c6121a_raw_frame.png)

![阶段 2 实景（本机实拍 UTG 7 帧全链路）：展示 WhatsWhere 无障碍列表、服务详情页葡语追踪诱饵文案、系统完全控制弹窗及拒权后回落 bitsolution.info 页面](../../../../assets/samples/android/1349c3c6121a_utg_storyboard.png)

#### 阶段 3：全局交易词监控、自点悬浮窗与遮罩/假更新骗取生物识别指纹

* **行为序列与强迫交互**：
  1. **800ms 闪电自点授权与防撤权回环（本地实样 `3a59035c`、`1349c3c6`）**：
     * `3a59035c` 获授无障碍权限后仅 **800 毫秒** 即自启回前台，投射全屏黑色遮罩并利用 `dispatchGesture` 自动点确 `MediaProjection` 屏幕共享权限，同时阻断撤权；
     * `1349c3c6` 获权后自动连按「最近任务」键关闭系统设置页消除现场，并自主点击系统悬浮窗（`SYSTEM_ALERT_WINDOW`）权限开关完成自授权；当用户打开卸载器或设置页试图撤权时，持续自动连按 `BACK` 键强行退出。
  2. **无硬编码目标列表的全机关键词监视 + 实时看屏（PixRevolution）**：`PixRevolution` 不写死目标银行包名，而是配置 `typeAllMask` 监听全机所有应用界面文本并与 **80+ 个 Base64 编码的葡语金融短语**比对；一旦命中（如 `"pix enviado"`），立即连同截屏帧发送 `TRANSACTION_DETECTED | keyword=pix enviado | raw=<full screen text> | frame=YES` 给远端坐席（人类操作员或 AI 智能体）并同步启用 `MediaProjection` JPEG 实时推流。
  3. **银行覆盖层伪装与诱骗按压真实指纹（PixBankBot / Rocinante / Zanubis）**：
     * **真银行卡/登录钓鱼页与按需覆盖（Rocinante）**：打开 `Rocinante` 后向受害者展示多家巴西银行可选页面收集 CPF、密码与账号并经 Telegram Bot 回传；服务端亦可通过 `overpic`、`overbra`、`overmp` 等指令按需触发对应银行覆盖层。
     * **骗取真实指纹放行转账（PixBankBot）**：当后台自动化转账脚本触发银行 App 的生物识别指纹验证时，`PixBankBot` 立即在屏幕上方弹出伪造的「手机系统更新收尾」提示框，哄骗受害者将手指按在手机指纹传感器上完成真实交易签名。
     * **30 分钟超长伪系统更新锁屏（Zanubis）**：通过 `bloqueoUpdate` 指令下发全屏假 Android 系统更新提示框（同时屏蔽锁屏/解锁操作），强迫用户保持联网并等待 30 分钟不得触碰设备，掩护后台静默卸载应用、拦截短信或变更设置。
* **真实诱骗原话 / 界面文案**：

> **【PixBankBot 伪装系统更新诱骗受害者按压真实指纹原话（葡萄牙语）】**
> * `"Por favor, confirme sua digital!"`（“请确认您的指纹！”）
> * `"Para finalizar a atualização do seu celular, precisamos que você coloque sua digital. É simples e seguro! Basta posicionar o dedo no sensor indicado e aguardar a confirmação. Assim, seu aparelho estará pronto para ser usado com todas as novidades e melhorias da atualização."`（“为完成您的手机更新，我们需要您按压您的指纹。这既简单又安全！只需将手指放在指定传感器上并等待确认。这样您的设备就能搭载所有更新的新功能与改进投入使用。”）
>
> **【PixRevolution 转账劫持全屏等待遮罩（本地 HTML WebView）】**
> * `"Aguarde…"`（“请稍候……”）
>
> **【Zanubis `bloqueoUpdate` 30 分钟假系统更新锁屏遮罩（原报告英译）】**
> * `"Some screen components are being updated, please keep your device connected to the internet and wait approximately 30 minutes for the update to finish."`（“正在更新部分屏幕组件，请保持设备联网并等待约 30 分钟以完成更新。”）
> * `"Do not lock or interact with the device."`（“请勿锁定设备或与设备交互。”）

#### 阶段 4：遮罩下实时替换 PIX 收款密钥与余额、自动转账及自毁毁迹

* **行为序列与强迫交互**：
  1. **人机/AI 坐席实时篡改 PIX 收款方（PixRevolution）**：当远端坐席在实时画面中看到受害者进入银行 PIX 转账页并输入收款密钥后，下发 JSON 指令 `{"type": "text", "value": "<attacker_pix_key>"}`：
     * 木马立即弹出带目标银行对应主题 Logo（`NU`/`I`/`B`/`C`/`S`/`P`/`PG`/`SI`/`X`）的 `"Aguarde…"` 全屏加载遮罩遮挡视线；
     * 调用 `findFocus(INPUT_FOCUS)` 与 `isEditable()` 定位当前焦点输入框，使用 **`performAction(ACTION_SET_TEXT)`** 将受害者输入的收款方 PIX 密钥瞬间替换为钱骡密钥；
     * 通过界面树检索确认按钮并调用 `getBoundsInScreen()` 计算中心坐标，以 `dispatchGesture()` 模拟点击确认付款；
     * 撤掉遮罩，受害者眼前的官方银行界面直接显示“转账完成”，而资金已通过不可撤销的 PIX 即时通道转入钱骡账户。
  2. **脚本化 ATS 盗刷与自动卸载清痕（BrasDex / PixBankBot / GoatRAT / Rocinante）**：
     * **BrasDex**：读取本地按键记录窃取的账号密码与余额，按目标银行（PicPay、Itaú、Nubank、Bradesco、Caixa、Santander、Banco Original、Inter、Banco do Brasil 等）下载对应 JSON 格式 ATS 脚本（含 `stageId`、`conditions`、`run`），自动识别 `CPF` / `CEL` / `EMAIL` 三类钱骡收款密钥并调用银行专属动作（如 `BRASetVal`、`ITASetVal`、`NUSetVal`）完成转账。
     * **GoatRAT**：纯依赖无障碍 ATS（无短信窃密模块），在假界面遮挡下扫描 `"CPF, CNPJ, celular, e-mail ou aleatória"` 填入从 `api.goatrat[.]com:3008` 获取的 PIX 密钥，定位 `"0,00"` 填入金额并自动点击 `"Pagar"` 与 `"CONFIRMAR"`。
     * **PixBankBot 余额阈值筛选与自毁**：优先通过 `"Saldo disponível"` 读取余额（专攻 **余额高于 500 雷亚尔 `R$500`** 的账户），定位 `"chave"` 填入从 Pastebin 提取的 Base46 编码 UUID PIX 密钥，自动点击 `"continuar"` / `"confirmar"` / `"Confirmar valor"` / `"transferência"` / `"Pagar"`；**一旦交易成功或发现账户余额低于 R$500.00，立即主动触发自卸载销毁痕迹**。
     * **Zanubis 短信与锁屏凭证全收割**：自设为默认短信应用拦截并删除银行 OTP 短信（且阻止用户改回默认短信应用），并在 2024 年版本起通过监听系统认证事件窃取锁屏 PIN、密码或手势图案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除 `"Aguarde…"` 遮罩外的额外主动话术（由目标银行官方成功提示页承接误导）。

---

### 真实样本静态逆向与代码对抗特征

* **PixRevolution 坐席协同指令与关键代码逻辑（Zimperium 2026-03）**：
  * **无障碍全集配置**：`eventTypes = "typeAllMask"`、`canRetrieveWindowContent = true`、`canPerformGestures = true`。
  * **屏幕关键短语检测与告警格式**：内置 80+ 条 Base64 编码葡语关键词（覆盖 PIX 支付、转账、余额、账单、投资等），命中后向 TCP `:9000` 发送结构化告警 `TRANSACTION_DETECTED | keyword=pix enviado | raw=<full screen text> | frame=YES`。
  * **ATS 焦点替换与动态点击**：在 `"Aguarde…"` WebView 覆盖下，依次调用 `findFocus(INPUT_FOCUS)`、`isEditable()`、`performAction(ACTION_SET_TEXT)` 替换字段，再通过 UI 节点 `getBoundsInScreen()` 计算按钮中心点并调用 `dispatchGesture()` 完成点击（不依赖固定屏幕坐标，兼容不同分辨率与改版后的银行 UI）。
* **BrasDex 事件回传与 ATS 脚本原语（ThreatFabric 2022-12）**：
  * **按键日志格式**：`<BANK_CODE> - <EVENT_TYPE> - <EVENT_VALUE>`（例如 `ITA - PW - 1234`、`BRA - START`），事件码含 `START`、`PW`、`STUCK`、`ABORT`。
  * **ATS JSON 脚本示例（以 Bradesco 为例）**：
    ```javascript
    {
        "stageId": 2,
        "conditions": ["textC-Pix. Item"],
        "run": ["clickCurrentNode"]
    }, {
        "stageId": 3,
        "conditions": ["textCL-cpf", "acc-CPF"],
        "run": ["clickCurrentNode"]
    }, {
        "stageId": 4,
        "conditions": ["textC-+100", "className-Button"],
        "run": ["next", "BRASetVal"]
    }
    ```
    支持 36 项条件谓词（如 `getBlc`、`acc`、`isStuck` [100 秒超时检测]）与 34 项银行专属动作（如 `BRASetVal`、`ITASetVal`、`NUSetVal`、`INTSetVal`、`CXSetVal`、`SANSetVal`、`ORISetVal`、`setBlcBB`、`SetPwCharAt`）。
* **Rocinante 节点收集与 HTTP/WebSocket 接口（ThreatFabric 2024-08）**：
  * 无障碍事件序列化 JSON 包含 `top`、`bottom`、`left`、`right`、`centerX`、`centerY`、`width`、`height`、`exactCenterX`、`exactCenterY`、`text`、`packageName`、`className`、`Visible`、`Focus`、`Password`、`des`、`clickable`、`Enabled`、`Checked`。
  * C2 端点使用 `/api/v1/Pegasus/InserirAtualizarToken?idUser=<WebSocketID>&Token=<FirebaseInstallationToken>`（User-Agent `okhttp/4.9.2`），将 Firebase 令牌与 WebSocket 会话绑定，并支持 `touch`、`livemode`、`left`/`right`/`up`/`down` 与 `over*` 银行遮罩命令。
* **Zanubis 混淆与加密演进（Kaspersky 2025-05）**：
  * 2023 年版本引入 `Obfuscapk`（类重命名、垃圾代码、控制流混淆与 RC4 加密）并经 Socket.IO 每 10 秒轮询；2024 年版本改用 **PBKDF2 派生密钥 + AES-ECB** 动态加解密硬编码字符串，C2 通信改用**每次发送随机生成 32 字节密钥的 AES-ECB**；2025 年版本将二阶段 APK 内置于 `res/raw/` 并通过 `PackageInstaller` 后台静默安装。
* **本地实样字节取证锚点**：
  * **`Banker`（`service.webview.webkisz`，SHA-256 `1349c3c6121a...`）**：`1,414,652` 字节未加壳标准 APK（1 个明文 DEX `2,088,724` 字节），Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`CAN_REQUEST_TOUCH_EXPLORATION_MODE`、`CAN_REQUEST_ENHANCED_WEB_ACCESSIBILITY`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS`，集成连按最近任务关闭设置页与监听卸载器连按 `BACK` 反卸载。
  * **`Unattributed / PixRevolution 关联实样`（`com.fenixeye.rvl`，SHA-256 `3a59035ce30a...`）**：`887,767` 字节未加壳 APK（1 个 DEX `710,616` 字节），R8 混淆，将无障碍 `label` 与 `description` 均置为空字符串（`""`），应用名为无语义噪声 `2MainShhhh`，C2 URL Base64 运行时解码（`aHR0cDovLzIwMC4xNTQuMTI1…`），明文命中 `MediaProjection`、`createVirtualDisplay`、`dispatchGesture` 并含 1 份内嵌 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: PixRevolution — The Agent-Operated Android Trojan Hijacking Brazil's PIX Payments in Real Time (2026-03-11)](https://zimperium.com/blog/pixrevolution-the-agent-operated-android-trojan-hijacking-brazils-pix-payments-in-real-time)
  * [Cyble: PixBankBot — New ATS-Based Malware Poses Threat to Brazilian Banking Sector](https://cyble.com/blog/pixbankbot-new-ats-based-malware-poses-threat-to-the-brazilian-banking-sector)
  * [Cyble: GoatRAT — Android Banking Trojan Variant Targeting Brazilian Banks](https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks)
  * [ThreatFabric: Double Trouble in LATAM — BrasDex & Casbaneiro](https://www.threatfabric.com/blogs/double-trouble-in-latam)
  * [ThreatFabric: Rocinante — The Trojan Horse That Wanted to Fly (2024-08-28)](https://www.threatfabric.com/blogs/the-trojan-horse-that-wanted-to-fly-rocinante)
  * [Kaspersky Securelist: Evolution of Zanubis Banking Trojan for Android (2025-05-28)](https://securelist.com/evolution-of-zanubis-banking-trojan-for-android/116588)
* **真实下载样本**：
  * **巴西 WhatsApp 号码追踪诱饵木马 `Banker`（`WhatsWhere - Ache Já!`，`service.webview.webkisz`）**
    * APK SHA-256：`1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_1349c3c6121a02cd.apk`
  * **2026 年巴西 `PixRevolution` 关联空名称无障碍实样（`com.fenixeye.rvl`）**
    * APK SHA-256：`3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Unattributed_3a59035ce30ac0f2.apk`
* 本地真实样本总库归档（SHA-256 `a39a3acc18c84624489d91d25c4517097f18bf4cc3bb8282aa2689bcfd860b0f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_a39a3acc18c84624489d91d25c4517097f18bf4cc3bb8282aa2689bcfd860b0f.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, RECEIVE_BOOT_COMPLETED
