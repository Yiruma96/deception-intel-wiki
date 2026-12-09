# [sample] Ghimob 巴西银行木马伪装 Habilitar GoogleDocs 并篡改 settingsActivity 指向 GoogleDefender 借 30 分钟通知拉回案（004542ce）

* **攻击类型**：Android 移动银行木马（`Ghimob` / `Tetrade` 家族）· 借西/葡语“启用 Google 文档（`Habilitar GoogleDocs`）”名义投递，无前端说明弹窗直接将用户强跳至系统单个无障碍服务详情页，同时在 `serviceconfig.xml` 中伪造 `settingsActivity` 指向 `com.git.GoogleDefender.m1x` 冒充安全组件，辅以拒权秒级重跳与 30 分钟常驻通知拉回闭环，获权后连发 `BACK/HOME` 退场并隐藏桌面图标。
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池，同池 `Ghimob` 样本共 4 例；葡/西语资源面向拉美及巴西移动银行用户，关联母事件 `BanBra` / `Ghimob` 巴西银行木马系列；原档案未披露该单包具体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Ghimob`
  * **伪装名称与系统侧映射**：桌面显示名 `Habilitar GoogleDocs`（`resources.arsc @7F0B0090`）；无障碍服务 `com.intelsyss.plugins.a2y` 未声明 `android:description` 与独立 `android:label`，列表回落显示 `Habilitar GoogleDocs`，但 `res/xml/serviceconfig.xml` 将 `settingsActivity` 指向伪造类名 `com.git.GoogleDefender.m1x`
  * **包名与运行环境**：`com.intelsyss.plugins`（`targetSdk=27`，体积 `1,034,597` 字节）
  * **签名证书信息**：APK 元数据记录为调试签名 `Common Name: Android Debug, Organization: Android, Country: US`（二进制打包结构检测显示证书条目为空）
  * **高危权限与能力**：早期轮廓标注 8 项权限、二进制 Manifest 实测共 11 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，全局通配监听未限定 `packageNames`）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_ACCOUNTS`、`RECEIVE_BOOT_COMPLETED`（无 `SYSTEM_ALERT_WINDOW` 权限）
  * **SHA-256**：`004542ceec2edc55d28350f3990143af4e5006592bbd72d5449d444e93a63fb8`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ghimob_004542ceec2edc55.apk`；本地实验库 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__004542ceec.apk`；本地静态审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__004542ceec\静态审计报告.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装“启用 GoogleDocs”投递、反沙箱自杀与单按钮冷启动

* **行为序列与强迫交互**：
  1. 样本以 `"Habilitar GoogleDocs"` 为桌面名称诱骗用户安装。冷启动进入 `com.intelsyss.plugins.m1x.onCreate()` 后，先加载布局 `activity_main`（`2131296284`），将控件 `2131165272`、`2131165234` 设为 `setVisibility(8)` 隐藏（并先隐藏 `"ACTIVAR"` 按钮，后续仅展示 `2131165218` `"ACTIVAR"` 按钮作为回跳落脚点，无任何“稍后”或“跳过”分支），同时注册一个周期为 `1,800,000` 毫秒（30 分钟）的定时器 `m1x$a`。
  2. 启动期间，`l()` 同步检测 `sdk_google_phone_x86`、`goldfish`、`ranchu`、`vbox86` 等模拟器或调试器特征，命中即调用 `killProcess` 自杀退出以逃避沙箱动态检测。
* **真实诱骗原话 / 界面文案**：

> **【桌面标签与原生布局按钮原文（`resources.arsc` / 密钥 `666` 解密串）】**
> * 应用与任务名称：`"Habilitar GoogleDocs"`（直译：启用 Google 文档）
> * 唯一呈现按钮：`"ACTIVAR"`（直译：激活） / 对应停用词：`"DESACTIVAR"`（直译：停用）

#### 阶段 2：`onResume` 零前置说明直跳系统服务详情页并伪装 `GoogleDefender`

* **行为序列与强迫交互**：
  1. 进入 `m1x.onResume()` 后，样本调用 `o()` 查询 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services`，判断自身无障碍服务是否已激活（若已激活则隐藏按钮并直接 `finish()`）。
  2. 若未开启，应用不显示任何应用内确认弹窗或权限说明页，仅弹出一条 Toast（`b.D(this, 15) + getString(2131427472)`），紧接着调用 `startActivityForResult(intent, 333)` 直接跳转至由密钥 `666` 解密出的目标组件 `com.android.settings.Settings$AccessibilityInstalledServiceActivity`——即 Android 系统内**本服务的单独开关详情页**（而非无障碍服务总列表页）。
  3. 系统详情页中因缺失 `android:description` 而完全不展示读屏/手势控制能力说明；同时 `res/xml/serviceconfig.xml` 将 `settingsActivity` 指向伪造类名 `com.git.GoogleDefender.m1x`，在系统无障碍界面将服务设置入口伪装为第三方 `"Google Defender"` 安全组件。
* **真实诱骗原话 / 界面文案**：
  * 跳转前 Toast（`getString(2131427472)`）以自定义 Base64+字符对偏移加密存于 `resources.arsc`，静态未还原明文；系统设置详情页展示条目名称 `"Habilitar GoogleDocs"`，无能力说明文本。

#### 阶段 3：拒权秒级回跳与 30 分钟常驻通知三重拉回闭环

* **行为序列与强迫交互**：
  1. 若用户在系统详情页未开启开关即按返回键，触发 `m1x.onActivityResult(requestCode=333, resultCode != RESULT_OK)`，应用立即构造第二个 Intent（解密串索引 `21`）再次执行 `startActivityForResult(..., 20)`，将用户立刻压回同一系统无障碍详情页；且每次切回 `m1x.onResume()` 均会无条件重新拉起 `333` 请求，构成“返回即重跳”硬循环。
  2. 此外，定时器 `m1x$a.run()` 每隔 `1,800,000` 毫秒（30 分钟）触发一次：调用 `x.b.I(...)` 发送 `contentIntent` 指向 `m1x` 的常驻通知（通知标题引用加密资源 `2131427472`），并携带 `FLAG_ACTIVITY_NEW_TASK` 直接 `startActivity` 再次拉起无障碍设置页，形成三层重跳施压闭环。
* **真实诱骗原话 / 界面文案**：

> **【`resources.arsc` 经密钥 `666` 解密出的系统维持/恐吓话术模板（供后续指令与日志使用）】**
> * 安全模式词：`"Modo Seguro"` / `"Modo de Segurança"`（直译：安全模式）
> * 重置与恢复恐吓模板：`"Redefina seu telefone"` / `"Redefina as configurações"` / `"Restaurar config"` / `"Restaurar dados"` / `"Fazer backup dos dados"`（直译：重置您的手机 / 重置设置 / 恢复配置 / 恢复数据 / 备份数据）

#### 阶段 4：获权后连发 `BACK/HOME` 关闭设置、禁用桌面图标并全量监听窃密

* **行为序列与强迫交互**：
  1. 一旦用户打开无障碍开关，系统回调 `com.intelsyss.plugins.a2y.onServiceConnected()`：木马在数百毫秒内连续触发 `performGlobalAction(1)`（`BACK`）与 `performGlobalAction(2)`（`HOME`），强行关闭用户正停留的系统设置页并退回桌面。
  2. 随后调用 `setComponentEnabledSetting(m1x, 2, 1)` 禁用桌面启动组件使应用图标消失，令用户无法再通过桌面入口进入应用关闭服务；同时将无障碍服务配置为 `serviceInfo.flags = 119`、`eventTypes = -1`，全面接管系统无障碍事件与窗口文本内容。
  3. 后续在 `onAccessibilityEvent` 回调中持续调用 `a2y.w()` 压制用户返回或重新进入设置页撤销授权，并结合 `AccessibilityNodeInfo` 与 `dispatchGesture` 在后台采集金融凭据与执行自动化操作。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露获权后后台窃密阶段的具体动态弹出文本（本样本无 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，亦无本地 HTML 覆盖层资产）。

---

### 真实样本静态逆向与代码对抗特征

* **自研 Base64+字符对偏移密钥链**：代码与 `AndroidManifest.xml` 无商业加壳或远端 HTML 载荷，但全部引导与控制字符串均经 `x.b.u` 自研 Base64+字符对偏移算法加密存放于 `resources.arsc` 的 strings 中；密钥链由 `x.b.t` → `x.b.u(..., 1010)` 解出数值键 `666`，再由 `x.b.K` / `x.b.D` 按索引还原出 `com.android.settings.Settings$AccessibilityInstalledServiceActivity`、`accessibility_enabled`、`com.intelsyss.plugins/com.intelsyss.plugins.a2y` 等关键串。
* **伪造 `settingsActivity` 与反沙箱锚点**：`res/xml/serviceconfig.xml` 将 `settingsActivity` 指向不存在于包内常规入口的伪造标识 `com.git.GoogleDefender.m1x` 以冒充安全服务；核心锚点包括 `com.intelsyss.plugins.m1x#onCreate`、`onResume`、`o`、`onActivityResult`、`m1x$a#run`、`com.intelsyss.plugins.a2y#onServiceConnected`、`a2y#w`、`x.b#D` / `t` / `u` / `I`。
* **权限轮廓与静态边界**：二进制 Manifest 实测声明 11 项权限（早期摘要按核心轮廓标注为 8 项），含 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_ACCOUNTS`、`RECEIVE_BOOT_COMPLETED`；字节层实测命中 `AccessibilityService`、`dispatchGesture` 与 `AccessibilityNodeInfo`，UI 串仅见 `password`/`login`/`credential`/`webview` 通用词汇而无 `SYSTEM_ALERT_WINDOW` 或独立假密码框 HTML 资源，需真机环境触发运行期解密以观测完整弹窗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ghimob: Tetrade Threat Mobile Devices（Securelist 原始家族分析）](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
* **真实下载样本**：
  * **样本实体（`Ghimob` · `Habilitar GoogleDocs`）**
    * 完整 SHA-256：`004542ceec2edc55d28350f3990143af4e5006592bbd72d5449d444e93a63fb8`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ghimob_004542ceec2edc55.apk`
    * 本地实验库与审计路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__004542ceec.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__004542ceec\静态审计报告.md`
