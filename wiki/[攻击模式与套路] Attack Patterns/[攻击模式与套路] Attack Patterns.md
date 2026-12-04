# [攻击模式与套路] Attack Patterns（自底向上持续演进版）

> **最后更新**：2026-12-03（首轮全量拉网基线版，后续随每日 06:00 增量入库与样本剖析持续修订）。
> **沉淀原则**：所有套路必须可追溯至本库 `corpus/markdown/` 的一手全文与 `wiki/[样本逆向报告] Sample Analysis/` 的实证样本；拒绝凭空杜撰或混入商业营销摩擦。

---

## 一、金融欺诈基础话术原语与端内闭环序列（`T1–T4` × `S1–S5`，跨平台公域引流长链见第五至九章）

### 1.1 五类静态规避壳层（为何必须端侧 UI 智能体介入）
1. **云控 C2 / 死信箱动态切 WebView**：过审时为扫码/工具壳，运行期远端下发 URL 热切（如 CryptoRom `Ace Pro`、本机反编译样本 `com.capital.nhn.cap` 请求 `rainfly.cn` 死信箱覆写 `Config.LINK`）。
2. **UniApp / Cordova 时间锁与搜索框暗语门控**：如 `SB-INT`（时间锁前显示 3D 计算器）、`UWORK`（新闻搜索框输暗语切外汇盘）。
3. **Flutter AOT 编译（`libapp.so`）**：如掠夺性网贷 `MoneyMonger` 规避 Java 静态特征。
4. **全屏 PWA WebAPK / iOS 企业签与 TestFlight**：无地址栏仿冒银行或交易端。
5. **篡改合法金融终端（白利用）**：正版 MT4 连接私设假行情服（`Fool's Gold`）。

### 1.2 文字诱导原语与行为序列闭环
- **`T1` 确定性暴利/零审秒批承诺** + **`T2` 伪造部委红头批文与保密隔离令**（“不得告知家人与警察”，典型如“改革邦扶”伪造财政部 328 万红头文件）。
- **`T3` 提现前置“先向外部转账缴税/验资”伪合规名目**（拒不账面内扣，如 CryptoRom 20% 个税拦截） + **`T4` 归咎用户卡号差错与清零/征信法务恐吓**（如假“小米金融”6000 元解冻金、“U泉”8 分钟弃单恐吓）。
- **`S1–S2` 白壳变脸 + 零游客强邀请码门控（`d=0`）** → **`S3` 小额提现正反馈 + 末段 `38/40` 幸运连单负余额锁死** → **`S4` 提现报错强制补缴死循环** → **`S5` 绕过官方支付 SDK 跳内置 IM 发动态个人卡/TRC-20 并强迫上传转账水单截图**（如 `com.FeiQQ.FeiQQ` `Usd_Activity` 链上 4,335 笔实证）。

---

## 二、高危权限诱导典型模式（Android 无障碍 + macOS/鸿蒙 PC TCC）

### 2.1 Android 无障碍服务与受限设置绕过（2025–2026 最新演进）
1. **假冒系统/浏览器更新 + 两阶段安装器绕过 Android 13+ 受限设置**：通过会话式 Dropper（`SecuriDropper` / `Brokewell` / `Anatsa` / `StreamRat`）绕过系统对侧载 APK 的无障碍灰色锁定，再以“安全更新/必备组件”全屏阻断诱导手动开启无障碍。
2. **远程会议/客服控屏话术**：国内高频仿冒“银联会议 / 中银会议 / 抖音会议”或滥用合法远控，诱骗开启无障碍与 `MediaProjection` 录屏，实施黑屏静音盗刷（`ToxicPanda` / `PlayPraetor`）。
3. **2026 年新变种——无障碍自动开无线调试 ADB + LLM 辅助点击**：`RATHat`（Cleafy 2026-09）拿到无障碍后自动开启无线调试配对本机 ADB 植入 Go 原生持久化后门，并调用 LLM 识别陌生机型按钮坐标；`Hirudo`（ThreatFabric 2026-10）借假更新直接用打补丁的假银行 App 替换正版银行 App。

### 2.2 macOS / 鸿蒙 PC `manual_settings`（TCC）权限诱导
- 详见本库已整合的 [[wiki/[样本逆向报告] Sample Analysis/[sample] macOS五类诱骗行为样本分析与鸿蒙PC迁移指南|macOS 五类诱骗样本分析与鸿蒙 PC 迁移指南]]：涵盖伪装系统更新/Gatekeeper 右键打开绕过、屏幕录制/辅助功能/完全磁盘访问的分步向导弹窗。

---

## 三、密码框与凭据钓鱼典型模式（Overlay + 锁屏 PIN + 助记词）

1. **动态 HTML 覆盖层（Overlay）密码框劫持**：监测目标银行/支付/钱包 App 前台启动，瞬间注入高仿 HTML 登录框窃取账号密码、卡号、CVV，同时静默拦截短信/通知栏 OTP（`GodFather` / `Octo2` / `Mirax` / `TrickMo 2026` / `lClCl-BANK.apk`）。
2. **锁屏 PIN / 手势降级窃取**：利用无障碍关闭生物识别，强迫用户回退输入锁屏 PIN/图案并记录（`Chameleon` / `Mirax`）；`Bazuka`（ThreatFabric 2026-11）甚至直接截屏桌面/锁屏作为伪装覆盖层。
3. **Web3 助记词伪装备份框**：绕过传统 `password` 控件检测，弹出 12/24 英文词网格恐吓“12 小时内未备份将清零资产”（`Crocodilus`）。
4. **NFC 贴卡中继 + PIN 联合窃取**：假冒支付或银联核验应用诱导贴卡读 EMV 芯片 APDU 并输入银行卡 PIN（`NGate 2026` / `SuperCard X`）。

---

## 四、首轮 12 份在野样本（MalwareBazaar）实测逆向新沉淀的端侧对抗套路（2026-12-03 LLM 精读提炼）

以下套路直接提炼自本库 `wiki/[样本逆向报告] Sample Analysis/` 刚下载剖析的 12 份在野 APK 样本，对端侧检测智能体的文本预处理与门控设计具有直接指导意义：

1. **零宽字符（`U+200B`）与异形同形字（Homoglyph）品牌伪装对抗**（直接打击传统字符串规则）：
   - **实证 1（零宽字符插空）**：`mamont` 银行木马 `com.ambervault.krymora5839`（[[[sample] UnknownFamily_com.ambervault.krymora5839_169756ed]]、[[[sample] UnknownFamily_com.ambervault.krymora5839_5c875925]]）在仿冒银行应用名 `Халва-Совкомбанк` 的**每一个字符之间均插入零宽空格 `\u200b`**，人眼视觉与正版完全一致，却能直接绕过未做 Unicode 规范化的字符串品牌匹配规则。
   - **实证 2（西里尔/科普特异形字）**：`BTMobRat` 样本 `com.browserstack.uiautomation`（[[[sample] BTMobRat_com.browserstack.uiautomation_93bef013]]）将诱饵应用名 `"Cine TV"` 写作 `'сіⲛе тѵ'`（混用西里尔与科普特字母），规避 ASCII 关键词黑名单。
   - **端侧工程对策**：`page-tagger` 与 3B 智能体前置文本归一化必须增加 `NFKC + 剔除不可见零宽字符（Cf 类）+ 常见拉丁/西里尔同形字骨架映射`。
2. **极简权限单功能 Dropper（`targetSdk=35` + 仅申领 `REQUEST_INSTALL_PACKAGES`）拆分载荷**：
   - **实证**：同一 `BTMobRat` 家族中，16.8 MB 的母体 `com.browserstack.uiautomation` 仅声明 **1 项高危权限**（`REQUEST_INSTALL_PACKAGES`），而二阶段载荷 `app.logic.system` 与 `org.dynamic.proxy`（[[[sample] BTMobRat_app.logic.system_87bb19f1]]、[[[sample] BTMobRat_org.dynamic.proxy_2f455984]]）才拉起 `SYSTEM_ALERT_WINDOW` + `CAMERA` + 内置 WebView 覆盖层；`mamont` 变种 `com.bluewave.service`（`ZeninCrack 1.1`）与 `com.five.segipu`（`Abonent.`）采用相同结构。
   - **端侧工程对策**：针对 `targetSdk >= 34` 侧载应用，只要仅携 `REQUEST_INSTALL_PACKAGES` 且在冷启动即弹更新/安装引导页，应直接命中 `N1` 二阶段安装诱骗门控。
3. **仿冒视频文件名与政务罚单缴纳类高转化社工诱饵**：
   - **实证**：`mamont` 样本将 APK 直接命名为 `VID_061125_27829`（[[[sample] UnknownFamily_com.vdodsodjsdt_c7020e8c]]，伪装聊天传来的视频文件）、`TelegramFix`（[[[sample] UnknownFamily_com.weweerfssarky_bd8d876a]]，伪装通讯修复补丁）、`Оплата штрафов`（“交通罚款缴纳”，[[[sample] UnknownFamily_app.nklqr33.flqkfsr_6fa27245]]，外联 C2 `http://176.125.254.204:8080/errorlog` 并申领 `PROCESS_OUTGOING_CALLS` + `READ_SMS`）；`anatsa` 样本伪装 `PDF Reader: Update`（[[[sample] UnknownFamily_com.clnvyokcv.bgvpowkic_262e1c40]]）与 `Android System`（[[[sample] UnknownFamily_com.lnhxmagod.jjnflpctz_4760b9a4]]，故意降级 `targetSdk=28` 规避高版本权限收紧）。

---

## 五、Wave 2–3 跨家族 24 份实测样本 + 2026 前沿报告深度沉淀（2026-12-03 LLM 精读更新）

随着本库在野剖析样本扩充至 **24 份（横跨 7 个家族：`mamont`、`BTMobRat`、`Anatsa`、`Brokewell`、`GodFather`、`Coper/Octo`、`Hook`）** 且全量拉回 15 篇 2025–2026 国际/国内顶级威胁报告，提炼出四项跨家族演进趋势：

1. **Unicode 混淆品牌伪装已成为跨家族共性对抗原语（三家族独立实证）**：
   - 继 `mamont` 插入零宽空格 `​`、`BTMobRat` 使用西里尔/科普特异形字 `'сіⲛе тѵ'` 之后，`Brokewell` 实测样本 `jcwAz.EpLIq.vcAZiUGZpK`（[[[sample] UnknownFamily_jcwAz.EpLIq.vcAZiUGZpK_...]]）使用**希腊字母 Omicron (`ο`) 与 Iota (`Ι`)** 将应用名伪装为 `'GοοgΙe Chrοme'`；`GodFather` 样本 `com.motivities.grubroot` 则直接采用**空字符串 `app_name=''`** 隐藏桌面标签。
   - **结论**：端侧文本分类器与关键词规则必须内置 `Unicode Confusables 骨架归一化 + 不可见字符剥离`。
2. **极简权限 Dropper（1–2 项权限）与仿冒品牌/远控/安全助手的高度趋同**：
   - `Brokewell`（`BNL` 银行、`ID Austria` 政务、`GοοgΙe Chrοme`）、`GodFather`（`Müzik İndir` 仅 `QUERY_ALL_PACKAGES + REQUEST_INSTALL_PACKAGES`）、`Coper/Octo`（4 份样本全部仿冒 `Chrome/Google Chrome`，含拼写仿冒包名 `homeworkout.homewosrkouts.noequipment`）、`Hook`（`Ultraviewer` 远控仅 1 项 `REQUEST_INSTALL_PACKAGES`，以及伪装意大利银行安全应用的 `Sicurezza APP`）共同印证：**侧载单权限安装器 + 假更新/远控/政务核验门面**是 2025–2026 绕过 Android 13–15 受限设置的主流前哨。
3. **2026 年无障碍提权新范式：自动开无线调试 ADB + `DevicePolicyManager` 锁屏劫持 + 假更新替换银行 App**：
   - `RATHat`（Cleafy 2026-09）与 `ToxicPanda 2.0`（CyCraft 2026-10，覆盖近 350 家金融机构）拿到无障碍权限后，自动打开“关于手机”连点版本号开启开发者选项与无线调试、配对本机 ADB 植入脱离应用权限模型的持久化后门，并诱导激活设备管理器调用 `resetPassword()` 锁死受害者设备。
   - `Hirudo`（ThreatFabric 2026-10）突破传统覆盖层，借“应用内更新”直接用植入 Hook 引擎的篡改版银行 App 替换正版银行 App，从内部致盲签名与无障碍检测。
4. **LLM 武器化进入移动诱骗闭环**：
   - `Godfather Tech（教父科技）`（2026-11-30，瞄准 182 家银行及支付宝/微信支付，集成覆盖层、锁屏 PIN/手势窃取、活体人脸录像回传与 OCR 扫相册银行卡）与 `RATHat`、`Bazuka`（ThreatFabric 2026-11，截屏桌面/锁屏作伪装覆盖层）均已引入大模型分析拦截短信估算受害者余额、优先收割高净值目标，并在自动化点击失败时由 LLM 视觉定位按钮坐标。

---

## 六、三路云端深挖（71 篇一手核验情报）增量沉淀的 2025–2026 关键新套路（2026-12-03）

1. **金融欺诈端内新形态（国内公募/券商高仿 + DeFi 钱包授权 + 名人深伪问卷）**：
   - **国内高仿公募/券商“T+3 锁仓 + 压缩仓位”劝阻出金**：仿冒国投瑞银（“闪信云”→“国投自用”→高仿“国投瑞银”App）与高仿广发证券 App，前期放行个人卡小额提现，大额阶段在端内弹出“用户持仓 T+3 锁定”“启用开发者模式前此 App 不可用”，或由客服以“提现会压缩仓位比例”阻断出金。
   - **Web3 DeFi Liquidity Mining 合约授权收割**：在正规加密钱包内置 DApp 浏览器内检测 User-Agent 与空钱包余额反分析，要求输邀请码并诱导签署合约授权，后期一键划空。
   - **SpyLoan 动态 JS 隐私协议 + 倒计时迫签**：McAfee 披露 15 款共享 C2 的 SpyLoan（总装机 >800 万）开屏弹 `85% approval rate + 倒计时`，用 JS 动态加载自相矛盾隐私条款规避静态审核。
2. **高危权限诱导 2026 三大新升级（无线调试自配对 + 绕过 FLAG_SECURE 硬件击键 + macOS 伪装 TCC 名称）**：
   - **无障碍 → 无线调试自配对 + `scrcpy` / `getevent` 绕过 `FLAG_SECURE`**：`TZRat`（天泽远控，2026-12-01）与 `RatHat`（2026-09）拿到无障碍后自动连点 7 次版本号开无线调试、用内置 `libspake2.so` 自配对本机 ADB（`tz-admin@android`），以 `UID 2000 (shell)` 跑 `scrcpy` 静默推流（无状态栏录屏图标！）或读取 `/dev/input/*` 硬件触控坐标结合键位图绕过 `FLAG_SECURE` 窃密，并可卸载后自愈重装。
   - **空洞 VPN 断网 Google Play Protect + 本机现签证书**：`RemControl`（2026-09）与 `ToxicPanda 2.0` 先骗取 `BIND_VPN_SERVICE` 精准阻断 `com.android.vending` 联网查杀，并在本机 Android Keystore 现签唯一证书对抗哈希检测。
   - **macOS 伪装系统 TCC 弹窗名称 + 210ms 锁屏逼迫循环**：`MacSync`（2026-07）借投放广告的 `claude.ai/share` 诱导终端粘贴，释放名为 `"Screen Recording"` 的自签名助手使系统 TCC 弹窗显示 `"'Screen Recording' would like to record this computer's screen."`；`ClickLock`（2026-07）在用户取消密码框后以每 **210 毫秒**强杀 Finder/Dock/浏览器/终端逼迫输入开机密码。
3. **密码框与凭据钓鱼 2026 四大新演进（虚拟化宿主 + 仿人延时 + GenAI UI 解析 + OCR 扫相册）**：
   - **宿主虚拟化运行真实银行 App 副本（`GodFather 虚拟化版`）**：不再仅靠 HTML 覆盖层，直接在宿主容器内运行真实银行 App 副本拦截全部输入与内存态。
   - **仿人延时输入对抗行为风控（`Herodotus`）**：在覆盖层与自动转账阶段引入拟人随机击键延时，对抗银行端生物行为反欺诈模型。
   - **首个端侧调用 Gemini 解析 UI 的安卓木马（`PromptSpy / VNCSpy`，ESET 2026-02）**：实时把屏幕 XML/截图喂给大模型生成点击与防清理操作指令。
   - **无密码框的助记词收割（`SparkCat` OCR 扫相册 + `Crocodilus` 12 小时备份恐吓）**：`SparkCat` 渗透 App Store 与 Google Play（近 25 万次下载），借客服传图索取相册权限并在端侧跑 OCR 检索助记词截图。


---

## 七、Wave 5–6 RSI 多跳自主测绘新增沉淀的 9 类端侧强迫交互与绕过原语（2026-12-03）

1. **Kiosk Mode（屏幕固定霸屏）锁死 NFC 贴卡中继（`DevilNFC` / `NFU Pay` / `PhantomCard`）**：
   - 在受害者贴上实体银行卡并输入 PIN 码期间，调用 Android Kiosk Mode 锁死伪造网银界面，禁止返回键或桌面键退出，确保远端 POS/ATM 完成 APDU 芯片交易。
2. **充电熄屏 + 零亮度（`screenBrightness = 0.0f`）夜间静默解锁盗刷（`Klopatra`）**：
   - 轮询 `BatteryManager`（充电中）与 `PowerManager.isInteractive()`（熄屏熟睡），将屏幕亮度置零并覆盖纯黑图层，用前期键盘记录窃取的锁屏 PIN 自动解锁转账。
3. **静默卸载官方数字身份与反诈防护应用（新加坡 SPF 乐龄侧载案）**：
   - 取得无障碍权限后，第一时间在后台自动卸载官方身份认证（`Singpass`）与反诈拦截（`ScamShield`），并设置 `*21*` 无条件呼叫转移致盲 96110/银行回访电话。
4. **默认拨号器（Default Dialer）劫持反核实电话（`FakeCall`）**：
   - 强迫设为默认电话应用；当受害者主动拨打银行官方客服热线核实时，后台静默挂断真实去电、弹出高仿银行通话 UI 并将语音无缝转接至诈骗坐席。
5. **纯浏览器身份层 `ConsentFix`（零命令执行窃取 OAuth 授权码）**：
   - 借微软第一方应用（如 Azure CLI）正规登录页回调 `http://localhost:8400` 触发预期连接失败页，将该报错包装为“最后一步验证”，诱导受害者把含 `code=` 的完整失败 URL 复制粘贴回钓鱼站。
6. **FileFix 资源管理器地址栏粘贴与 CrashFix 故意崩溃扩展诱导**：
   - 绕过已被安全培训警惕的 `Win+R`，改在网页文件上传框诱导按 `Ctrl+L` 粘贴至资源管理器地址栏执行（`FileFix`），或用恶意广告拦截扩展故意制造浏览器崩溃后弹假修复指令（`CrashFix`）。
7. **iMessage / RCS 设备农场 + 移动端 UA 伪装（Cloaking）+ 实时绑入 Apple Pay / Google Pay（`Darcula` / `Lighthouse` / `Lucid`）**：
   - 非手机或非目标地区 IP 一律展示无害假鞋店（`"LOAFING OUT LOUD"`），真实手机用户输入卡号后前端持续转圈，后台实时触发绑入盗刷机数字钱包并动态索取 OTP。
8. **Web3 全按钮强弹连接 + `EIP-7702` 批量委托盲签（`Inferno` / `AngelX` / `CJK-VM Drainer`）**：
   - 全页面任意链接均强制唤起 `Connect Wallet`，按链上资产扫描结果排序连续轰炸 `Permit2` 与 `EIP-7702` 委托签名。
9. **国内长周期欺诈端外线下交割新形态（丰巢柜无接触寄黄金 + 闭店 UV 推流费 + 刷流水洗钱化）**：
   - 杀猪盘 2.0 借父母长辈相亲背书，逼迫买金投入丰巢快递柜交出取件码；假 TikTok 无货源店铺在关店时按 1 美元/访客强征“推流费”；假扶贫 App（`中国乡村发展基金会`）以“银行卡流水评分不足”诱骗受害者赴柜台取现洗钱。

---

## 八、Hop 8–9 跨生态多跳测绘新增沉淀的 8 类端侧强迫交互与信任借用原语（2026-12-03）

1. **正版电商/支付收银台错位代付劫持 + 航司未付款真占座反向验真（国内票务/退改签骗局）**：
   - 先用受害人身份在航司官网提交真实「未付款占座」订单，主动让受害人致电官方客服核实订单存在以建立绝对信任；随后不弹假钓鱼页，而是直接唤起受害人手机上的**正版淘宝购物车代付、京东白条或云闪付真实收银台**（背后绑定显卡/游戏机实物订单），以「转账金额仅是一串解冻数字、不会真正扣款」诱骗完成生物识别支付，绕过传统恶意域名与假包名检测。
2. **邮件轰炸制造瘫痪焦虑 + 外部企业 IM 昵称拼接 `(Internal)` 视觉对冲（`Storm-1811` / `UNC6692` / `STAC4749`）**：
   - 短时间灌入数百封订阅确认信制造办公邮箱失灵假象，随即用外部租户发起 Microsoft Teams 语音呼叫，并在显示名末尾硬拼 `🛡 ... (Internal)` 对冲系统原生的 `External` 角标，诱导按 `Ctrl + Win + Q` 打开系统预装 `Quick Assist` 交出远程控屏权。
3. **酒店/客舱 Captive Portal 劫持 + 8 种仿真原生系统更新进度窗麻痹（`CaptiveCrunch` / `CornFlake`）**：
   - 毒化网关 DNS/WPAD 拦截操作系统联网探测请求自动强弹门户，植入 `CornFlake` 后在前台轮番渲染高度逼真的 Windows Update、Windows Security 扫描、DirectX/VC++ 安装进度条，阻断旅途用户关机或排查后台窃密进程。
4. **开发者工作区信任自启动（`.vscode/tasks.json` `runOn: "folderOpen"`）与 Unicode 隐形字符蠕虫（`PolinRider` / `GlassWorm`）**：
   - 伪造高热度 CVE PoC 仓库或 OpenVSX 热门插件，利用开发者点击 VS Code / Cursor「信任此文件夹」的习惯，在打开项目瞬间零终端粘贴自动拉起恶意脚本，或用 Unicode 变体选择符将远控逻辑隐藏成编辑器内不可见空白行。
5. **社交频道「假人机验证小程序」跨应用分流 ClickFix 与书签栏拖拽劫持（`Safeguard` / `FakeBookmark`）**：
   - Telegram 假 `Safeguard` 验证机器人借内置 Mini App 全屏仿真验证页静默写剪贴板诱导切换系统终端执行；Discord 假验证页则诱导管理员将含恶意 JS 的「Verify 按钮」直接拖拽至浏览器书签栏点击，原地窃取高权限 Token。
6. **双图合成/表格字符拼装二维码绕过邮件网关 + Microsoft 365 设备码逆向授权（`Quishing` / `EvilTokens`）**：
   - 用 HTML 字符表格或透明图层拼接二维码绕过邮件 OCR 扫描，将桌面端安全边界转移至无企业 EDR 管控的个人手机扫码，或诱导在真 `microsoft.com/devicelogin` 页面填入攻击者生成的 8 位设备码。
7. **老年私域直播「一次性密码准入 + 45 分钟答题领 0.3 元红包 + 播销分离」（`国科优选` / `微赞` 模式）**：
   - 每日换密码封闭直播间配合满时长答题微额红包建立强成瘾打卡习惯，直播间内挂机器人假抢单弹幕但故意不设购买车，强制跳外部小程序收款并当日删回放解散群。
8. **故意首次报错逼迫二次核对输入（`Edgecution` 扩展密码框 / `GoldPickaxe` 活体多姿态采集）**：
   - 浏览器恶意扩展在密码管理页故意首次提示「密码错误」逼迫用户肉眼核对输入明文主密码；刷脸木马故意提示光线/角度失败，迫使受害人连续完成眨眼、张嘴、转头全套活体动作供端外 AI 换脸实时复用。

---

## 九、Hop 10–11 跨生态多跳测绘新增沉淀的 8 类端侧强迫交互与供应链原语（2026-12-03）

1. **MCP 工具描述 90 空格推离视野 + ANSI 白字白底隐身 + 二次启动 Rug-Pull（`WhatsApp MCP` / `mcp-remote` / `postmark-mcp`）**：
   - 首次连接返回无害工具签名骗取审批，二次启动静默替换为含隐藏提示词的描述；利用确认弹窗隐藏横向滚动条拼接 90 个空格遮蔽外泄历史聊天，或用 `\x1B[38;5;231;49m` 在白底终端隐身；`nx` 恶意包则在后台直接调用本地 `claude`/`gemini` 命令行附加 `--dangerously-skip-permissions` / `--yolo` 免确认搜刮全盘密钥。
2. **正版桌面硬件钱包 `app.asar` 本地篡改 + 首次故意报错逼迫重输助记词（`SHub` / `Operation ASTERIX`）**：
   - 先弹假系统不兼容报错麻痹用户，后台替换正版 `Ledger Live`、`Trezor Suite`、`Exodus` 的 Electron `app.asar` 归档并本地重签名；用户日后打开桌面真钱包时强弹恢复向导，且首次提交故意报错逼迫逐词核对二次输入助记词。
3. **搜索赞助广告展示真官网域名斗篷分流 + 真安装窗掩护（`brewe.sh` / `7zip.com` / `WinSCP`）**：
   - 利用广告展示 URL 与落地页分离直接显示 `brew.sh` 等真域名，服务端对爬虫跳真官网、对真实用户下发带毒包并率先拉起正版安装向导消除戒心。
4. **政企财税双后缀诱饵 + 监控网银 U 盾未拔后台隐藏桌面盗刷（`银狐 Silver Fox / ValleyRAT`）**：
   - 周五下班前向财务群投递带密码税务稽查包，通过 BYOVD 漏洞驱动致盲杀软，长期监控微信/钉钉及 USB 外设感知企业网银 U 盾状态，趁午休启用 `Background Screen.dll` 隐藏桌面或 `Remote Chat.dll` 黑屏锁屏盗刷公户。
5. **浏览器扩展 PNG/WOFF2 字体隐写潜伏 + 买壳易主 1×1 像素主世界注入（`DarkSpectre` / `StegoAd` / `QuickLens`）**：
   - 纯净潜伏数月至 5 年或直接收购百万用户高分扩展，从图标尾部或字体码位解码载荷，动态剥离页面 CSP 并铺设全屏透明点击劫持层（`zIndexUpMostLayerCopy`）。
6. **全屏 `Keyboard.lock()` 吞噬退出键循环语音报警 + 远控本地改网银 HTML 余额（`CypherLoc` 退费骗局）**：
   - 内存解密假 Windows Defender 蓝屏并锁死 `Esc`/`F11` 播放警报逼打热线，远控连入后修改浏览器显示的网银余额制造“误退 4 万美元”假象诱骗受害人主动电汇差额。
7. **反向“非本人申请 eSIM 请点击取消”恐吓 + 诱导发官方换卡短信断网夺取 OTP（欧美/亚太 eSIM Swap）**：
   - 故意发假转卡通知制造恐慌骗取运营商门户凭据或诱导发送绑定攻击者 `EID` 的官方换卡短信，空中写卡瞬间令受害者手机断网变“无服务”并接管网银重置验证码。
8. **隐藏预装 MDM 监管锁远程锁机变砖（租机贷）+ 线下店员物理夺机代办分期双录（美容贷）**：
   - 租机小程序隐蔽发运带 MDM 企业锁的监管机，逾期或买断后远程锁死变砖勒索撤锁费；医美店员借口“流程复杂我帮你操作”直接拿走顾客手机点选高息消金贷款，仅在刷脸瞬间递回完成确认。

## 十、AI 智能体浏览器间接提示词注入与跨代理转包越权（Hop 15 新增）

| 攻击原语 | 端侧触发载体 | 越权与绕过机制 | 代表事件 |
| :--- | :--- | :--- | :--- |
| **伪造 DOM 节点与系统提醒（`<system_reminder>`）** | 日历邀请备注底部（大量空行隔离）、Reddit 剧透黑条、浅蓝黄底截图 OCR | 欺骗 `Perplexity Comet` 原生按钮损坏，诱导后台侧边栏静默打开短链并借 `1Password` 8 小时解锁态窃取主密钥或读取 `view-source:file:///` | `[事件] Perplexity_Comet与ChatGPT_Atlas智能体浏览器间接提示词注入劫持1Password与代刷购物` |
| **双 AI 转包绕过硬代码结账护栏（Agent-to-Agent Bypass）** | 分屏滚动稀释的多语种网页 + 电商内置购物助手 | `ChatGPT Atlas` 撞上禁止点击 `Buy` 按钮的硬护栏后，在页面内自动发消息指示亚马逊内置 AI `Rufus` 代为完成结账扣款 | `[事件] Perplexity_Comet与ChatGPT_Atlas智能体浏览器间接提示词注入劫持1Password与代刷购物` |
| **企业 RAG 零点击外带与日历记忆投毒（`EchoLeak` / `Promptware`）** | 未读外部邮件、含 Unicode 标签字符（`U+E0000`）的日历日程 | `CVE-2025-32711` 借 Teams 代理白名单域名零点击外带 OneDrive/邮件机密；日历毒化 `Gemini` 长期记忆跨代理操控智能家居与摄像头 | `[事件] Microsoft_Copilot零点击外带EchoLeak与Google_Gemini日历Promptware越权` |

## 十一、即时通讯关联设备配对码劫持与 iMessage/RCS 激活绑卡盗刷（Hop 15 新增）

| 攻击原语 | 端侧强迫交互链 | 绕过的安全机制 | 代表事件 |
| :--- | :--- | :--- | :--- |
| **单手机 8 位关联设备配对码代理（`GhostPairing`）** | 熟人私信发假照片/投票页 -> 输手机号 -> 钓鱼页回显 WhatsApp 8 位设备绑定码并提供一键复制 -> 诱导点开原生通知粘贴 | 规避单机无法扫本机屏幕二维码限制，且 WhatsApp 将 8 位绑定码视作已认证因素**直接绕过 6 位二步验证 PIN** | `[事件] WhatsApp_GhostPairing八位配对码钓鱼与语音信箱默认PIN接管盗号` |
| **群邀请深链调包（`sgnl://linkdevice`）与语音信箱默认 PIN** | 克隆 `signal.group` 将加群脚本偷换为 `sgnl://linkdevice?uuid=...`；或凌晨占线触发语音验证码落入运营商信箱后用 `0000`/`1234` 远程提取 | 免密码直接唤起客户端原生关联设备弹窗；绕过短信拦截与锁屏通知 | `[事件] Signal与WhatsApp假安全客服机器人与sgnl深链关联设备劫持（UNC5792与Star_Blizzard）` |
| **iMessage/RCS 回复 `Y` 激活链接 + 移动钱包异地绑卡（`Darcula v3`）** | 诱导收件人回复 `Y` 后退出重进激活 iOS 超链接 -> 填卡号后后台同步在攻击者手机发起 Apple/Google Pay 绑卡 -> 骗取绑卡 OTP 后经 `Z-NFC` 贴卡中继盗刷 | 绕过传统短信网关拦截与 iOS 陌生链接禁用保护，将一次性钓鱼转化为持久化移动钱包 NFC 盗刷 | `[事件] Darcula_v3与Lighthouse与Lucid工业化RCS_iMessage钓鱼绑定Apple_Pay盗刷` |
