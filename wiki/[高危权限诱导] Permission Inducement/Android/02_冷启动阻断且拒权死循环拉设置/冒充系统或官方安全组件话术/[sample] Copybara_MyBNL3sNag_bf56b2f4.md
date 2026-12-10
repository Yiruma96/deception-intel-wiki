# [sample] Copybara 假冒意大利银行 My BNL 动态换标 HTML 与每 3 秒双轨催权木马（bf56b2f4）

* **攻击类型**：密码框诱导 · 无障碍全权诱导与移动网银覆盖层窃密（Accessibility-Driven Mobile Banking Overlay）
* **活跃时间与地区**：2025 年 · 意大利（定向冒充意大利银行应用 `My BNL`，与 `Widiba Token`、`BBVA Codigo` 构成跨意大利与西班牙三家银行的 Copybara 模板化换皮样本组）· 未披露具体感染量与涉案金额
* **涉事软件与样本**：
  * 桌面伪装名称与目标品牌：`My BNL`（内置 HTML 源码写死 `"Chrome Update"` / `"Google Chrome"` 占位符，运行期动态换标）
  * 应用包名：`com.sqhiibt.wdqknqa`（文件大小 12,162,952 字节，含 2 个未加壳 DEX 共 15,270,060 字节）
  * 恶意家族：`Copybara`
  * 无障碍服务显示名：`My BNL`（服务描述采用意大利语伪安全提示“查找并阻止病毒”）
  * 高危权限与组件（共声明 35 项权限，关键项含）：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`
  * 样本 SHA-256：`bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b`
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_bf56b2f45649c5aa.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充银行官方应用安装与 `_create_ui2` 运行期动态换标

* **行为序列与强迫交互**：
  1. 样本以意大利知名银行 `My BNL` 桌面名称与图标诱骗受害者侧载安装，随机包名 `com.sqhiibt.wdqknqa` 与官方毫无关联。
  2. 冷启动后，应用加载本地 HTML 全屏覆盖主界面（模板标题预设为 `"Chrome Update"` 与 `"Google Chrome"`），并复用与 `BBVA Codigo` 样本相同的 `_create_ui2` 动态替换引擎：调用 `Common.Application.getLabelName()` 将 HTML 占位文字整体替换为应用名 `My BNL`，同时以 Base64 注入本应用图标，制造“银行官方内置升级/安全向导”的视觉一致假象。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 原始占位标题文案】**
> * `"Chrome Update"` / `"Google Chrome"`（运行期经 `_create_ui2` 与 `Common.Application.getLabelName()` 动态替换为 `My BNL`）

#### 阶段 2：分步教学强跳无障碍「已安装的服务」与每 3 秒通知+Toast 双轨施压

* **行为序列与强迫交互**：
  1. 全屏 WebView 引导页分步展示操作指引，教导受害者前往系统无障碍设置中的「已安装的服务」查找并启用 `My BNL` 服务；而在系统设置页展示的无障碍描述则使用意大利语“查找并阻止病毒”伪装成安全防护模块，与桌面银行名及 HTML 原占位符均不一致。
  2. 一旦检测到受害者未启用无障碍服务或拒绝授权，木马立即进入高频骚扰模式：每 3 秒并发弹出系统通知与 Toast 提示，双轨持续催促并拉回系统设置页，配合 `BIND_DEVICE_ADMIN` 提升后续撤权与卸载门槛。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（无障碍服务描述与引导文案）】**
> * 系统无障碍描述使用意大利语伪安全话术，意为“查找并阻止病毒”；本地 HTML 引导页指导用户进入系统无障碍「已安装的服务」开启该服务（原档未附意大利语逐字原文）。

![阶段 2 实景（同行为序列系统无障碍诱导参照）：Android 无障碍列表与“Allow ... to have full control of your device?”完整控制授权提示流转](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标网银切前台瞬时压栈 WebView 登录覆盖层

* **行为序列与强迫交互**：
  1. 获得无障碍与 `QUERY_ALL_PACKAGES` 权限后，木马实时监控受害者设备上的应用切换，当检测到正版 `My BNL` 或其他意大利银行应用启动时，瞬间在宿主应用上方弹出全屏高仿 WebView 登录页。
  2. 受害者在无感知切换的情况下于仿冒表单内输入网银客户号、PIN 码或登录密码，凭据随即被恶意脚本截获。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以移动网银账户登录或会话超时重新核验为由，诱导受害者在全屏 WebView 覆盖层内提交登录凭据。

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层参照）：展示“Hey, Login Now”、输入框、“Next”按钮与“Forgot password?”链接的全屏覆盖表单流转](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段卡密核验、短信截获与远端操控收割

* **行为序列与强迫交互**：
  1. 在获取首轮登录凭据后，同类银行覆盖层木马会进一步加载银行卡信息与 CVV 核验覆盖层，补齐盗刷所需的卡密要素。
  2. 结合 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS` 及无障碍手势执行能力，木马可拦截交易确认短信（OTP）并配合远端操作完成资金盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿制银行卡详情填写页“Enter card details”、卡组织图标、“Card number”输入框与“Continue”按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **模板化动态换标引擎（`_create_ui2`）**：
  * 与 2025 年西班牙 `BBVA Codigo`（`bdae3cc9`）及同批 `Widiba Token` 样本共享完全一致的代码结构与资产模板（实测内嵌 12 份 HTML/JS 资产，2 个未加壳 DEX 共 15,270,060 字节，35 项权限）。
  * 核心方法 `_create_ui2` 在运行时调用 `Common.Application.getLabelName()` 读取当前应用桌面名称，批量替换 HTML 内的 `"Chrome Update"` / `"Google Chrome"` 硬编码标题，并动态写入当前应用的 Base64 图标，构成高度标准化的 MaaS 换皮流水线。
* **双轨高频催权与反沙箱特征**：
  * 拒权后以 3 秒周期并发触发通知栏提醒与屏幕 Toast，强迫用户完成「已安装的服务」无障碍授权。
  * 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等高敏权限；真机 UTG 实测同样未直接触发无障碍流程，具备反沙箱触发门槛。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇基于本地实测样本静态逆向与真机 UTG 取证归档，暂无独立外部网页报告链接（归属内部事件索引：`[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md`）。
* **真实下载样本**：
  * 完整 SHA-256：`bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_bf56b2f45649c5aa.apk`（原归档 APK：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__bf56b2f456.apk`；本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bf56b2f456`）
