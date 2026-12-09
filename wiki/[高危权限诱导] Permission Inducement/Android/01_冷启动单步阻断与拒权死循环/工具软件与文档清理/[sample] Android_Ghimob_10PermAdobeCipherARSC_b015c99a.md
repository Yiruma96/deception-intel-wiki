# [sample] Android Ghimob 伪装 Adobe Reader 银行木马样本（b015c99a：resources.arsc 全串加密与 onActivityResult 强制授权循环）

* **攻击类型**：Android 银行覆盖层木马与无障碍服务滥用（`Ghimob` 家族 · 伪装 PDF 阅读器冷启动零引导直跳系统无障碍设置 + `onActivityResult` 拒权死循环 + 伪造网银/安全模式悬浮窗窃密）
* **活跃时间与地区**：2020 年 · 主要针对巴西移动端网银与金融用户（解密后的悬浮窗交互文本为葡萄牙语；本档案为单体在野 APK 静态逆向实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`Instale - Adobe reader`（伪装为 Adobe Reader PDF 阅读器，包内无任何 PDF 阅读器功能实现）
  * 包名与基础信息：`com.sysdroidxx.addons`（`targetSdkVersion` 27，体积 `1,026,355` 字节，未加壳单 DEX `1,097,124` 字节）
  * 恶意家族：`Ghimob`
  * 签名证书主体：`Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US`（`Android Debug` 调试证书）
  * 无障碍服务组件：`com.sysdroidxx.addons.a3k`（配置 `res/xml/serg.xml`，无独立 `android:label`，`android:description` 解析为空字符串，系统列表回退显示应用名 `Instale - Adobe reader`；能力位 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=false`、全局通配监听）
  * 高危权限与原生能力：`AndroidManifest.xml` 实测声明 13 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；DEX 字节明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`、`performGlobalAction`
  * 样本哈希与本地归档：`SHA-256: b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ghimob_b015c99ad510c766.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__b015c99ad5.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装下载、反分析自检与冷启动空壳阻断

* **行为序列与强迫交互**：
  1. 攻击者将木马包伪装为需要安装的 PDF 阅读器组件 `Instale - Adobe reader`（包名 `com.sysdroidxx.addons`）诱骗用户侧载安装。
  2. 用户点击桌面图标冷启动入口 `com.sysdroidxx.addons.mok.onCreate()` 时，木马优先执行 `mok.l()` 检测 `Debug.isDebuggerConnected()`、可调试标志及 `Build.*` 模拟器指纹，一旦命中即直接 `finish()` 并 `killProcess()` 退出以规避沙箱与调试分析。
  3. 通过环境检测后，页面调用 `setContentView(2131296283)`，并将界面上两个按钮直接设为 `setVisibility(8)`（`GONE` 隐藏），仅呈现一个无任何业务控件、无 PDF 阅读功能且无取消/跳过按钮的空壳界面，同时注册周期为 `1,800,000 ms`（30 分钟）的定时器 `Timer(mok$a)` 用于定时再拉起。
* **真实诱骗原话 / 界面文案**：

> **【桌面图标与空壳主界面标题（Manifest `android:label` `@7F0B0098`）】**
> * `"Instale - Adobe reader"`（安装 - Adobe 阅读器）

#### 阶段 2：常驻通知拉活与零说明直跳系统无障碍设置

* **行为序列与强迫交互**：
  1. 主界面进入 `com.sysdroidxx.addons.mok.onResume()` 后，调用 `mok.o()` 读取 `Settings.Secure` 中的 `accessibility_enabled`（解密串 `bddfttjcjmjuz\`fobcmfe` 对应字段）与 `ENABLED_ACCESSIBILITY_SERVICES`，检查是否已启用 `com.sysdroidxx.addons/com.sysdroidxx.addons.a3k`。
  2. 若检测到无障碍尚未开启，先通过 `x.b.I()` 构造并发送一条指向 `mok` 的 `PendingIntent` 常驻通知（通知渠道 ID 由解密串 `D(27)+111100` 生成，标题/正文取自加密索引 `b.D(this, 26)` 与 `D(this, 28)`），用于将用户反复拉回主界面。
  3. 本样本不弹出任何用途说明 Dialog、WebView 或图文引导页，直接在 `onResume()` 中通过 `x.b.D()` 动态解密字符串构造 `Intent`（`new Intent(b.D(this,20)).setAction(b.D(this,12)).setComponent(new ComponentName(b.D(this,13), b.D(this,14)))`），以 `startActivityForResult(intent, 333)` 显式直跳系统“已安装的无障碍服务”设置页 `com.android.settings.Settings$AccessibilityInstalledServiceActivity`（若发生异常则兜底回退为仅设置 `android.settings.ACCESSIBILITY_SETTINGS` action）。
  4. 进入系统无障碍列表后，由于无障碍服务 `a3k` 未声明独立 `android:label` 且 `res/xml/serg.xml` 中的 `android:description` 解密后为空字符串，列表中仅显示伪装的应用名 `"Instale - Adobe reader"`，抹去全部功能用途提示，诱使用户直接开启开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名称与空说明（`Manifest` & `res/xml/serg.xml`）】**
> * `"Instale - Adobe reader"`（安装 - Adobe 阅读器；`android:description` 为空字符串，列表内不显示任何权限用途说明）

![阶段 2 实景（同序列真机参照）：Android 系统无障碍服务列表与全权控制授权弹窗 7 步 UTG 流转对照（画面所示服务为同序列样本 Protezione Cliente，同样缺失用途描述“No description provided.”并弹出“Allow ... to have full control of your device?”授权框，用于对照说明本样本直跳系统无障碍设置后的授权交互形态）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：拒权返回死循环与定时强制重跳

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍设置页未开启服务而直接按返回键退出（`resultCode != RESULT_OK`），`mok.onActivityResult(333, resultCode, intent)` 立即拦截回调，新建携带 `FLAG_ACTIVITY_NEW_TASK`（`32768`）与解密 action `b.D(this, 21)` 的 `Intent`，再次调用 `startActivityForResult(..., 20)` 将用户强行推回系统无障碍设置页。
  2. 由于 `mok` 在未获权状态下始终不调用 `finish()`，只要任务栈回到 `mok` 就会再次进入 `onResume()` 触发 `startActivityForResult(intent, 333)`；叠加不可消除的常驻通知以及每隔 30 分钟触发一次的 `Timer(mok$a)`，形成没有任何跳过或降级出口的无限逼权循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增应用内弹窗话术（通过反复重拉系统无障碍设置页并展示伪装条目 `"Instale - Adobe reader"` 迫使授权）。

#### 阶段 4：获权脱离设置页并绘制葡语银行覆盖层窃密

* **行为序列与强迫交互**：
  1. 当用户最终开启无障碍开关后，`mok.o()` 返回 `true`，界面隐藏并执行 `finish()` 退出前台。
  2. 系统绑定无障碍服务 `com.sysdroidxx.addons.a3k` 后，其 `onServiceConnected()` 将监听参数设为 `eventTypes = -1`、`flags = 119`（全局通配监听所有窗口事件，具备窗口内容读取与手势模拟能力），并立即调用 `performGlobalAction`（`GLOBAL_ACTION_HOME` / `BACK`）离开系统设置页以防用户察觉并撤回权限。
  3. 后续木马在后台持续监测目标银行/金融应用切至前台的时机，借助 `SYSTEM_ALERT_WINDOW` 权限由 `a3k.g()` 通过 `WindowManager` 挂载 `FrameLayout` 悬浮覆盖层，利用 `x.b.u()` 解密出葡萄牙语“安全模式 / 数据恢复 / 重置手机 / 备份数据”等恐吓与操作提示文本，欺骗受害者在伪造银行或支付表单中输入账号、密码及银行卡凭据，同时通过无障碍节点遍历与按键监听窃取敏感输入。
* **真实诱骗原话 / 界面文案**：

> **【获权后 `a3k` 悬浮覆盖层葡萄牙语诱骗文本（`resources.arsc` 经 `x.b.u()` 解密）】**
> * `"Cliente:"`（客户：）
> * `"Modo Seguro"`（安全模式）
> * `"Restaurar dados"`（恢复数据）
> * `"Redefina seu telefone"`（重置您的手机）
> * `"Fazer backup dos dados"`（备份数据）
> * `"Link Conexao;"`（连接链接;）

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造登录表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应网银木马二阶段卡密核验窃取页面）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **自定义 `resources.arsc` 全串编码加密**：
  * 除 `AndroidManifest.xml` 中公开展示的伪装名称 `Instale - Adobe reader`（`@7F0B0098`）外，其余全部界面提示、葡语覆盖层文案及系统跳转组件名（如 `com.android.settings.Settings$AccessibilityInstalledServiceActivity`、`accessibility_enabled` 解密源串 `bddfttjcjmjuz\`fobcmfe`、`com.intelsyss/plugins/com.intelsyss/plugins/a3y`）均以“自定义 Base64 + 双字母编码 + 动态 key/seed 偏移”隐藏于 `resources.arsc` 字符串池中，运行期按索引调用 `x.b.D(context, index)` / `x.b.u()` 逐条解密，使传统静态明文字符串扫描失效。
* **无障碍信息剥夺与强代码混淆**：
  * `res/xml/serg.xml` 声明了 `canRetrieveWindowContent` 与 `canPerformGestures`，但刻意将 `android:description` 留空，且不为 `<service>` 设置独立 `android:label`，使系统无障碍列表项仅显示 `Instale - Adobe reader` 且无任何说明副文本。
  * 核心类与包名高度混淆（`mok`、`a3k`、`x.b`、`yff`、`r0st`），虽然未采用商用加壳器（1 个 DEX 共 `1,097,124` 字节明文可读），但集成了 `Debug.isDebuggerConnected()`、可调试标志位及 `Build.*` 模拟器指纹自杀逻辑（`mok.l()`）。
* **核心代码与配置锚点**：
  * `com.sysdroidxx.addons.mok.onCreate` / `mok.l()`：反调试/反模拟器检测、隐藏按钮、`1,800,000 ms` 周期 `Timer(mok$a)`。
  * `com.sysdroidxx.addons.mok.onResume` / `mok.o()` / `x.b.I()`：检测无障碍状态、发常驻通知、调用 `startActivityForResult(intent, 333)` 跳转设置页。
  * `com.sysdroidxx.addons.mok.onActivityResult`：`requestCode == 333` 且非 `RESULT_OK` 时以 `FLAG_ACTIVITY_NEW_TASK` 重调 `startActivityForResult(..., 20)`。
  * `com.sysdroidxx.addons.a3k.onServiceConnected` / `a3k.g()`：设置 `eventTypes=-1`、`flags=119`，执行 `performGlobalAction` 跳离设置页并绘制悬浮覆盖层。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ghimob: Tetrade threat moves to mobile devices (Kaspersky Securelist)](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
  * 关联事件档案：[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)
* **真实下载样本**：
  * `SHA-256: b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ghimob_b015c99ad510c766.apk`
  * 原始样本与静态审计目录：[Ghimob__b015c99ad5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__b015c99ad5.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__b015c99ad5/静态审计报告.md)
