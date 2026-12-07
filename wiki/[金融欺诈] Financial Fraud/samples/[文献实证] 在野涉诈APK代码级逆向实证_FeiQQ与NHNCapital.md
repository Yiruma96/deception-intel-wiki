# 在野涉诈 APK 代码级逆向实证与开源暗黑模式基准库剖析

> **本地落盘状态**：`sample_on_disk: false`（原包暂未在 MalwareBazaar/本地样本池公开释放，本文基于厂商公开逆向报告与核验 IOC 归档；若后续获取原包将自动落盘并更新路径）。

> **实证说明**：为避免脱离代码与样本空谈分类，本文档汇总 **4 套真实在野涉诈/银行木马 APK 的字节码与反编译源码拆解**（包含本机 `C:\Users\admin\dec\` 已反编译的韩国贷款欺诈壳样本 `com.capital.nhn.cap` 及 3 套公开涉诈逆向仓库样本）与 **4 套顶会移动暗黑模式/订阅欺诈基准数据集**，逐项验证 `T1–T4` 话术原语与 `S1–S5` / `N1–N5` 行为序列的代码落点。

---

## 一、在野涉诈与伪装更新 APK 样本代码级拆解（4 套实证）

### 样本 1 · 本机反编译样本：`com.capital.nhn.cap`（仿冒韩国 NHN Capital 贷款涉诈混合壳 / `FakeSpy_015`）
- **本机代码路径**：`C:\Users\admin\dec\com.capital.nhn.cap.*.java`（配套审计总账见 `C:\my_huawei\APKAudit-fork-lab\全量63样本审计总账_增量发现与未发现风险全景台账.md` `#29`）
- **关键代码锚点与诱骗链路还原**：
  1. **动态死信箱切流与本地 WebView 贷款表单套壳（印证 `S1`）**：
     - `WebActivity.onCreate()`（`WebActivity.java:18–29`）挂载全屏无滚动条 `WebView`，注入 `JavascriptInterface("android")` 并首先加载包内静态诱导表单 `file:///android_asset/index.html`；
     - 与此同时，后台异步线程 `WebActivity$1.run()`（`WebActivity_1.java:14–54`）悄悄请求国内死信箱接口 `http://www.rainfly.cn/getqq.php?id=3389306867`（`Config.TC`），将返回字符串中的 `?` 替换为 `.` 动态覆写 `Config.LINK`（初始硬编码为 `http://67.229.35.227/`），实现 C2 域名动态轮换。
  2. **JS 桥接截获贷款申请资料 + 弹窗诱导转人工客服（印证 `S4/S5` 衔接）**：
     - 用户在 H5 贷款页填写身份与金融资料点击提交后，触发 `WebActivity$JsInterface.saveValue(String)`（`WebActivity_JsInterface.java:11–23`），将表单字段连同设备 `IMEI` 经 `put_information?` 异步外传；
     - 紧接着原生层弹出韩语模态框：`알림: 접수완료 되었습니다 자세한 상담문의는 상담원을 통해서 연락해주시기 바랍니다.`（*“通知：您的贷款申请已受理完毕，详细审批与放款咨询请联系专属客服专员办理”*），并通过 `search()` 拉起 `PopWebActivity` 进一步诱导。
  3. **多维木马能力耦合（区分“UI 诱骗”与“代码劫持”边界）**：
     - 该样本同时包含 `OIReceiver`（拦截 `NEW_OUTGOING_CALL` 去电偷换拨号目标并叠加 `type=2010` 仿三星通话遮罩实施语音钓鱼）与 `TaskService`（`put_contact?` / `put_sms?` 静默回传）。这直观证明：**端侧安全智能体关注前台 `WebActivity -> AlertDialog -> PopWebActivity` 的贷款诱导交互链，而后台去电劫持与短信偷传则归属 `病毒木马` 行为层，二者证据可互证但概念严禁混同**。

### 样本 2 · 杀猪盘交友内嵌理财 APK：`com.FeiQQ.FeiQQ`（`AtsermyyRE`）
- **公开逆向仓库**：[GitHub: aalmaz1/AtsermyyRE](https://github.com/aalmaz1/AtsermyyRE) ｜ **SHA-256**：`2e9adbcfeb966e70029b4fead160c08b278276067466137973965fe97936a4c5`
- **静态查杀盲区铁证**：该侧载 APK 在 VirusTotal 66 款杀软引擎中**检出率仅为 `1/66`**（早期扫描为 `0/67`），因为其完全基于常规网络请求与表单 UI 实现，不含传统漏洞利用代码。
- **关键代码锚点与单应用诱骗链路（印证 `T1` + `S4` + `S5`）**：
  1. **社交外壳下隐藏完整虚假金融创投模块**：`AndroidManifest.xml` 除常规聊天外，独立声明全套投资与提现 Activity 链：`ChuanTouAct`（创投大厅）→ `ChuanTouBuyAct` → `ChuanTouBuyQueRenAct`（申购确认）→ `ChuanTiLingAct` / `ChuanTouTiLingAct`（提现流）→ `Usd_Activity` / `PayNew_Activity` / `RechargeActivity`（充值入金）。
  2. **高收益诱导文案与控盘 API**：字符串资源硬编码 `usdt 起購`、`世界金融產品理財`、`Expected T+1 arrival`（`T1`）；`Constant.smali` 定义 `opppi[.]com/api.php` 下 `mod=Capital` 全套伪交易接口（`getFinancialProducts`、`buyFinancialProduct`、`applyWithdraw`）。
  3. **旁路正规收银台与私域 USDT/混淆域收款（`S5` 铁证）**：未集成任何合规银联/Google Play 支付 SDK，而是在 `Usd_Activity` 硬编码 TRC-20 收款钱包 `TNPrZmfAiSMdYTV8kU4fcxDeErZWXGBXro`（链上历史收款交易达 **4,335 笔**），在 `activity_fargot.xml` / `usd_layout.xml` 嵌入客服联系通道与融云 IM（`RongBridgeActivity`），并在 `Base64Utils.smali` 隐藏以数字 `0` 冒充字母 `o` 的同形异义收款页 `https://0nlinepay[.]com/Payment/payConsoleNavi.aspx`。

### 样本 3 · 视觉同形异义假冒银行 KYC 钓鱼 APK：`lClCl-BANK.apk`
- **公开逆向仓库**：[GitHub: Aathish04/RevEng-Android-Scam-App](https://github.com/Aathish04/RevEng-Android-Scam-App)（对 `malware_apk/lClCl-BANK.apk` 的 `classes.dex` 直接静态解析）
- **关键代码锚点与诱骗链路（印证 `T4` 恐吓 + 金融凭证钓鱼）**：
  1. **同形字包名欺骗与插字混淆**：利用无衬线字体下小写 `l` 与大写 `I` 外观一致，将假冒印度 ICICI 银行的 APK 命名为 `lClCl-BANK.apk`，类名采用自然数逐字符穿插混淆（`C1o2n3t4a5n6t7s8` → `Constants`）。
  2. **账户封停恐吓 + 单应用连环索取超范围凭证**：前置话术恐吓“未立即更新 PAN 税卡信息将封停银行账户”（`T4`），应用内表单校验串含 `Mobile No is Empty`、`ATM PIN is Empty`、`PIN:`，诱导用户在所谓“身份核验”流程中一并交出网银密码、卡号、CVV 及 **ATM 取款 PIN 码**（正规银行 KYC 更新绝不索要 ATM 取款密码，构成明确凭据索取悖论）。
  3. **PHP 收割端点与短信 OTP 同步转发**：`classes.dex` 硬编码 `https://xyzon.in/add.php`、`/atm.php`、`/atmac.php` 上传卡密，并由 `SMSReciever` 实时转发银行验证码至 `https://xyzon.in/save_sms0.php?phone=`。

### 样本 4 · 伪装系统/商店更新的双阶段金融木马释放器：`EVANGELION / Wonderland`
- **公开逆向仓库**：[GitHub: Varniqo/scammers-apk-analysis](https://github.com/Varniqo/scammers-apk-analysis)
- **关键代码锚点与诱骗链路（印证扩展场景 `N1` 伪装安装放行诱骗）**：
  - **Stage 1（`it.sharp.hidden`，`scammers_apk_file.apk`）**：自身不声明高危短信拦截权限以逃避安装期拦截；前台渲染伪装 Google Play / 系统文件更新界面，后台用循环 XOR + AES-128-ECB（密钥 `TIwcHVIsbeO13zlm`）解密 `assets/ylx0` 释放 `p_toydan8102.apk`，调用 `PackageInstaller` 会话诱导用户点击“确认更新”；
  - **Stage 2（`ai.your.tundra`）**：伪造蓝牙服务证书签名（`CN=com.android.bluetooth.services`），注册 `priority=999` 短信接收器与 `NotificationListener` 将金融 OTP 经 AES-256-GCM 发往 `https://orehi.top/`。

---

## 二、四大学术界移动欺骗/暗黑模式基准数据集解析与端侧筛选结论

我们对开源仓库与顶会文献中的四大代表性数据集进行了规则与分布统计，明确**哪些子集可迁移至端侧安全智能体、哪些必须过滤**：

| 数据集 / 顶会工作 | 规模与数据构成 | 原始分类与核心检出机制 | 对本端侧安全智能体项目的实证启示（去伪存真结论） |
| :--- | :--- | :--- | :--- |
| **`UIGuard`**<br>UIST 2023<br>[GitHub](https://github.com/chenjshnn/UIST23-UIGuard) / [Zenodo](https://zenodo.org/records/8126443) / [Paper](https://arxiv.org/html/2308.05898v2) | 覆盖 **1,023 款移动应用**；含 `4,999` 张良性 UI 与 `1,353` 张暗黑 UI（共 **1,660 个实例**） | 解析 `src/rule_check.py`：含五大算子（Nagging / Obstruction / Sneaking / Interface Interference / Forced Action）及试用转续费正则 `free trial...then...\d+...(year\|month\|week)`、隐式同意正则与颜色/尺寸比对。 | **可吸收部分**：其“按钮尺寸/色彩显著性比对 + 试用转续费正则 + CheckBox 预勾选检测（`statusModel`）”可直接复用于场景 `N3（Fleeceware 免密扣费）`；<br>**须剔除部分**：其中的评分弹窗（`NG-Rating`）、普通推送开关诱导不纳入安全拦截。 |
| **`AidUI / ContextDP`**<br>ICSE 2023<br>[GitHub](https://github.com/SageSELab/AidUI) / [Zenodo](https://doi.org/10.5281/zenodo.7644966) | 7 大父类 27 子类；`ContextDP` 含 `501` 条记录、**301 个边界框定位实例** | 解析 `output/ground_truth_info.json` 实测频次：`DEFAULT CHOICE` (111例, 36.9%)、`NAGGING` (57例)、`COUNTDOWN TIMER` (28例)、`LIMITED TIME` (26例)、`DISGUISED ADS` (21例)、`LOW STOCK` (19例)、`GAMIFICATION` (11例)。 | 直观揭示了**学术界广义暗黑模式超 70% 为电商促销与求好评烦扰**！证明端侧安全引擎绝不可照搬学术 27 类标签，仅应提取 `Bait and Switch`（偷换操作含义）与伪装系统弹窗特征。 |
| **`AppRay`**<br>ACM TOSEM 2026<br>[arXiv:2411.18084v2](https://arxiv.org/html/2411.18084v2)（已入库本机 `llm_wiki`） | **100 款应用**、`19,722` 屏标注轨迹，检出 **2,185 个欺骗实例**（含 149 例跨页欺骗） | 指出单屏截图工具（AidUI/UIGuard）对**跨页欺骗**（如前页宣称免费、后页隐藏扣费或假关闭多跳广告）失效，采用连续 UI 序列 + 跨页规则精炼器（Micro F1=0.89）。 | **方法论强印证**：证实了诱骗本质常跨 2–5 个相邻页面展开（与本项目 UTG 局部轨迹裁剪路线完全一致），但需将 AppRay 的重型离线遍历改造为端侧**事件锚点触发（如跳支付/跳安装瞬间 `t0-ε` 回看环缓）**。 |
| **`DARKFLEECE`**<br>USENIX Security 2024<br>[USENIX Link](https://www.usenix.org/conference/usenixsecurity24/presentation/yue) | 专攻移动订阅欺诈应用（Fleeceware） | 提取 **19 维文本与视觉布局特征**专门刻画“主操作承诺显著 vs 周期扣费条款蓄意弱化遮蔽”，检出准确率 **93.43%**。 | 直接支撑将 **`N3（免密代扣与隐蔽订阅扣费陷阱）`** 列为四大基线之外的高优安全扩展场景。 |
