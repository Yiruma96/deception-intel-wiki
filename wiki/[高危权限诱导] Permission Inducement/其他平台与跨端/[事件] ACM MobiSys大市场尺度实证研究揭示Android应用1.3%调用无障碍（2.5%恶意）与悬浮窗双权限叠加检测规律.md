# [事件] ACM MobiSys大市场尺度实证研究揭示Android应用1.3%调用无障碍（2.5%恶意）与悬浮窗双权限叠加检测规律

* **攻击类型**：Android 悬浮窗（`SYSTEM_ALERT_WINDOW`）与无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）高危权限滥用、UI 覆盖劫持（Overlay-based Malware / Cloak and Dagger 攻击模式）及应用市场规模检测实证研究
* **活跃时间与地区**：样本采集期为 2017 年 1 月—5 月（T-Market 新提交与更新 APK）；检测系统于 2018 年 1 月正式集成至应用市场审核流程；研究成果于 2019 年 6 月 17—21 日发表于 ACM MobiSys ’19（韩国首尔）。关键定量指标如下：
  * **市场与样本规模**：腾讯应用宝（T-Market）自 2012 年上线以来累计发布超 600 万款应用（每日约 2000 万用户下载超 3000 万次 APK），自 2015 年 5 月起累计标记 240 万+恶意应用与 600 万+良性应用，日均审核约 1 万款新提交/更新应用。本研究抽取 2017 年 1–5 月提交并按 MD5 去重后的 **45 万**个唯一 APK 作为数据集，其中 **31.7%** 被标记为恶意应用（审核拦截前样本）。
  * **悬浮窗总体分布**：全数据集超 40% 的应用使用悬浮窗；**51%** 的恶意应用使用悬浮窗，而良性应用为 **36%**；Google Play 商店排名前 500 的热门应用中 **35.4%** 使用了悬浮窗。单应用平均悬浮窗数量方面，恶意应用均值 1.1 个（上限 12 个，91% 仅使用 1 个），良性应用均值 1.5 个（上限 28 个，72% 仅使用 1 个）。
  * **权限与双权叠加实证基线**：`SYSTEM_ALERT_WINDOW` 被 **46%** 的良性应用和 **75%** 的恶意应用请求（Google Play 自 2015 年 10 月起对其安装应用自动授予该权限）；`BIND_ACCESSIBILITY_SERVICE` 被 **1.3%** 的应用使用，其中 **2.5%** 为恶意应用；**同时使用 `BIND_ACCESSIBILITY_SERVICE` 与 `SYSTEM_ALERT_WINDOW` 双高危权限的应用仅占全市场 0.11%**，其中 **1.5%** 为恶意应用；`PACKAGE_USAGE_STATS` 被 **2.2%** 的应用使用（其中 **5.2%** 为恶意），同时使用 `PACKAGE_USAGE_STATS` 与悬浮窗的应用占 **0.36%**（其中 **6.4%** 为恶意）。
  * **高危特征强相关性（PCC）与隐蔽可见性**：使用 `TYPE_SYSTEM_ERROR` 悬浮窗的应用中 **84%** 为恶意（PCC = 0.69）；使用 `FLAG_FULLSCREEN` 的应用中 **82%** 为恶意（PCC = 0.68）；`FLAG_LAYOUT_IN_SCREEN` 的 PCC = 0.55；`RGBA_8888` 格式的应用中 **48%** 为恶意（PCC = 0.45）；相反，`TYPE_TOAST` 应用仅 **5%** 为恶意（PCC = -0.29），`FLAG_NOT_FOCUSABLE` 应用仅 **10%** 为恶意（PCC = -0.57）。程序可见但人眼实际不可见（`isReallyVisible=False`）的悬浮窗在恶意悬浮窗应用中占 **31.2%**（良性为 **15.6%**）。
  * **市场端拦截与 Google Play 外推检出**：OverlayChecker 部署于单台普通 x86 服务器（HP ProLiant DL-380，5×4 核 Xeon 2.50 GHz、32 GB RAM），单应用耗时 < 2 分钟（约 100 秒执行 5K Monkey 事件，达 76% `ActivityCoverage`），日检约 1 万款提交应用，随机森林模型精确率 **96%**、召回率 **96%**（对勒索软件召回率 **99%**、广告软件 **97%**、色情欺诈 **93%**、短信欺诈 **90%**）；对 Google Play 商店随机抽样 1 万款已上架应用，检出 22 款可疑应用并人工确认其中 **20 款（0.2%）** 存在未知恶意悬浮窗行为（约 3 天后被 Play 商店下架）。
* **涉事软件与样本**：
  * 涉事平台与公开数据集：腾讯应用宝（T-Market，`https://sj.qq.com/myapp/`）、Google Play Store；研究数据集公开于 `https://overlaychecker.github.io/`。
  * 点名检出的 Google Play 实测恶意案例应用：`Lock Screen Master`（同时调用 `SYSTEM_ALERT_WINDOW` 与 `BIND_ACCESSIBILITY_SERVICE` 导致极高恶意置信度）、`Du-Anti-virus`（论文 Figure 17 标注 `Du-Antivirus`，构造多个形状与位置异常的覆盖层）。
  * 核心权限与系统接口：`SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`WindowManagerGlobal.addView()`（System Window View Type 2000–2099）、`TYPE_SYSTEM_ERROR`、`TYPE_SYSTEM_ALERT`、`TYPE_PHONE`、`TYPE_SYSTEM_OVERLAY`、`TYPE_PRIORITY_PHONE`、`TYPE_TOAST`、`FLAG_FULLSCREEN`、`FLAG_LAYOUT_IN_SCREEN`、`FLAG_LAYOUT_NO_LIMITS`、`FLAG_WATCH_OUTSIDE_TOUCH`、`FLAG_NOT_FOCUSABLE`、`FLAG_NOT_TOUCH_MODAL`、`RGBA_8888`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用提交潜伏与高危权限静态声明

* **行为序列与强迫交互**：
  1. 攻击者将恶意功能包装为功能精简的常规工具类或防病毒/锁屏外壳应用（如 Google Play 上架的 `Lock Screen Master`、`Du-Anti-virus`），在 `AndroidManifest.xml` 中静态声明 `SYSTEM_ALERT_WINDOW`，以及放大攻击威力的 `BIND_ACCESSIBILITY_SERVICE` 或 `PACKAGE_USAGE_STATS`。
  2. 利用 Google Play 自 2015 年 10 月起的权限策略机制——对通过商店安装的应用自动授予 `SYSTEM_ALERT_WINDOW` 权限——绕过安装后的显式运行时弹窗拦截，直接获得跨应用绘制顶层 View 的基础能力。
  3. 恶意应用通常刻意精简非必要业务功能并压低静态引用覆盖率（45 万样本扫描显示平均应用仅 88% 的声明 Activity 在代码中被实际引用；动态 5K Monkey 事件下的 `ActivityCoverage` 均值恶意应用为 71%、中位数 63%，显著低于良性应用的均值 77%、中位数 75%），同时加入反模拟器检测逻辑隐藏恶意分支，规避应用商店常规指纹与启发式初筛。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：运行时动态构造 5 类欺骗性或隐蔽悬浮覆盖层

* **行为序列与强迫交互**：
  1. 当应用在终端设备运行时，恶意代码通过调用 `WindowManagerGlobal.addView()`（创建 Type 位于 `2000–2099` 区间的系统窗口视图）动态渲染顶层覆盖层，而非在静态配置中暴露全部布局参数。
  2. 根据论文 Figure 1 的实证分类，恶意应用在宿主视图（Host View）上方构造 5 类典型覆盖层形态：
     * **悬浮伪装控件（Float / UI Redressing）**：在宿主界面上方任意位置渲染小面积圆形或矩形控件，冒充当前界面的正常按钮诱使用户点击。
     * **全屏透明覆盖（Cover / Transparent Overlay）**：渲染全屏透明矩形完全遮盖宿主界面，令用户以为正在操作底层可见界面，实则所有输入均落入不可见的顶层覆盖层（常用于劫持锁屏输入密码或劫持系统权限确认弹窗）。
     * **镂空局部遮挡（Hollow out）**：局部遮挡宿主窗口、仅选择性露出特定区域，借上下文篡改误导用户对交互按钮真实含义的理解。
     * **单像素悬停陷阱（Single point / Hover）**：在屏幕中绘制面积极小（`Width < 0.7%` 或 `Height < 0.7%`）到肉眼几乎不可察觉的微点覆盖层。
     * **屏外隐藏覆盖层（Offscreen）**：结合 `FLAG_LAYOUT_NO_LIMITS` 将覆盖层坐标布置在屏幕可视区域之外，使屏幕画面看似毫无异常。
  3. 恶意应用常配置最高显示优先级 `TYPE_SYSTEM_ERROR`（可覆盖于系统锁屏界面之上，使用该类型应用中 84% 为恶意）、`FLAG_FULLSCREEN`（覆盖含状态栏在内的全屏，82% 为恶意）、`RGBA_8888`（允许任意透明度，48% 为恶意）及 `FLAG_WATCH_OUTSIDE_TOUCH`（即便本身设为单点或屏外区域，仍可接收覆盖范围之外的所有用户触摸事件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双权协同劫持 UI 反馈环与前台感知

* **行为序列与强迫交互**：
  1. 针对需要进一步深度控制的场景，恶意应用将已获得的 `SYSTEM_ALERT_WINDOW` 能力与 `BIND_ACCESSIBILITY_SERVICE` 联动，复现文献所述的“Cloak and Dagger（隐身与匕首）”攻击模式：利用障眼法覆盖层诱导用户在不知情的情况下授予无障碍权限。
  2. 一旦同时持有 `SYSTEM_ALERT_WINDOW` 与 `BIND_ACCESSIBILITY_SERVICE`（全市场仅 **0.11%** 应用同时使用），恶意应用即可监听任意设备事件、读取完整 View 树结构并程序化执行自动点击或滚动操作，从而完全接管控制 Android 系统的 UI 反馈环（UI Feedback Loop）。
  3. 部分样本则将悬浮窗与 `PACKAGE_USAGE_STATS` 结合（全市场占 **0.36%**，其中 **6.4%** 为恶意），用于持续监测受害者当前切换的前台应用包名，在金融、社交或通信应用启动的瞬间精准触发诱导或覆盖劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多模态恶意负载变现（勒索、欺诈、广告与短信盗发）

* **行为序列与强迫交互**：
  1. **勒索软件（Ransomware）**：利用具备最高优先级的 `TYPE_SYSTEM_ERROR` 悬浮窗直接覆盖在设备锁屏界面之上展示勒索锁屏信息，阻断用户正常解锁与退出操作（OverlayChecker 对该类样本检出率达 **99%**）。
  2. **广告与色情欺诈软件（Adware & Porn-fraud）**：利用 `SYSTEM_ALERT_WINDOW` 在其他正常应用之上强行弹出全屏或异形悬浮窗广告/欺诈诱导页（OverlayChecker 检出率分别达 **97%** 与 **93%**）。
  3. **短信欺诈软件（SMS-fraud）**：通过 `SYSTEM_ALERT_WINDOW` 覆盖层截获用户通话/交互相关信息，进而驱动后台发送欺诈短信（OverlayChecker 检出率达 **90%**）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键系统 API 与 56 维动静态特征结构（Table 1）**：
  * **API 钩子定位点**：Android 中所有悬浮窗均须通过 `WindowManagerGlobal.addView()` 创建 `Type` 介于 `2000` 至 `2099` 之间的 `System Window View`，所有布局与外观参数均在调用 `addView` 时动态附加。
  * **静态协同特征（2 项）**：`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`（在随机森林模型 Gini 重要性中分别排第 44 位与第 12 位，证明单靠静态权限声明远不足以独立定性，必须结合运行时动态特性）。
  * **高区分度动态特征（Top 重要度特征）**：`TYPE_SYSTEM_ERROR`（Gini 第 1）、`FLAG_FULLSCREEN`（第 2）、`FLAG_NOT_FOCUSABLE`（第 3，负相关 PCC = -0.57，因单独使用无法独立获取用户输入，须额外配合 `FLAG_WATCH_OUTSIDE_TOUCH`）、`FLAG_LAYOUT_IN_SCREEN`（第 4）、`FORMAT_RGBA_8888`（第 5）、`VisualCoverage`（第 6）、`Height`（第 7）、`NumOfOverlays`（第 8）、`Width`（第 9）、`FORMAT_TRANSLUCENT`（第 10）、`isReallyVisible`（第 11）。
* **人眼真实可见性（`isReallyVisible`）判定逻辑（Figure 13）**：
  * 恶意样本常利用程序层可见但人眼不可见的构造规避用户察觉（占比 **31.2%** vs 良性 **15.6%**）。论文给出的判定流程如下（若覆盖层为 `ViewGroup`，只要任一子 View 满足可见即判定为可见）：
    1. 是否设置 `FLAG_LAYOUT_NO_LIMITS` 且布局位于屏幕范围之外？→ 是则 **Invisible**；
    2. `Width < 0.7%` 或 `Height < 0.7%`？→ 是则 **Invisible**；
    3. `Alpha < 0.5`？→ 是则 **Invisible**；
    4. `Background == null`？→ 是则 **Invisible**；
    5. `Background` 是否不透明（`isOpaque`）？→ 否则 **Invisible**，是则 **Visible**。
* **覆盖区域热力分布特征（`VisualCoverage` & `Y` / `Gravity`）**：
  * 良性应用的 `VisualCoverage` 接近均匀分布，且热力图（Figure 11）显示其倾向于停留在屏幕**左上角**（小面积圆角或方形系统状态浮标）；恶意应用的 `VisualCoverage` 呈高度偏态分布（PCC = 0.36），且热力图（Figure 12）无固定偏好区域，随机覆盖屏幕敏感交互位置。
* **恶意样本反动态分析对抗手法**：
  * **环境指纹与时间/传感器检测**：恶意应用通过检测静态系统配置（如默认 `IMEI`、`IMSI`、`build.prop` 中的 `PRODUCT` 与 `MODEL` 字段）、UI 操作时间间隔以及设备传感器数据（加速度、旋转矢量、距离、方向传感器）识别沙箱模拟器并隐藏恶意覆盖层行为。
  * **延迟/低可达 UI 隐藏**：恶意应用刻意压缩暴露给常规自动化遍历的界面深度（`ActivityCoverage` 与恶意性呈显著负相关 `PCC = -0.12`, `p < 0.001`），但研究实测显示 5K Monkey 事件（约 100 秒）即可达到 76% 覆盖率甜点（100K 事件耗时 2220 秒仅提升至 78%）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Understanding and Detecting Overlay-based Android Malware at Market Scales - ACM MobiSys](https://ennanzhai.github.io/pub/yan19overlay.pdf)
