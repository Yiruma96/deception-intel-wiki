# [事件] Cleafy披露土耳其DroidBot银行木马MaaS（2024-12）：B4A框架仿冒安全与谷歌服务App诱导无障碍截获TAN链

* **攻击类型**：高危权限诱导与银行远控木马 MaaS（基于 B4A 框架仿冒安全软件 / Google 服务 / 银行 App + 无障碍服务滥用 + 覆盖层钓鱼 + 隐藏 VNC + 短信 TAN 截获 + 端侧欺诈 ODF）
* **活跃时间与地区**：最早证据可追溯至 2024 年年中（6 月），2024 年 10 月 12 日首次在俄语黑客论坛公开招募，2024 年 10 月下旬被 Cleafy TIR 发现，2024 年 11 月 22 日主要域名遭土耳其 CERT（TR-CERT Usom）通报，2024 年 12 月 4 日正式披露 · 覆盖德国（DE）、法国（FR）、意大利（IT）、土耳其（TR）、英国（UK）、西班牙（ES）、葡萄牙（PT）并向拉丁美洲扩张 · 定量指标：针对 77 家金融机构/加密货币交易所/国家级机构、识别 17 个关联分支团伙（MaaS 月订阅费 \$3,000）、单次拦截活跃 MQTT 僵尸网络即发现 776 台唯一感染设备（英国受影响设备数最多，其次为意大利、法国、土耳其、德国）
* **涉事软件与样本**：
  * **恶意家族**：`DroidBot`（基于 Basic4Android / B4A 框架开发，Turkish-speaking MaaS 运营，与 Brata / CopyBara 同用 B4A 及 MQTT 技术栈）
  * **伪装应用名称**：`Chrome`、`Google Play Store`、`e-ifade` 等（统称为通用安全软件、Google 服务或主流零售银行 App）
  * **样本哈希（MD5）**：
    * `fe8d76ba13491c952f7dd1399a7ebf3c`（Chrome）
    * `2ce47ed9653a9d1e8ad7174831b3b01b`（Chrome）
    * `e6f248c93534d91e51fb079963c4b786`（Google Play Store）
    * `0137a72f0cb49a73e13b30c91845d42d`（Chrome）
    * `2f66f5bb7d3e8267b01cf1edfbf7384e`（e-ifade）
  * **C2 与 MQTT Broker 域名**：`dr0id[.]best`（含 `/GETM5662` 动态配置端点，遭 TR-CERT Usom 标记）、`k358a192.ala.dedicated.aws.emqxcloud[.]com`、`ie721f2d.ala.dedicated.aws.emqxcloud[.]com`
  * **已识别 17+ 关联方/僵尸网络标识**：`client0`、`zoouzz`、`azzouz`、`antrax`、`malankov`、`baykpriv`、`giulloit`、`mars`、`terror`、`gaspar`、`ro`、`bayk`、`rustbridge`、`rustbridge2`、`turkfriend`、`cms12`、`pussy1`/`pussy2`/`pussy3`/`pussy4` 等
  * **重点目标应用（77 个包名）**：涵盖法、意、西、土、英及加密交易所与政府门户（包括 `com.binance.dev`、`com.kraken.trade`、`com.kubi.kucoin`、`com.okinc.okcoin.intl`、`com.okinc.okex.gp`、`io.metamask`、`co.mona.android`、`tr.gov.turkiye.edevlet.kapisi`、`com.garanti.cepsubesi`、`com.ziraat.ziraatmobil`、`com.unicredit`、`net.bnpparibas.mescomptes`、`es.bancosantander.apps`、`mobi.societegenerale.mobile.lappli`、`com.bbva.bbvacontigo` 等全部 77 款）
  * **高危权限与能力**：Android 无障碍服务（Accessibility Services）、短信拦截（SMS interception / TAN 窃取）、系统覆盖层（Overlay Attack）、周期性截屏类 VNC（含“黑屏/blank-screen”遮罩）、通话挂断/转移控制、伪造推送通知、防卸载安全警告页

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业化 MaaS 打包与社工侧载分发

* **行为序列与强迫交互**：
  1. 土耳其背景开发者在俄语地下论坛（2024 年 10 月 12 日发帖）及专属 Telegram 频道以每月 \$3,000 订阅价招揽关联方，提供包含加密加壳器（crypter）、Web C2 控制面板及自动化样本生成器（Builder）的完整 MaaS 套餐；各关联方可自定义 C2 地址与功能配置，生成差异化恶意 APK。
  2. 关联方通过社工钓鱼与诱导链接，将 `DroidBot` 伪装为通用安全工具、Google 系统服务（如 `Google Play Store`）、浏览器（`Chrome`）、政务/司法题材应用（`e-ifade`）或主流银行客户端，诱导欧洲及土耳其目标用户侧载安装至 Android 手机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体落地页诱骗文案（报告披露 2024 年 11 月 22 日 C2 域名遭 TR-CERT 阻断时，操作者仅在 Telegram 频道向关联方发出通知 `"Problem with server"`）。

#### 阶段 2：安装初期诱导开启无障碍服务（Accessibility Services）

* **行为序列与强迫交互**：
  1. 恶意 App 安装并启动后的第一时间（initial stages of installation），即向受害者弹出引导界面，要求开启 Android 无障碍服务权限。
  2. 若受害者试图卸载或阻断恶意应用，木马内嵌的 `security.html` 页面会以英语、意大利语、西班牙语和土耳其语四种语言弹出伪装系统安全警告，阻止用户卸载。
* **真实诱骗原话 / 界面文案**：

> **【防卸载伪造安全页面文案（security.html，支持英/意/西/土四语）】**
> * `"The application cannot be uninstalled for security reasons"`（出于安全原因，无法卸载该应用程序）

#### 阶段 3：双通道 C2 建连、覆盖层钓鱼与 TAN 短信截获

* **行为序列与强迫交互**：
  1. 获权后，木马利用硬编码域名发起 HTTP 请求访问 `/GETM5662` 端点以动态拉取 MQTT Broker 地址（早期版本直接返回明文，最新版本则返回经加密并 Base64 编码的地址）；同时通过 HTTPS 通道接收目标覆盖层配置等入站指令。
  2. 受害者打开 77 款受针对银行、加密钱包或机构应用之一时，`DroidBot` 在前台渲染虚假登录覆盖页（Overlay Attack），截获账户密码与银行凭据。
  3. 同步利用无障碍服务执行全量击键记录（Key-Logging）与界面文本抓取，并监听收件箱拦截银行用于双因素验证的短信交易认证码（TAN）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层或推送通知文案。

#### 阶段 4：隐藏 VNC 远控与端侧欺诈（ODF）

* **行为序列与强迫交互**：
  1. 攻击者在 Web C2 面板中可对特定感染设备执行周期性截屏以实现类 VNC 实时画面监控，并可开启“黑屏（blank-screen）”模式遮掩设备屏幕上的真实操作过程。
  2. 借助无障碍服务的全局手势注入能力，攻击者远程模拟点击按钮、填写表单与页面导航，直接在受害者本机实施端侧欺诈（On-Device Fraud，ODF）；此外还可通过 C2 面板强制挂断受害者通话、将特定来电重定向至指定号码，或向设备发送伪造推送通知配合欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体仿冒推送或通话引导话术。

---

### 真实样本静态逆向与代码对抗特征

* **开发框架溯源**：`DroidBot` 采用 `Basic4Android`（B4A）跨平台原生框架开发，这一选型在巴西银行木马（如 `Brata`、`CopyBara`）中高度常见，与常规 Java/Kotlin 银行木马在反编译结构及资源布局上存在明显差异；样本内部分模块（如 root 检测、模拟器检测、多层脱壳与混淆强度）在不同编译版本间仍存在占位函数与不一致现象，且测试语料与调试信息指向土耳其语开发者。
* **双通道 C2 与 MQTT 主题分片**：
  * **入站指令通道**：通过 HTTPS 下发配置及覆盖层目标规则；通过请求硬编码域名的 `/GETM5662` 路径动态获取 MQTT Broker（如 `aws.emqxcloud[.]com` 托管节点）。
  * **出站数据通道（MQTT）**：利用 MQTT 主题（Topics）对窃取数据与指令进行模块化分类路由；逆向代码中除活跃主题外，还发现 `applicationlog`、`pinsave`、`injectionlog` 等预留或未激活主题。
* **MQTT 载荷编码与加密流水线**：
  1. 将明文消息按 UTF-8 编码序列化为字节数组；
  2. 使用固定模板衍生密钥 `PO0000000000000000000L`（按消息长度动态重复扩展）对字节数组执行逐字节异或（XOR）加密；
  3. 对异或加密后的字节数组执行 `zlib` 压缩；
  4. 将压缩后载荷发布至 MQTT Broker。
* **四参数硬编码字符串解密例程**：样本使用自定义解密函数解码内嵌的 C2 服务器地址与 MQTT Broker 登录凭据，该解密例程依赖四个随样本构建动态变化的参数：**应用包名（package name）**、**版本与名称（version and name）** 以及一个**整型常量（integer）**。
* **Web 控制台与自动化 Builder**：面板提供设备交互控制台（凭据注入、来电拦截/转接、黑屏 VNC、短信与键盘记录回传、伪造推送）及自动化 Builder，支持关联方自助修改 C2 配置与功能开关以批量生成独立变体。
* **全部 77 款受针对目标包名列表**：
  * `com.arkea.android.application.cmb`、`com.axabanque.fr`、`com.bancocajasocial.geolocation`、`com.bankinter.launcher`、`com.bbva.bbvacontigo`、`com.binance.dev`、`com.boursorama.android.clients`、`com.caisseepargne.android.mobilebanking`、`com.cajasur.android`、`com.cic_prod.bad`、`com.cm_prod.bad`、`com.CredemMobile`、`com.fullsix.android.labanquepostale.accountaccess`、`com.grupocajamar.wefferent`、`com.kraken.trade`、`com.kubi.kucoin`、`com.kutxabank.android`、`com.latuabancaperandroid`、`com.lynxspa.bancopopolare`、`com.mediolanum.android.fullbanca`、`com.mootwin.natixis`、`com.ocito.cdn.activity.banquelaydernier`、`com.ocito.cdn.activity.creditdunord`、`com.okinc.okcoin.intl`、`com.okinc.okex.gp`、`co.mona.android`、`com.rsi`、`com.sella.BancaSella`、`com.targoes_prod.bad`、`com.tecnocom.cajalaboral`、`com.unicredit`、`com.vipera.chebanca`、`com.wrx.wazirx`、`es.bancosantander.apps`、`es.caixagalicia.activamovil`、`es.caixaontinyent.caixaontinyentapp`、`es.cecabank.ealia2103appstore`、`es.evobanco.bancamovil`、`es.ibercaja.ibercajaapp`、`es.lacaixa.mobile.android.newwapicon`、`es.openbank.mobile`、`es.pibank.customers`、`es.santander.Criptocalculadora`、`fr.banquepopulaire.cyberplus`、`fr.bred.fr`、`fr.creditagricole.androidapp`、`fr.lcl.android.customerarea`、`io.metamask`、`it.bcc.iccrea.mycartabcc`、`it.bnl.apps.banking`、`it.carige`、`it.copergmps.rt.pf.android.sp.bmps`、`it.creval.bancaperta`、`it.icbpi.mobile`、`it.nogood.container`、`it.popso.SCRIGNOapp`、`mobi.societegenerale.mobile.lappli`、`net.bnpparibas.mescomptes`、`net.inverline.bancosabadell.officelocator.android`、`posteitaliane.posteapp.appbpol`、`posteitaliane.posteapp.apppostepay`、`www.ingdirect.nativeframe`、`com.garanti.cepsubesi`、`tr.gov.turkiye.edevlet.kapisi`、`com.ykb.android`、`com.ziraat.ziraatmobil`、`com.pttfinans`、`com.fibabanka.Fibabanka.mobile`、`com.pozitron.iscep`、`com.mobillium.papara`、`com.vakifbank.mobile`、`com.ingbanktr.ingmobil`、`finansbank.enpara`、`com.denizbank.mobildeniz`、`tr.com.sekerbilisim.mbank`、`com.finansbank.mobile.cepsube`、`com.tmobtech.halkbank`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DroidBot: Insights from a new Turkish MaaS fraud operation - Cleafy Labs](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
