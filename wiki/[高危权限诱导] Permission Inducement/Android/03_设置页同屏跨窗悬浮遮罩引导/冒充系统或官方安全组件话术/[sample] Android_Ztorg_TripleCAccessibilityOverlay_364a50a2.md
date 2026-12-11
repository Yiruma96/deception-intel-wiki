# [sample] Android Ztorg 货币转换器外壳三连 c 拼写混淆与广播强弹透明遮罩样本分析（364a50a2）

* **攻击类型**：高危权限诱导 · 多系统广播后台唤醒 + 故意拼写混淆无障碍服务名 + 全屏透明遮罩叠压诱导
* **活跃时间与地区**：2017 年在野样本（Target SDK 22） · 自动点击词表覆盖英语、西班牙语、俄语等多语种地区
* **涉事软件与样本**：伪装应用名 `Money Converter`（界面声明关联名称 `Currency Converter` / `GoodView Studio`）· 系统无障碍服务名 `Acccessibility Privacy protection`（故意使用三连 `c` 拼写）· 包名 `com.countrys.converter.currency` · 签名证书 `Common Name: c` · 恶意家族 `Ztorg` · 无障碍服务类名 `demo.LUAccessService` · 声明权限（Manifest 实测 35 项，原记录另载 39 项扩展声明，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`）· 体积 `1,817,027` 字节（1 个未加壳 DEX `2,405,620` 字节）· SHA-256 `364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_364a50a23c2b11cd.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：货币转换器合法外壳与多系统广播后台触发

* **行为序列与强迫交互**：
  1. 应用以货币转换器 `Money Converter` 示人，提供汇率换算界面（默认展示 `Euro Member Countries (EUR)`、数字键盘及 `Calculate` 按钮）以及 `Setting` 页面中的主题切换与免责声明，伪装为正常工具应用。
  2. 无障碍诱导流程不依赖用户主动点击功能：样本注册了广播接收器 `demo.OpenAccessReceiver`，广泛监听开机完成（`ACTION_BOOT_COMPLETED`）、连接充电器（`ACTION_POWER_CONNECTED`）、用户解锁（`USER_PRESENT`）、亮灭屏（`SCREEN_ON` / `SCREEN_OFF`）、网络变化（`CONNECTIVITY_CHANGE`）以及应用安装卸载（`PACKAGE_ADDED` / `PACKAGE_REMOVED` / `DELETE`）等系统事件。
  3. 只要收到上述任意广播且满足门控条件 `g.b(context)==false` 与 `m.a(context)==false`（即无障碍服务尚未启用），后台代码便自动拉起引导流程。
* **真实诱骗原话 / 界面文案**：

> **【伪装外壳免责声明文案（`SettingActivity`）】**
> * `"Neither Currency Converter nor GoodView Studio is liable for any errors or delays in currency data, or any actions taken in reliance on such data"`（Currency Converter 与 GoodView Studio 均不对货币数据的任何错误或延迟，或依赖此类数据采取的任何行动承担责任）

![阶段 1–2 实景（本机实拍）：Money Converter 8 步运行期实采流程图，依次呈现系统权限复核、货币转换主界面（Euro Member Countries）、Setting 免责声明页、系统桌面，以及第 7–8 步 UponGuideActivity 叠加三连 c 拼写“Acccessibility”隐私恐吓引导文字](../../../../assets/samples/android/364a50a23c2b_utg_storyboard.png)

#### 阶段 2：三连 `c` 拼写混淆服务名与全屏透明遮罩压栈

* **行为序列与强迫交互**：
  1. `com.b.a.a.o.c(context)` 先以 `FLAG_ACTIVITY_NEW_TASK` 启动 `android.settings.ACCESSIBILITY_SETTINGS` 跳转至系统无障碍服务列表页，紧接着立即启动 `demo.UponGuideActivity`（配置 `Theme.Translucent.NoTitleBar`、`excludeFromRecents`，且以 `android.intent.action.MAIN` + `DEFAULT` 导出）。
  2. `UponGuideActivity.onCreate()` 渲染一个占满全屏的 `TextView`，以半透明白底白字（背景 `0x7FFFFFFF`、文字颜色 `-1`）居中覆盖在真实系统无障碍设置页之上，利用“防止信息泄露、窃取与隐私窥探”的恐吓话术诱导用户开启开关；界面无任何“取消”“跳过”或“暂不”按钮，用户仅能点击屏幕任意位置触发 `UponGuideActivity$1.onClick` 执行 `finish()` 关闭遮罩，随后露出下方系统列表开关。
  3. 在系统无障碍列表中，该服务故意将标题设为三连 `c` 拼写的 `Acccessibility Privacy protection`（与系统原生 `Accessibility` 仅差一个字母 `c`），并复用同一段防隐私泄露话术作为 `android:description` 说明，极具系统级隐私组件混淆性。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名与透明遮罩隐私恐吓原话（`acc_title` / `acc_tips` / `acc_desc`）】**
> * `"Acccessibility Privacy protection"`（系统无障碍列表显示名称，故意拼写为三连 c 的 `Acccessibility`）
> * `"Please open the Acccessibility on, protect your information not to be leaked, not to be stolen, to prevent others from spying on your privacy."`（请开启无障碍（Acccessibility）开关，保护您的信息不被泄露、不被窃取，防止他人窥探您的隐私。）

#### 阶段 3：广播驱动反复重拉与获权后静默代点击

* **行为序列与强迫交互**：
  1. 虽然 `UponGuideActivity` 本身不含 `onResume` 定时死循环，但只要 `m.a(context)` 判定服务仍未开启，每次亮屏、插电、解锁、安装包变动广播或 `demo.UCService.onCreate`/`onStartCommand` 执行 `n.a(intent, ...)` 时，都会重新触发 `o.c(context)` 再次跳转系统设置并压栈透明遮罩，无任何降级退出机制。
  2. 一旦用户开启无障碍开关，`demo.LUAccessService` 以 `typeAllMask`、`canRetrieveWindowContent=true` 和 `flagReportViewIds` 进行全局监听；当偏好键 `run`（`k.b(s, "run", false)`）为真且当前窗口包名为 `com.mobpower.a.g.g.a` 时，进入 `com.b.a.a.m.b(AccessibilityEvent)` 按多语种词表自动点击落地页/安装器按钮；命中“下载中/正在下载”等节点时调用 `performGlobalAction(GLOBAL_ACTION_BACK)` 关闭当前页面并广播 `ACTION_CLOSE_VIEW`。
* **真实诱骗原话 / 界面文案**：本阶段重复弹出阶段 2 的 `acc_tips` 话术，无新增前端诱骗文本；后台自动点击词表涵盖英语（`"ACCEPT"` / `"INSTALL"` / `"PROCEED"`）、西班牙语（`"ACEPTAR"` / `"INSTALAR"` / `"CONTINUAR"`）与俄语（`"ПРИНЯТЬ"` / `"УСТАНОВИТЬ"` / `"ПРОДОЛЖИТЬ"`）等动作按钮。

---

### 真实样本静态逆向与代码对抗特征

* **微拼写混淆与对比度遮罩设计**：`res/values/strings.xml` 中 `acc_title` 拼写为 `Acccessibility Privacy protection`，`acc_tips` 与 `res/xml/email_config.xml` 引用的 `acc_desc` 同文且均将 `Accessibility` 拼写为 `Acccessibility`；`UponGuideActivity` 结合 `Theme.Translucent.NoTitleBar` 与 `excludeFromRecents` 实现不留最近任务记录的设置页叠层，白底白字配色（背景 `0x7FFFFFFF`、文字 `-1`）对基于画面对比度的常规视觉采样具备干扰性。
* **无障碍全局监听配置**：`res/xml/email_config.xml` 未限定 `packageNames`，直接配置 `typeAllMask`、`canRetrieveWindowContent="true"` 与 `flagReportViewIds`。
* **关键代码锚点**：
  * 广播与服务触发：`demo.OpenAccessReceiver.onReceive`、`demo.UCService.onCreate` → `com.b.a.a.n.a(Intent, int, int)`、`com.b.a.a.o.c(Context)`。
  * 状态校验与遮罩：`com.b.a.a.m.a(Context)`（读取 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` 比对 `包名/demo.LUAccessService`）、`demo.UponGuideActivity.onCreate`、`demo.UponGuideActivity$1.onClick`。
  * 获权自动化：`demo.LUAccessService.onAccessibilityEvent` → `com.b.a.a.m.b(AccessibilityEvent)` / `m.a()`（`performGlobalAction(1)`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ztorg: from rooting to SMS (Kaspersky Securelist)](https://securelist.com/ztorg-from-rooting-to-sms/78775/)
* **真实下载样本**：
  * SHA-256：`364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_364a50a23c2b11cd.apk`
  * 本地 APK 实体路径：[Ztorg__364a50a23c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ztorg__364a50a23c.apk)
  * 本地静态审计与 UTG 目录：[Ztorg__364a50a23c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ztorg__364a50a23c)
