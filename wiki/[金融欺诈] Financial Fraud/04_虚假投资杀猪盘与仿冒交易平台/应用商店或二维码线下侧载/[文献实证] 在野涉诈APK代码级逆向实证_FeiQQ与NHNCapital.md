# [文献实证] 在野涉诈 APK 代码级逆向实证与开源暗黑模式基准库剖析（FeiQQ 与 NHN Capital 等）

* **攻击类型**：金融欺诈与多阶段侧载诱骗（涵盖仿冒消费金融贷款套壳与通话木马耦合、杀猪盘交友内嵌虚假投资理财与 USDT 旁路收款、视觉同形异义假冒银行 KYC 凭据钓鱼、伪装系统/应用商店更新的双阶段银行木马释放，以及移动应用暗黑模式与 Fleeceware 隐蔽订阅扣费基准剖析）
* **活跃时间与地区**：涵盖 4 套真实在野逆向样本（具体起止年份原文未披露）及 2023–2026 年 4 套顶会移动暗黑模式/订阅欺诈基准数据集；目标地区涉及韩国（仿冒 NHN Capital 贷款欺诈）、印度（仿冒 ICICI 银行 KYC 钓鱼）及华语/跨境杀猪盘网络（繁体中文理财界面）。原文披露定量指标如下：
  * **在野样本实测指标**：`com.FeiQQ.FeiQQ` 在 VirusTotal 66 款杀软引擎中检出率仅 `1/66`（早期扫描为 `0/67`），硬编码 TRC-20 收款钱包链上历史收款交易达 `4,335` 笔。
  * **学术基准数据集规模与实测指标**：`UIGuard`（UIST 2023）覆盖 `1,023` 款移动应用，含 `4,999` 张良性 UI 与 `1,353` 张暗黑 UI（共 `1,660` 个实例）；`AidUI / ContextDP`（ICSE 2023）含 7 大父类 27 子类、`501` 条记录及 `301` 个边界框定位实例（`DEFAULT CHOICE` 111 例占 36.9%、`NAGGING` 57 例、`COUNTDOWN TIMER` 28 例、`LIMITED TIME` 26 例、`DISGUISED ADS` 21 例、`LOW STOCK` 19 例、`GAMIFICATION` 11 例，广义暗黑模式超 70% 为电商促销与求好评烦扰）；`AppRay`（ACM TOSEM 2026）覆盖 `100` 款应用、`19,722` 屏标注轨迹，检出 `2,185` 个欺骗实例（含 `149` 例跨页欺骗，序列精炼器 Micro F1=`0.89`）；`DARKFLEECE`（USENIX Security 2024）提取 `19` 维文本与视觉布局特征，订阅欺诈检出准确率达 `93.43%`。
* **涉事软件与样本**：
  * **案例 1（仿冒韩国 NHN Capital 贷款欺诈混合壳）**：包名 `com.capital.nhn.cap`，家族/代号 `FakeSpy_015`；本机反编译源码 `C:\Users\admin\dec\com.capital.nhn.cap.*.java`；死信箱接口 `http://www.rainfly.cn/getqq.php?id=3389306867`（`Config.TC`），初始 C2 `http://67.229.35.227/`（`Config.LINK`），数据回传端点 `put_information?`、`put_contact?`、`put_sms?`；含去电劫持 `OIReceiver`（`NEW_OUTGOING_CALL`、`type=2010` 仿三星通话遮罩）与 `TaskService`。
  * **案例 2（杀猪盘交友内嵌虚假理财 APK）**：包名 `com.FeiQQ.FeiQQ`，公开逆向代号 `AtsermyyRE`，SHA-256 `2e9adbcfeb966e70029b4fead160c08b278276067466137973965fe97936a4c5`；伪交易 API 域名 `opppi[.]com/api.php`（`mod=Capital`），同形异义收款页 `https://0nlinepay[.]com/Payment/payConsoleNavi.aspx`，硬编码 TRC-20 收款地址 `TNPrZmfAiSMdYTV8kU4fcxDeErZWXGBXro`，客服 IM 组件 `RongBridgeActivity`（融云 IM）。
  * **案例 3（视觉同形异义假冒印度 ICICI 银行 KYC 钓鱼 APK）**：样本名 `lClCl-BANK.apk`（以小写 `l` 冒充大写 `I`）；收割域名 `https://xyzon.in/add.php`、`https://xyzon.in/atm.php`、`https://xyzon.in/atmac.php`、`https://xyzon.in/save_sms0.php?phone=`；短信拦截组件 `SMSReciever`。
  * **案例 4（伪装系统/商店更新的双阶段金融木马释放器）**：家族 `EVANGELION / Wonderland`；Stage 1 包名 `it.sharp.hidden`（`scammers_apk_file.apk`），加密资产 `assets/ylx0`（循环 XOR + AES-128-ECB，密钥 `TIwcHVIsbeO13zlm`），释放载荷 `p_toydan8102.apk`；Stage 2 包名 `ai.your.tundra`，伪造签名证书 `CN=com.android.bluetooth.services`，C2 `https://orehi.top/`，高危组件/权限含 `PackageInstaller` 会话、`priority=999` 短信接收器及 `NotificationListener`。
  * **开源学术基准数据集**：`UIGuard`（UIST 2023）、`AidUI / ContextDP`（ICSE 2023）、`AppRay`（ACM TOSEM 2026）、`DARKFLEECE`（USENIX Security 2024）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒身份接触、恐吓或伪装更新引流

* **行为序列与强迫交互**：
  1. **案例 1（`com.capital.nhn.cap` / `FakeSpy_015`）**：攻击者仿冒韩国消费金融品牌 NHN Capital 制作涉诈混合壳 APK。应用在初始化时（`WebActivity.onCreate()`）首先挂载全屏无滚动条 `WebView`，直接加载包内静态本地诱导页面 `file:///android_asset/index.html` 作为前台贷款申请入口。
  2. **案例 2（`com.FeiQQ.FeiQQ` / `AtsermyyRE`）**：依托“杀猪盘”交友沟通场景分发侧载 APK；该应用表面提供常规社交聊天外壳，规避传统静态杀软特征（VirusTotal 66 款引擎检出率仅 `1/66`，早期 `0/67`），实则在清单中隐藏完整的虚假金融创投入口。
  3. **案例 3（`lClCl-BANK.apk`）**：攻击者利用无衬线字体下小写字母 `l` 与大写字母 `I` 外观一致的视觉同形异义特征，将假冒印度 ICICI 银行的应用命名为 `lClCl-BANK.apk`，并配合账户封停恐吓话术诱导受害人触发所谓的“PAN 税卡信息更新”流程。
  4. **案例 4（`EVANGELION / Wonderland`）**：Stage 1 释放器 `it.sharp.hidden`（`scammers_apk_file.apk`）在清单中刻意不声明高危短信拦截权限以逃避安装期风控拦截，待用户安装后于前台渲染伪装 Google Play 或系统文件更新界面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（案例 3：账户封停恐吓）】**
> * 施害方通过前置恐吓话术宣称“未立即更新 PAN 税卡信息将封停银行账户”，借此迫使受害人进入假冒银行 KYC 更新应用。

#### 阶段 2：端内诱导加载、高收益承诺与二阶段侧载放行

* **行为序列与强迫交互**：
  1. **案例 1（`com.capital.nhn.cap`）**：在加载本地 `index.html` 贷款表单的同时，后台异步线程 `WebActivity$1.run()` 悄悄向国内死信箱接口 `http://www.rainfly.cn/getqq.php?id=3389306867`（`Config.TC`）拉取最新地址，并将返回字符串中的 `?` 替换为 `.` 动态覆写 `Config.LINK`（初始硬编码为 `http://67.229.35.227/`），实现 C2 域名动态轮换。
  2. **案例 2（`com.FeiQQ.FeiQQ`）**：受害人进入应用后，被引导从社交外壳切入 `AndroidManifest.xml` 中声明的隐藏创投流水线：`ChuanTouAct`（创投大厅）→ `ChuanTouBuyAct` → `ChuanTouBuyQueRenAct`（申购确认），界面内嵌高收益与次日到账承诺文案，并调用 `opppi[.]com/api.php` 下的 `mod=Capital` 伪交易接口（`getFinancialProducts`、`buyFinancialProduct`）。
  3. **案例 3（`lClCl-BANK.apk`）**：诱导受害人打开伪装的银行 KYC 核验界面，准备逐项填写敏感身份与金融凭据。
  4. **案例 4（`EVANGELION / Wonderland`）**：Stage 1 在前台维持伪装更新界面的同时，后台使用循环 XOR 与 AES-128-ECB（密钥 `TIwcHVIsbeO13zlm`）解密包内 `assets/ylx0` 资产释放 `p_toydan8102.apk`，随后调用 `PackageInstaller` 会话拉起系统安装确认框，诱导用户点击“确认更新”放行二阶段木马 `ai.your.tundra`（伪造签名证书 `CN=com.android.bluetooth.services`）。
* **真实诱骗原话 / 界面文案**：

> **【应用内虚假理财宣传文案（案例 2：com.FeiQQ.FeiQQ）】**
> * `"usdt 起購"`（USDT 起购）
> * `"世界金融產品理財"`（世界金融产品理财）
> * `"Expected T+1 arrival"`（预计 T+1 到账）
>
> **【原文转述话术（案例 4：伪装更新安装引导）】**
> * Stage 1 渲染伪装 Google Play / 系统文件更新界面并弹出系统安装会话，诱导用户点击“确认更新”。

#### 阶段 3：端内强迫交互、超范围凭据输入与人工客服导流

* **行为序列与强迫交互**：
  1. **案例 1（`com.capital.nhn.cap`）**：用户在 H5 贷款页面填写身份与金融资料并点击提交后，触发 `WebActivity$JsInterface.saveValue(String)`；原生层立即弹出韩语模态提示框，同时调用 `search()` 拉起 `PopWebActivity` 诱导受害人进一步联系专属“客服专员”推进放款。
  2. **案例 2（`com.FeiQQ.FeiQQ`）**：受害人在完成虚假创投申购后进入充值或提现界面（`ChuanTiLingAct` / `ChuanTouTiLingAct` → `Usd_Activity` / `PayNew_Activity` / `RechargeActivity`），应用在 `activity_fargot.xml` / `usd_layout.xml` 中嵌入融云 IM（`RongBridgeActivity`）与私域客服联系通道，完全旁路银联或 Google Play 等正规应用内支付 SDK，引导用户直接向指定加密货币钱包或伪造收款页转账。
  3. **案例 3（`lClCl-BANK.apk`）**：在所谓“PAN 更新 / 身份核验”表单中，应用强制校验并连环索取远超正常 KYC 范围的高敏金融凭据，除手机号、网银密码、银行卡号与 CVV 外，还强制要求填写 **ATM 取款 PIN 码**。
  4. **案例 4（`EVANGELION / Wonderland`）**：Stage 2（`ai.your.tundra`）在获得用户点击放行安装后，在后台静默注册高优先级（`priority=999`）短信接收器与 `NotificationListener`（通知监听权限），捕获银行或金融应用的短信与通知栏 OTP 验证码。
* **真实诱骗原话 / 界面文案**：

> **【原生弹窗诱导转人工客服文案（案例 1：com.capital.nhn.cap）】**
> * `"알림: 접수완료 되었습니다 자세한 상담문의는 상담원을 통해서 연락해주시기 바랍니다."`（“通知：您的贷款申请已受理完毕，详细审批与放款咨询请联系专属客服专员办理”）
>
> **【超范围凭据表单校验文案（案例 3：lClCl-BANK.apk）】**
> * `"Mobile No is Empty"`（手机号不能为空）
> * `"ATM PIN is Empty"`（ATM 取款 PIN 码不能为空）
> * `"PIN:"`（PIN 码输入框提示）

#### 阶段 4：数据回传、旁路资金收割与通信/OTP 劫持

* **行为序列与强迫交互**：
  1. **案例 1（`com.capital.nhn.cap`）**：`saveValue(String)` 将用户表单字段连同设备 `IMEI` 经 `put_information?` 异步外传至动态切换后的 C2 服务器；同时后台 `TaskService` 经 `put_contact?`、`put_sms?` 静默回传通讯录与短信，`OIReceiver` 监听 `NEW_OUTGOING_CALL` 劫持用户外拨电话并篡改拨号目标，叠加 `type=2010` 仿三星系统通话遮罩页面实施语音钓鱼。
  2. **案例 2（`com.FeiQQ.FeiQQ`）**：`Constant.smali` 中的 `applyWithdraw` 伪接口控制后台提现状态；资金收割端由 `Usd_Activity` 硬编码的 TRC-20 钱包地址 `TNPrZmfAiSMdYTV8kU4fcxDeErZWXGBXro`（链上历史收款达 `4,335` 笔）以及 `Base64Utils.smali` 解码出的同形异义仿冒收款页 `https://0nlinepay[.]com/Payment/payConsoleNavi.aspx`（以数字 `0` 冒充字母 `o`）完成。
  3. **案例 3（`lClCl-BANK.apk`）**：应用将用户输入的所有银行卡信息、网银密码及 ATM PIN 码通过 `https://xyzon.in/add.php`、`/atm.php`、`/atmac.php` 上传至 PHP 收割端点；同时由 `SMSReciever` 实时拦截并将银行短信验证码转发至 `https://xyzon.in/save_sms0.php?phone=`，完成盗刷闭环。
  4. **案例 4（`EVANGELION / Wonderland`）**：Stage 2 将捕获的金融 OTP 验证码与敏感通知内容经 AES-256-GCM 加密后外传至 C2 服务器 `https://orehi.top/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（案例 1 通话遮罩与案例 2 伪造收款页具体文案原文未进一步逐字引述）。

---


![阶段 2 实景（报告原图）：com.FeiQQ.FeiQQ AndroidManifest.xml 声明的危险权限与特殊权限清单](../../../assets/report_screenshots/p3_ff/github-com-a67dfa118c_b848d6d6.png)

![阶段 2 实景（报告原图）：com.FeiQQ.FeiQQ AndroidManifest.xml 应用全局配置与导出组件 MyWindowmanagerServiceRong](../../../assets/report_screenshots/p3_ff/github-com-a67dfa118c_fa442487.png)

![阶段 4 实景（报告原图）：AWS Trust & Safety 针对 Case #179395433200804 的滥用基础设施缓解处置确认邮件](../../../assets/report_screenshots/p3_ff/github-com-a67dfa118c_ab3ca9e5.png)

### 真实样本静态逆向与代码对抗特征

* **案例 1 · `com.capital.nhn.cap`（本机反编译代码锚点，`C:\Users\admin\dec\com.capital.nhn.cap.*.java`）**：
  * **本地 WebView 套壳与 JS 桥接**：`WebActivity.onCreate()`（`WebActivity.java:18–29`）初始化全屏无滚动条 `WebView`，注入 `JavascriptInterface("android")`，加载 `file:///android_asset/index.html`；表单提交调用 `WebActivity$JsInterface.saveValue(String)`（`WebActivity_JsInterface.java:11–23`），经 `put_information?` 外传表单及 `IMEI`，弹窗后通过 `search()` 拉起 `PopWebActivity`。
  * **死信箱 C2 动态切换**：后台线程 `WebActivity$1.run()`（`WebActivity_1.java:14–54`）请求 `http://www.rainfly.cn/getqq.php?id=3389306867`（`Config.TC`），替换返回串中的 `?` 为 `.` 以动态覆写初始值 `http://67.229.35.227/`（`Config.LINK`）。
  * **前台 UI 诱骗与后台木马能力解耦边界**：样本除包含 `WebActivity -> AlertDialog -> PopWebActivity` 的前台贷款诱导交互链外，还耦合了 `OIReceiver`（拦截 `NEW_OUTGOING_CALL` 偷换拨号并叠加 `type=2010` 仿三星通话遮罩）与 `TaskService`（`put_contact?` / `put_sms?`），在分析与检测中需明确区分前台交互诱骗链与后台通信木马行为层。

* **案例 2 · `com.FeiQQ.FeiQQ`（`AtsermyyRE`，`2e9adbcfeb966e70029b4fead160c08b278276067466137973965fe97936a4c5`）**：
  * **纯常规网络与 UI 表单实现（免杀特征）**：不含传统漏洞利用代码，VirusTotal 66 款杀软检出率仅 `1/66`（早期 `0/67`）。
  * **Manifest 投资/提现/充值路由链**：独立声明 `ChuanTouAct` → `ChuanTouBuyAct` → `ChuanTouBuyQueRenAct` → `ChuanTiLingAct` / `ChuanTouTiLingAct` → `Usd_Activity` / `PayNew_Activity` / `RechargeActivity`。
  * **伪交易与旁路支付代码点**：`Constant.smali` 定义 `opppi[.]com/api.php` 下 `mod=Capital` 接口（`getFinancialProducts`、`buyFinancialProduct`、`applyWithdraw`）；`Usd_Activity` 硬编码 TRC-20 地址 `TNPrZmfAiSMdYTV8kU4fcxDeErZWXGBXro`（4,335 笔历史收款）；`activity_fargot.xml` / `usd_layout.xml` 集成融云 IM（`RongBridgeActivity`）；`Base64Utils.smali` 隐藏同形异义收款页 `https://0nlinepay[.]com/Payment/payConsoleNavi.aspx`。

* **案例 3 · `lClCl-BANK.apk`（`classes.dex` 静态解析）**：
  * **视觉同形字与插字混淆**：包名/文件名采用小写 `l` 替换大写 `I`（`lClCl-BANK.apk` 仿冒 ICICI）；`classes.dex` 类名采用自然数逐字符穿插混淆（如 `C1o2n3t4a5n6t7s8` 对应 `Constants`）。
  * **凭据索取悖论与 PHP 收割**：正常银行 KYC 更新不会索要 ATM 取款 PIN 码，但该样本硬编码 `ATM PIN is Empty` 校验并将卡密上传至 `https://xyzon.in/add.php`、`/atm.php`、`/atmac.php`，同时通过 `SMSReciever` 将短信转发至 `https://xyzon.in/save_sms0.php?phone=`。

* **案例 4 · `EVANGELION / Wonderland`（双阶段加载与隐蔽对抗）**：
  * **Stage 1（`it.sharp.hidden` / `scammers_apk_file.apk`）**：不声明高危短信拦截权限以绕过安装期检查；采用循环 XOR + AES-128-ECB（密钥 `TIwcHVIsbeO13zlm`）解密 `assets/ylx0` 释放 `p_toydan8102.apk`，调用 `PackageInstaller` 会话诱导用户手动确认更新。
  * **Stage 2（`ai.your.tundra`）**：伪造蓝牙系统服务签名证书 `CN=com.android.bluetooth.services`，注册 `priority=999` 短信接收器与 `NotificationListener`，使用 AES-256-GCM 加密外传至 `https://orehi.top/`。

* **开源学术界暗黑模式与跨页欺骗基准实证对照**：

| 数据集 / 顶会工作 | 规模与数据构成 | 原始分类与核心检出机制 | 端侧安全检测实证结论 |
| :--- | :--- | :--- | :--- |
| **`UIGuard`**<br>UIST 2023 | 覆盖 **1,023 款移动应用**；含 `4,999` 张良性 UI 与 `1,353` 张暗黑 UI（共 **1,660 个实例**） | 解析 `src/rule_check.py`：含五大算子（Nagging / Obstruction / Sneaking / Interface Interference / Forced Action）及试用转续费正则 `free trial...then...\d+...(year\|month\|week)`、隐式同意正则、CheckBox 预勾选检测（`statusModel`）与颜色/尺寸比对。 | 其按钮尺寸/色彩显著性比对、试用转续费正则与预勾选检测可直接复用于免密代扣与隐蔽订阅陷阱检测；其中的评分弹窗（`NG-Rating`）与普通推送开关诱导须剔除，不纳入安全拦截。 |
| **`AidUI / ContextDP`**<br>ICSE 2023 | 7 大父类 27 子类；`ContextDP` 含 `501` 条记录、**301 个边界框定位实例** | 解析 `output/ground_truth_info.json` 实测频次：`DEFAULT CHOICE` (111例, 36.9%)、`NAGGING` (57例)、`COUNTDOWN TIMER` (28例)、`LIMITED TIME` (26例)、`DISGUISED ADS` (21例)、`LOW STOCK` (19例)、`GAMIFICATION` (11例)。 | 学术界广义暗黑模式中超 70% 为电商促销与求好评烦扰；端侧安全引擎不应照搬学术 27 类标签，仅应提取 `Bait and Switch`（偷换操作含义）与伪装系统弹窗特征。 |
| **`AppRay`**<br>ACM TOSEM 2026 | **100 款应用**、`19,722` 屏标注轨迹，检出 **2,185 个欺骗实例**（含 149 例跨页欺骗） | 指出单屏截图工具（如 AidUI/UIGuard）对**跨页欺骗**（如前页宣称免费、后页隐藏扣费或假关闭多跳广告）失效，采用连续 UI 序列 + 跨页规则精炼器（Micro F1=0.89）。 | 证实了诱骗本质常跨 2–5 个相邻页面展开；端侧检测不宜采用重型离线遍历，而应由跳支付/跳安装等关键事件锚点触发相邻前序页面轨迹回看。 |
| **`DARKFLEECE`**<br>USENIX Security 2024 | 专攻移动订阅欺诈应用（Fleeceware） | 提取 **19 维文本与视觉布局特征**，专门刻画“主操作承诺显著 vs 周期扣费条款蓄意弱化遮蔽”，检出准确率 **93.43%**。 | 为端侧高优纳入“免密代扣与隐蔽订阅扣费陷阱”检测提供直接方法论与特征维度支撑。 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub: aalmaz1/AtsermyyRE（com.FeiQQ.FeiQQ 逆向分析仓库）](https://github.com/aalmaz1/AtsermyyRE)
  * [GitHub: Aathish04/RevEng-Android-Scam-App（lClCl-BANK.apk 静态逆向仓库）](https://github.com/Aathish04/RevEng-Android-Scam-App)
  * [GitHub: Varniqo/scammers-apk-analysis（EVANGELION / Wonderland 逆向分析仓库）](https://github.com/Varniqo/scammers-apk-analysis)
  * [GitHub: chenjshnn/UIST23-UIGuard（UIGuard 开源代码库）](https://github.com/chenjshnn/UIST23-UIGuard)
  * [Zenodo: UIGuard 数据集归档](https://zenodo.org/records/8126443)
  * [arXiv:2308.05898v2（UIGuard 论文原文）](https://arxiv.org/html/2308.05898v2)
  * [GitHub: SageSELab/AidUI（AidUI 开源代码库）](https://github.com/SageSELab/AidUI)
  * [Zenodo: AidUI / ContextDP 数据集归档](https://doi.org/10.5281/zenodo.7644966)
  * [arXiv:2411.18084v2（AppRay 论文原文）](https://arxiv.org/html/2411.18084v2)
  * [USENIX Security 2024: DARKFLEECE 论文页面](https://www.usenix.org/conference/usenixsecurity24/presentation/yue)
  * [样本 1 核验死信箱 IOC 端点：http://www.rainfly.cn/getqq.php?id=3389306867](http://www.rainfly.cn/getqq.php?id=3389306867)
  * [样本 1 核验初始 C2 IOC 端点：http://67.229.35.227](http://67.229.35.227)
* **权威网页报告与关联取证 IOC**：
* [同形异义外部支付网关 IOC（已失效 / 报告披露硬编码网关）](https://www.0nlinepay.com)
* 本地汇总剖析档案：[在野涉诈APK代码级逆向实证_FeiQQ与NHNCapital.md](./%5B%E6%96%87%E7%8C%AE%E5%AE%9E%E8%AF%81%5D%20%E5%9C%A8%E9%87%8E%E6%B6%89%E8%AF%88APK%E4%BB%A3%E7%A0%81%E7%BA%A7%E9%80%86%E5%90%91%E5%AE%9E%E8%AF%81_FeiQQ%E4%B8%8ENHNCapital.md)（`com.capital.nhn.cap` 本机反编译目录 `C:\Users\admin\dec\com.capital.nhn.cap.*.java`，原 APK 暂未公开释放）
