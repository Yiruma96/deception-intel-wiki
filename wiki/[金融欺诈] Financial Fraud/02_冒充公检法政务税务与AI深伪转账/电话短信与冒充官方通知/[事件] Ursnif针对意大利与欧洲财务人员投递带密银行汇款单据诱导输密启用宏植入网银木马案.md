# [事件] Ursnif针对意大利与欧洲财务人员投递带密银行汇款单据诱导输密启用宏植入网银木马案

* **攻击类型**：金融欺诈 · 鱼叉式钓鱼邮件附件 + 带密码保护的恶意 Office 宏文档植入网银窃密木马（Banking Trojan）
* **活跃时间与地区**：2020 年 10 月 – 2021 年 9 月 · 意大利及欧洲多国（另波及日本、美洲、亚太等区域） · Proofpoint 统计 2021 年初至 9 月间 TA544 针对意大利组织发起近 20 起大规模定向行动（达 2020 年全年同类行动总数的 80%），单次意大利语行动波及多达 2,000 家机构，2021 年累计投递近 50 万封（nearly half a million）恶意邮件；Trend Micro 披露 2020 年 10 月单月客户受影响案例统计为欧洲 154 起、亚太 36 起、日本 2 起、美洲 1 起（SPN VSAPI 反馈量：日本 5,416、亚太 2,940、EMEA 1,240、NABU 514、LAR 42）
* **涉事软件与样本**：伪装对象为意大利快递物流企业 `BRT S.p.A.`（发件伪造地址 `amm004@brt.it`，恶意附件 `40789.xls`，大小 `192 KB`）、意大利能源机构及意大利国家社会保障局 `INPS (Istituto Nazionale Previdenza Sociale)`；威胁行为体 `TA544`；恶意家族 `Ursnif`（又名 `Gozi`），Trend Micro 检测检出名包括 `Troj.Win32.TRX.XXPE50FFF037`、`Trojan.W97M.URSNIF.BF`、`Trojan.X97M.URSNIF.AYST`、`Trojan.XF.URSNIF.FAIL`、`Trojan.XF.URSNIF.FAIM`、`TrojanSpy.Win32.URSNIF.TIABOEFW`；载荷组件包含恶意的 Excel `.xls` 宏文档、Excel 4.0 宏脚本（XLM）及经 `rundll32.exe` 加载执行的恶意 DLL；浏览器 Web Inject 劫持目标涵盖 `UniCredit Group`、`Agenziabpb`、`ING`、`BNL`、`Banca Sella`、`CheBanca!`、`IBK`、`Paypal`、`Ebay`、`Amazon` 等数十家银行与零售平台

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造物流催款 / 社保通知邮件投递带密附件）

* **行为序列与强迫交互**：
  1. 威胁行为体 `TA544` 批量向意大利企业与机构财务及办公人员投递本地化意大利语钓鱼邮件，伪装为知名物流快递企业 `BRT S.p.A.`、能源公司或意大利公共养老金机构 `INPS` 发出紧急催款通知或内部管理层签发通知。
  2. 在 `BRT` 伪装变体中，邮件以逾期未付发票催缴为由附带 `40789.xls`（`192 KB`）财务单据附件，并在正文列出具体发票日期、单号、逾期金额及多家意大利银行 IBAN 转账信息，要求收件人在 5 个工作日内安排付款或核对附件明细。
  3. 在 `INPS` 伪装变体中，邮件伪造主管或经理签名鼓励收件人打开附带的 Excel 表格，同时在邮件正文中直接给出打开该文档所需的密码，以此绕过邮件安全网关对加密附件的静态扫描检测。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与正文（报告截图实录：`BRT S.p.A.` 催款变体）】**
> * 邮件主题：`"[EXTERNAL] BRT S.p.A. - Sollecito pagamento fatture 01319667 (ID1469490)"`（“【外部邮件】BRT S.p.A. - 发票催款通知 01319667 (ID1469490)”）
> * 邮件抬头与问候：`"[10.08.2021] Oggetto: Sollecito pagamento fatture — Gentile cliente, con la presente le segnaliamo che non ci risulta pervenuto il pagamento delle fatture scadute di seguito riportate:"`（“主题：发票催款通知 — 尊敬的客户，特此通知您我们尚未收到以下逾期发票的款项：”）
> * 催款与限期要求：`"Entro e non oltre 5 giorni dalla data di ricevimento della presente, La invitiamo a predisporre il pagamento dell'importo complessivo di Euro 1.151,00"`（“请您自收到本通知之日起最迟不超过 5 日内，安排支付总计 1,151.00 欧元的款项”）
> * 银行账户指引与核对附注：`"Il pagamento può essere effettuato con bonifico bancario a favore di BRT S.p.A., usando le coordinate IBAN di una delle Banche di seguito elencate riportando nella descrizione il codice cliente 01319667. Nel caso abbia già provveduto al pagamento, può considerare nulla la presente comunicazione."`（“可通过向下列任一银行的 BRT S.p.A. IBAN 账户进行银行汇款完成支付，并在附言中注明客户编号 01319667。如您已付款，请忽略本通知。”）
>
> **【原文转述话术（`INPS` 带密 Excel 变体）】**
> * 攻击者冒充意大利国家社会保障局（INPS）并以带有主管/经理签名的邮件说辞，催促收件人打开随信附带的 Excel 文档，同时在邮件正文中附上打开受保护附件所需的解锁密码。

![阶段 1 实景（报告原图）：伪装为意大利快递物流公司 BRT S.p.A. 的意大利语催款钓鱼邮件与 40789.xls 附件](../../../assets/report_screenshots/p3_ff/www-proofpoint-com-5167d48251_23bdd5b7.png)

#### 阶段 2：诱导进入与打开受保护表格

* **行为序列与强迫交互**：
  1. 受害财务或办公人员下载并打开邮件中的恶意 Microsoft Office Excel 附件（如 `40789.xls`）。
  2. 在 `INPS` 变体中，受保护的 Excel 文档弹出密码输入框，受害者根据邮件正文预先提供的密码解锁并进入工作表视图。
  3. 文档内部展示高仿 `BRT CORRIERE ESPRESSO` 品牌横幅、红底白字「查看（Visualizza）」按钮及两张模糊缩小化的账单/发票缩略图，营造“需点击交互或启用受保护视图内容方能清晰查阅发票原件”的视觉假象。
* **真实诱骗原话 / 界面文案**：

> **【恶意 Excel 文档按钮文案（报告截图实录）】**
> * 工作表品牌标识与交互按钮：`"BRT CORRIERE ESPRESSO"` / `"Visualizza"`（“查看”）
>
> **【原文转述话术】**
> * 文档打开后向受害者提示需要输入邮件正文所附密码方能解锁浏览，随后在表格文档内通过内嵌指示引导用户启用 Microsoft Office 宏功能以查看完整账单内容。

![阶段 2 实景（报告原图）：仿冒 BRT 品牌视觉、附带“Visualizza”按钮及模糊账单缩略图的恶意 Excel 诱饵界面](../../../assets/report_screenshots/p3_ff/www-proofpoint-com-5167d48251_a63a424e.png)

#### 阶段 3：端内强迫交互与宏脚本启用执行

* **行为序列与强迫交互**：
  1. 受「Visualizza（查看）」按钮及文档安全栏启用提示诱导，受害者手动点击 Microsoft Excel 顶部的启用内容 / 启用宏操作。
  2. 文档内嵌的混淆宏随即被触发，生成并执行一段意大利语编写的 Excel 4.0 宏（XLM），解密并拼接出远程恶意载荷托管 URL。
  3. 宏脚本连接远程服务端发起请求；服务端先根据请求方 IP 地址执行地理围栏（Geofencing）校验，若访问者不位于目标欧洲/意大利区域，C2 服务端将其重定向至成人网站以干扰沙箱与跨区分析；若确认命中目标地域，则向受害终端下发恶意 DLL 文件并通过 `rundll32.exe` 启动执行，同时创建 Windows 服务建立持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增独立施害方弹窗文案（仍沿用阶段 2 文档内要求启用宏的交互诱导）。

#### 阶段 4：窃密、盗刷与收割（Web Inject 浏览器劫持与企业网银凭据外传）

* **行为序列与强迫交互**：
  1. `Ursnif`（`Gozi`）落地后全面采集主机计算机名、系统区域设置、操作系统版本及运行进程列表，并开启键盘记录（Keylogging）、凭据 API Hook、屏幕截图（Screen Capture）以及代理与 VNC 远程连接能力，将窃得数据归档后回传至 C2 服务器。
  2. 当受害者在浏览器中访问网上银行、支付账户或主流电商门户时，`Ursnif` 激活针对意大利本地及欧洲数十个重点站点的 Web Inject（浏览器网页注入）与流量重定向模块，在用户毫无察觉的合法登录界面中拦截账密、金融与网银交易凭据、数字钱包及加密货币相关信息。
  3. 受 Web Inject 定向覆盖的登录门户包括：`UniCredit Group`、`Agenziabpb`、`ING`、`BNL`、`Banca Sella`、`CheBanca!`、`IBK`、`Paypal`、`Ebay`、`Amazon` 等。
* **真实诱骗原话 / 界面文案**：原文未披露 Web Inject 阶段植入页面的具体伪造表单文字（以浏览器层无感注入与页面重定向方式窃取原始登录表单及交易凭据）。

---

### 真实样本静态逆向与代码对抗特征

* **加密附件与动态 XLM 宏投递链**：
  * 初始载体为带宏 Microsoft Office Excel 文档（如 `40789.xls`），部分变体采用邮件正文提供密码的加密文档规避网关静态扫描。
  * 文档触发宏执行后，动态生成并运行以意大利语编写的 **Excel 4.0 宏（Excel 4 macro / XLM）**，宏内对托管载荷的 URL 实施混淆隐藏，随后下载远程恶意 DLL 并借助系统白名单进程 `rundll32.exe` 加载执行。
* **服务端 IP 地理围栏（Geofencing）对抗分析**：
  * 载荷下载与 C2 通信阶段在服务端依据客户端 IP 地址实施地域核验；对于非意大利/目标区域的沙箱或安全研究人员探测请求，C2 直接将其重定向至成人网站，仅向目标区域真实终端下发 `Ursnif` DLL。
* **系统持久化与多维窃密机制**：
  * 持久化与执行：通过创建或修改 Windows 系统服务驻留（对应 `Create or Modify System Process: Windows Service`），并支持从 C2 按指令拉取额外恶意模块或执行后门控制指令。
  * 窃密与劫持能力：组合运用 **Credential API Hooking**、键盘记录、屏幕截图、系统及进程枚举与 **Man-in-the-Browser（Web Inject / 网页注入与重定向）**，针对意大利大型商业银行（`UniCredit Group`、`ING`、`BNL`、`Banca Sella`、`CheBanca!`、`IBK` 等）及支付/零售门户（`Paypal`、`Amazon`、`Ebay`）实施会话级凭据窃取，且利用开源泄漏代码库（Ursnif/Gozi 源码于 2015 年在 GitHub 公开）持续演化多变种。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TA544 Targets Italian Organizations with Ursnif Malware - Proofpoint](https://www.proofpoint.com/us/blog/security-briefs/ta544-targets-italian-organizations-ursnif-malware)
  * [Malware Spotlight: Ursnif Banking Trojan - Trend Micro](https://success.trendmicro.com/en-US/solution/ka-0011290)
