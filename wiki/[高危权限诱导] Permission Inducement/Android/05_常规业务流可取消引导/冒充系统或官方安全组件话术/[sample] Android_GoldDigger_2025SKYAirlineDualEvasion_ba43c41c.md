# [sample] Android GoldFactory 仿冒智利 SKY Airline 航司银行木马样本（ba43c41c：伪造 isAccessibilityTool 与 Manifest 属性污染）

* **攻击类型**：Android 银行覆盖层木马、航司品牌仿冒与无障碍服务滥用（`GoldDigger-GoldFactory` 家族 · 仿冒智利低成本航空 `SKY Airline` + DPT Shell 加密载荷 + 伪造 `isAccessibilityTool="true"` 抑制系统隐私警告 + 编号式分步诱导开启无障碍与权限）
* **活跃时间与地区**：2025 年 · 外壳仿冒智利航空公司 `SKY Airline`，`resources.arsc` 残留俄文机翻风格的多语种/中文引导文案（如“ssoconnect 安全系统”）（本档案为单体在野 APK 逆向与真机测试实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`SKY Airline`（未经授权仿冒智利低成本航空公司 SKY Airline，内部文案宣称“ssoconnect 安全系统”）
  * 包名与基础信息：`com.tfwyp.ghdtyi.jwrr.dhak`（`targetSdkVersion` 32，体积 `17,589,624` 字节；采用 DPT Shell 加壳，真实业务代码封装于 2.5 MB 高熵加密载荷 `assets/OoooooOooo`）
  * 恶意家族：`GoldDigger-GoldFactory`
  * 签名证书主体：`META-INF/1CBB1730.RSA`（证书主题 `Common Name: Th, Organizational Unit: 1cbb1730e65c478da3fce0e23cf2ee9f, Organization: 1cbb1730e65c478da3fce0e23cf2ee9f, Locality: 1cbb1730e65c478da3fce0e23cf2ee`）
  * 无障碍服务组件：`c6ecd9847aeb94701a6ec65bbdabca377.ca9b7bdb084d94dcda32ec1412eb21fe1.c6a0c221f46f343cb83fa06200f0d6c20.service.FocusService`（`android:label="@7F100074"` 与桌面名一致为 `SKY Airline`；`android:description=@7F10001B` 解析为占位串 `"Accessibility service description"`；配置 `touch_accessibility_service_config.xml` 显式伪造 `android:isAccessibilityTool="true"`，并开启 `canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canRequestEnhancedWebAccessibility="true"`、`accessibilityEventTypes=0xFFFFFFFF`、`feedbackType=0xFFFFFFFF`）
  * 高危权限与特征：`AndroidManifest.xml` 声明 49 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS` 及自定义权限 `*.manual.dump`、`*.backtrace.warmed_up`、`*.matrix.permission.PROCESS_SUPERVISOR`；壳外字串命中 `login`，包内无静态内置 HTML 覆盖文件
  * 样本哈希与本地归档：`SHA-256: ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ba43c41c76fae43f.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__ba43c41c76.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `SKY Airline` 航司应用投放与冷启动壳加载

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为智利航空公司 `SKY Airline`（包名 `com.tfwyp.ghdtyi.jwrr.dhak`）诱导受害者侧载安装。
  2. 用户点击桌面图标启动唯一 `MAIN/LAUNCHER` 入口 `...ui.SplashActivity` 时，DPT Shell 壳入口 `com.nashsiqiu.shell.ProxyApplication` 协同 `libdpt.so` 在运行期解密并加载 `assets/OoooooOooo`（2.5 MB 高熵载荷）中的真实 `Application` 类 `c6ecd984...c6a0c221....App`（由 `assets/app_name` 明文指定）。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与启动页标签（`@7F100074`）】**
> * `"SKY Airline"`

![阶段 1 实景（本样本实采）：真机 UTG 8 帧流转实录，第 5-8 帧在应用抽屉左下角可见紫粉色“SKY Airline”伪装航司图标，受 DPT 壳运行前序与环境限制，静态探测权限相关 Activity 未直接触发弹窗显示](../../../../assets/samples/android/ba43c41c76fa_utg_storyboard.png)

#### 阶段 2：编号式分步教学引导与伪造 `isAccessibilityTool` 跳转无障碍设置

* **行为序列与强迫交互**：
  1. 解密后的业务层引导进入 `...ui.CheckPermissionActivity` / `ActivationActivity`，通过资源池中的 5 步编号式教学文案，把木马权限要求包装为“ssoconnect 安全系统”的“辅助功能模式”开启流程，先后引导开启无障碍服务、录音、允许访问屏幕截图窗口、发送消息及相机权限，并以「如果没有开启权限 会影响部分功能的正常使用。」向用户施压，同时提示「检查权限 请不要触摸手机屏幕。」。
  2. 用户点击引导按钮（对应资源键 `go_to_accessibility_setting` / `check_focus_service`）后，应用跳转系统无障碍设置页，并针对三星等设备内置 `com.samsung.accessibility.core.winset.activity.subsettings` 等 OEM 子页适配类名。
  3. 在系统无障碍列表中，服务 `FocusService` 的 `android:label` 直接复用应用名 `SKY Airline`，`android:description` 为毫无真实用途说明的英文占位串 `"Accessibility service description"`，且配置文件 `touch_accessibility_service_config.xml` 显式声明 `android:isAccessibilityTool="true"`，企图屏蔽系统弹出的“可读取屏幕全部内容”隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【编号式分步权限与无障碍引导文案（`resources.arsc` 字符串池）】**
> * 「1. 给出“ssoconnect 安全系统“辅助功能”辅助功能模式“启用访问”」
> * 「2. 打开手机上的录音功能或内容信息。」
> * 「3. 让我们建立联系 安全性“打开”允许访问屏幕截图窗口。」
> * 「4.“检查”然后“打开”发送消息。 “开放获取」
> * 「5. 检查并打开相机。 “开放获取」
> * 「请单击以启用辅助功能。」
> * 「如果没有开启权限 会影响部分功能的正常使用。」
> * 「检查权限 请不要触摸手机屏幕。」
>
> **【系统无障碍列表服务名与说明占位（`Manifest` & `@7F10001B`）】**
> * `"SKY Airline"`
> * `"Accessibility service description"`（无障碍服务说明占位文本，未披露实际用途）

#### 阶段 3：悬浮窗引导、拒权告警与系统应用详情权限教学

* **行为序列与强迫交互**：
  1. 样本申报 `SYSTEM_ALERT_WINDOW` 权限并配置 `float_window_permission_tip` 悬浮提示资源键，同时声明透明无痕代理 `...ui.TransplentPermissionActivity`（透明主题、`excludeFromRecents=true`），用于配合设置页引导或权限复检。
  2. 若运行时权限请求遭到拒绝（资源中内置「获取系统录音权限被拒绝」「获取系统相机权限被拒绝」「读取内存卡权限被拒绝」告警提示），应用弹出 `permission_form_deny_prompt` / `permission_form_deny_prompt2`（简/繁体双版）失败教学提示，并配合 `com.android.settings.applications.installedappdetailstop`、`com.vivo.permissionmanager.activity.SoftPermissionDetailActivity`、`secure.intent.action.softPermissionDetail` 等厂商应用详情页跳转，指导用户手动前往系统设置逐项勾选允许。
* **真实诱骗原话 / 界面文案**：

> **【拒权后应用详情手动开权教学（`resources.arsc` `permission_form_deny_prompt`）】**
> * 「1.取得权限失败，无法执行操作。
>
> 2.若因先前拒绝了权限授予，而没有出现权限请求画面，请『设置 → 应用程序 → 当前App → 权限』，将「%s」勾选允许。」
>
> **【权限拒绝告警提示】**
> * 「获取系统录音权限被拒绝」

#### 阶段 4：获权状态实时上报、“黑屏助手”指令与凭据窃密

* **行为序列与强迫交互**：
  1. 无障碍服务 `FocusService` 获权绑定后记录 `onServiceConnected:服务启动了`，具备全事件与全反馈监听、读取窗口内容、模拟手势与增强 Web 无障碍权限。
  2. 木马持续监控无障碍服务状态并在与远端通信时上报状态校验（如接到第 `27` 号指令开始获取“黑屏助手”数据时检测无障碍状态，若被撤权则感知并触发 `发送黑屏助手数据时检测到无障碍状态为false`），配合 `READ_SMS`/`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 及字节层可见的 `login` 凭据线索实施后台监控与账号窃密（本样本未在包内预置静态 HTML 覆盖页，相关覆盖逻辑依赖加密载荷或远端下发）。
* **真实诱骗原话 / 界面文案**：

> **【`FocusService` 运行与远端指令监控串（`resources.arsc` 字符串池）】**
> * 「onServiceConnected:服务启动了」
> * 「客户端收到27指令开始获取黑屏助手数据,检测到无障碍状态为：%s」
> * 「发送黑屏助手数据时检测到无障碍状态为false」

---

### 真实样本静态逆向与代码对抗特征

* **DPT Shell 加密载荷与平行多套 Activity 结构**：
  * `apkid` 确认 `classes.dex` 与 `assets/vwwwwwvwww/*/libdpt.so` 均为 DPT Shell 加固，可见 DEX 仅包含 `com.nashsiqiu.shell.ProxyApplication`、`ProxyComponentFactory`、`JniBridge` 等壳引导类，真实业务实现封装在 `assets/OoooooOooo`（2.5 MB 高熵载荷）中，使得 `ACTION_ACCESSIBILITY_SETTINGS` 调用点与动态弹出/覆盖界面代码在静态 DEX 中不可见。
  * `AndroidManifest.xml` 中同时声明两套功能重复的平行 Activity（`fdaffmfdaf.dfdafafdf.gfgfgfg.*` 与 `c6ecd9...ui.*` 各自的 `LoginActivity`、`AirLinesRegisterFirst`、`AirLinesRegisterSecond`、`SettingInquirePwd`），构成多入口伪装与冗余结构。
* **系统无障碍标记伪造与 Manifest 二进制污染**：
  * `touch_accessibility_service_config.xml` 将面向航空公司订票伪装的应用显式标记为 `android:isAccessibilityTool="true"`，企图绕过 Android 系统对第三方无障碍服务的隐私警告展示；同时向二进制 Manifest 注入非法属性名 `________manifest____android_name="false"` 干扰解析工具。
  * 签名文件为 `META-INF/1CBB1730.RSA`，沿用 `Common Name: Th` 结合 32 位十六进制 MD5 风格字段的团伙证书模板。
* **核心代码与配置锚点**：
  * `assets/app_name`（指向真实入口 `c6ecd984...c6a0c221....App`）、`assets/OoooooOooo`（2.5 MB 加密载荷）、`assets/vwwwwwvwww/*/libdpt.so`。
  * `AndroidManifest.xml`：`...service.FocusService`、`...ui.SplashActivity`、`...ui.CheckPermissionActivity`、`...ui.ActivationActivity`、`...ui.TransplentPermissionActivity`、平行包 `fdaffmfdaf.dfdafafdf.gfgfgfg.*`。
  * `touch_accessibility_service_config.xml`（`isAccessibilityTool="true"` / `canRetrieveWindowContent="true"` / `canPerformGestures="true"`）及 `resources.arsc`（`go_to_accessibility_setting`、`check_focus_service`、`float_window_permission_tip`、`permission_form_deny_prompt` / `2`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 关联事件档案：[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md)
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`
  * `SHA-256: ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ba43c41c76fae43f.apk`
  * 原始样本与静态审计目录：[GoldDigger__ba43c41c76.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__ba43c41c76.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__ba43c41c76/静态审计报告.md)
