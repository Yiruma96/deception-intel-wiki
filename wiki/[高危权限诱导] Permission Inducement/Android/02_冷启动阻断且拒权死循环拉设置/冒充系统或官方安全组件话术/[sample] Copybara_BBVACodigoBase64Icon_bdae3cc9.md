# [sample] Copybara 假冒 BBVA Codigo 动态换标 HTML 与 5 秒振动通知催权木马（bdae3cc9）

* **攻击类型**：密码框诱导 · 无障碍全权诱导与移动网银令牌覆盖窃密（Accessibility-Driven Mobile Banking Overlay）
* **活跃时间与地区**：2025 年 · 西班牙语区（针对西班牙 BBVA 银行令牌应用 `BBVA Codigo`，与意大利 `Widiba Token`、`My BNL` 同属 Copybara 欧洲银行 MaaS 换皮分支）· 未披露具体感染量与涉案金额
* **涉事软件与样本**：
  * 桌面伪装名称与目标品牌：`BBVA Codigo`（同时内置 `Chrome Update` / `Google Chrome` 模板占位符与西班牙语系统病毒防护伪装说明）
  * 应用包名：`com.ebhgqwi.qzgbqzm`（文件大小 12,130,184 字节，含 2 个未加壳 DEX 共 15,270,168 字节）
  * 恶意家族：`Copybara`
  * 无障碍服务显示名：`BBVA Codigo`（`android:label` 为 `BBVA Codigo`，`android:description` 为西班牙语“允许系统保护您的设备，用无障碍事件查杀病毒”含义文案）
  * 高危权限与组件（共声明 35 项权限，关键项含）：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`
  * 样本 SHA-256：`bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613`
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_bdae3cc96acd1634.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双层品牌伪装与冷启动本地 HTML 动态换标

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面名称与图标伪装为西班牙银行令牌应用 `BBVA Codigo`，诱导受害者安装；但样本内部自带的本地多语言引导 HTML 源码却写死为 `"Chrome Update"` / `"Update your Google Chrome"` 占位符。
  2. 应用冷启动后立即进入不可跳过的全屏 WebView 引导页，并在运行期通过代码将 HTML 中的 `"Chrome Update"` / `"Google Chrome"` 占位字样动态替换为应用自身标签名 `BBVA Codigo`，同时将自身应用图标以 Base64 编码形式注入 `appiconhere` 插槽，使一套通用钓鱼 HTML 模板在视觉上无缝伪装成任何一家目标银行 App 的内置引导页。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 原始占位标题文案】**
> * `"Chrome Update"` / `"Update your Google Chrome"`（运行时被动态替换为当前应用名称 `BBVA Codigo` 及对应 Base64 图标）

#### 阶段 2：三步图文引导强拉无障碍页与 5 秒振动通知死循环催权

* **行为序列与强迫交互**：
  1. 引导页通过三步图文教程明确指导受害者前往系统无障碍服务列表开启同名 `BBVA Codigo` 开关，用户点击页面引导按钮后即强制跳转至系统 `ACCESSIBILITY_SETTINGS` 页面。
  2. 在系统无障碍列表中，服务描述使用西班牙语“系统病毒防护”伪安全话术掩饰真实意图；而该无障碍服务实际声明了 `typeAllMask`（全量读取屏幕事件）、`canPerformGestures`（模拟手势）与 `flagRetrieveInteractiveWindows`（抓取交互窗口内容），与其声称的杀毒功能完全不符。
  3. 若受害者拒绝授予无障碍权限并返回，恶意程序会以 5 秒节流周期持续弹出带振动的通知横幅，并在通知与交互中循环重跳回系统无障碍设置页，直至受害者妥协授权（同时申请 `BIND_DEVICE_ADMIN` 用于后续防卸载对抗）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（无障碍服务描述）】**
> * 系统无障碍列表中的服务描述为西班牙语伪安全提示，大意为“允许系统保护您的设备，用无障碍事件查杀病毒”（原档未附西班牙语逐字原句）。

![阶段 2 实景（同行为序列系统无障碍诱导参照）：从应用引导跳转 Android Accessibility 列表并弹出“Allow ... to have full control of your device?”完整设备控制授权框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：侦测网银切换并压栈高仿 WebView 登录覆盖层

* **行为序列与强迫交互**：
  1. 取得无障碍全权后，木马借助 `QUERY_ALL_PACKAGES` 与无障碍窗口事件监听，实时捕捉受害者打开目标网银或银行令牌应用的时机。
  2. 一旦目标金融应用进入前台，木马立即在原应用上方渲染全屏 WebView 动态覆盖层，诱导受害者重新输入网银账号与登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 覆盖层以移动网银账户登录或会话超时重新核验为由，诱使受害者在仿冒表单中提交真实网银账号与口令。

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层参照）：展示仿冒登录页“Hey, Login Now”、输入栏与“Next”按钮（含“Forgot password?”链接）的全屏压栈流转](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：串联卡密核验、短信通讯录窃取与银行接管

* **行为序列与强迫交互**：
  1. 在套取登录口令后，同序列网银覆盖层攻击流程继续下发二阶段卡密/安全验证覆盖层，进一步搜集银行卡号等支付要素。
  2. 结合声明的 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS` 与无障碍手势/读屏权限，木马可截获银行令牌或短信验证码（OTP）并配合远端接管操作完成账户资金转移。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：白底网页展示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **动态换标 HTML 模板机制**：
  * 本地嵌入式引导页 HTML（样本实测内嵌 12 份 HTML/JS 资产）将标题预设为 `"Chrome Update"` / `"Update your Google Chrome"`，并预留 `appiconhere` 图像占位槽位。
  * 运行期加载 WebView 时，程序动态将模板中的占位品牌字样替换为 `BBVA Codigo`，并将当前 APK 的图标转为 Base64 写入 `appiconhere`，实现零重构成本的跨银行快速换皮（MaaS 流水线特征）。
* **无障碍能力与身份错配特征**：
  * 包名 `com.ebhgqwi.qzgbqzm` 为随机字母组合，与 BBVA 官方及 Google Chrome 均无任何关联。
  * 无障碍配置同时请求 `typeAllMask`、`canPerformGestures`、`flagRetrieveInteractiveWindows` 高危能力集，配合 `BIND_DEVICE_ADMIN`、`REQUEST_INSTALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS` 与 `RECEIVE_SMS` 构建完整端侧监控与防卸载链条。
  * 样本本地字节取证为未加壳标准 APK（2 DEX 共 15,270,168 字节，35 项权限），但在真机 UTG 跑测中未触发无障碍流程，存在反沙箱/环境门控行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇基于本地实测样本静态逆向与真机 UTG 取证归档，暂无独立外部网页报告链接（归属内部事件索引：`[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md`）。
* **真实下载样本**：
  * 完整 SHA-256：`bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_bdae3cc96acd1634.apk`（原归档 APK：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__bdae3cc96a.apk`；本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bdae3cc96a`）
