# [sample] MaliBot 伪装 Amazon 应用夹带桌面入口与卡车游戏壳的银行覆盖层木马样本剖析

* **攻击类型**：Android 密码框诱导 · 仿冒知名品牌应用结合无障碍权限诱导、桌面接管声明与目标银行 WebView 登录/卡密覆盖层窃密
* **活跃时间与地区**：2022 年在野捕获 · 面向 Android 移动网银及加密货币用户群体（本地归档实样，未披露具体受害区域与定量统计）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面及系统无障碍列表显示为 `Amazon App`，包名 `com.slhytrowb.wfxaicaiw`（与亚马逊官方毫无关联）；`Application` 类沿用无关卡车停车游戏存根 `com.car.parking.master.puzzle.truck.games.k`；夹带 `Launcher3` 资源并将 `PixelLauncher` 声明为 `HOME` 桌面入口；混入 `WeTV/Tencent` 视频 Logo 与资产
  * **恶意家族**：`MaliBot`
  * **远程诱导端点（真机实测画面可见）**：`hxxps://socrersutagans[.]site/?botid=53bde5863d22b0ea&page=accessibility&botke...`
  * **高危权限与组件**：Manifest 声明 25 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`；关键类与 API 命中 `AccessibilityService`、`AccessibilityNodeInfo`、`AccessibilityRequestActivity`、`BrowserAppActivity`、`StartActivity`
  * **样本哈希与体积**：SHA-256 `3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054`（APK 体积 `5,403,087` 字节，含 1 个未加壳 DEX `6,634,476` 字节，运行期另解密约 `819 KB` 加密载荷，内嵌 HTML/JS 资产 2 份）
  * **本地样本路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/MaliBot_3eb7efa71648ae81.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装入场（仿冒 Amazon App 侧载安装）

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 伪装为「Amazon App」诱导受害者在 Android 设备上侧载安装。
  2. 为规避静态排查，外层套用无关卡车停车小游戏 `Application` 存根（`com.car.parking.master.puzzle.truck.games.k`），并在包内混杂 `Launcher3` 资源、`WeTV/Tencent` 图标及多份本地 HTML/JS 资产；安装后在系统应用列表与主屏选择器中显示为 `Amazon App`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导下载的具体外链话术。

#### 阶段 2：桌面入口劫持与远程无障碍引导页拉起

* **行为序列与强迫交互**：
  1. 启动后，`BrowserAppActivity` 尝试加载远程 C2 引导页 `hxxps://socrersutagans[.]site/?botid=53bde5863d22b0ea&page=accessibility&botke...`（在离线测试环境中页面显示 `Webpage not available` / `net::ERR_INTERNET_DISCONNECTED`）。
  2. 由于样本在 Manifest 中异常声明了 `HOME` 桌面入口（内嵌 `PixelLauncher`），系统随后弹出主页选择器 `ResolverActivity`，询问用户是否使用 `Pixel Launcher` 或 `Amazon App` 作为默认桌面。
  3. 应用内部通过组件跳转到透明 `AccessibilityRequestActivity` 与 `StartActivity`，衔接无障碍权限诱导流程。
* **真实诱骗原话 / 界面文案**：

> **【真机实测界面与权限诱导文案】**
> * 系统主屏选择器界面：`"Use Pixel Launcher as Home"`（将 Pixel Launcher 用作主屏幕）/ `"Use a different app"`（使用其他应用）/ `"Amazon App"`
> * 透明无障碍引导文案：`"Update settings"`（更新设置）/ `"Enable accessibility access"`（启用无障碍访问权限）
> * 无障碍服务伪装描述：`"Android 无障碍问题扫描服务"`（借系统安全扫描名义降低用户戒心）

![阶段 2 实景（本样本真机 UTG 实测画面）：记录 BrowserAppActivity 加载远程 page=accessibility 引导页断网报错、ResolverActivity 弹出 Use Pixel Launcher as Home 与 Amazon App 选择器，以及 PixelLauncher 应用抽屉实景](../../assets/samples/android/3eb7efa71648_utg_storyboard.png)

#### 阶段 3：端内无障碍权限强迫授权

* **行为序列与强迫交互**：
  1. 当远端引导页或本地内置 HTML 引导页面加载成功后，程序以系统更新或无障碍安全检查为由，通过透明 `AccessibilityRequestActivity` 引导受害者前往系统无障碍设置页。
  2. 系统无障碍列表中该服务直接沿用桌面名 `@string/app_name`（即 `Amazon App`），一旦用户开启开关，恶意服务即获得全量窗口节点读取（`AccessibilityNodeInfo`）、界面监听、手势模拟及结合 `SYSTEM_ALERT_WINDOW` / `QUERY_ALL_PACKAGES` 的前台应用监测能力。
* **真实诱骗原话 / 界面文案**：原文未披露更多独立弹窗逐字原话（核心引导文案见阶段 2）。

#### 阶段 4：目标银行切前台覆盖层注入与凭据/卡密收割

* **行为序列与强迫交互**：
  1. 获得无障碍服务与悬浮窗权限后，`MaliBot` 载荷在后台持续监测前台运行应用；一旦检测到用户打开目标移动网银、支付或加密货币钱包应用，立即从远端拉取或由本地注入高仿 WebView 钓鱼页面压栈覆盖在正版应用上方。
  2. 首屏高仿登录覆盖层诱导受害者输入账号与登录口令；按照同序列移动银行覆盖层木马通用收割流程，部分场景还会串联二阶段银行卡核验覆盖层，进一步套取银行卡号、有效期或 CVV 等卡密信息。
  3. 同步利用已声明的 `RECEIVE_SMS` 与 `SEND_SMS` 权限截获短信双因素验证码（OTP），配合已窃取的登录凭据完成资金盗刷与账户接管。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列通用 WebView 登录与卡密核验覆盖层参考文案】**
> * 登录覆盖层参照：`"Hey, Login Now"`（嘿，立即登录）/ `"Employee ID"`（员工 ID / 账号输入框）/ `"Next"`（下一步）/ `"Forgot password?"`（忘记密码？）
> * 二阶段卡密覆盖层参照：`"Enter card details"`（输入银行卡详细信息）/ `"Card number"`（卡号）/ `"Continue"`（继续）

![阶段 4 实景（同行为序列 WebView 登录覆盖层参照）：仿制账号登录表单页面，展示 Hey, Login Now 标题、输入框与蓝色 Next 按钮](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列二阶段银行卡核验覆盖层参照）：白底 WebView 显示 Enter card details、各卡组织标识、Card number 输入框与蓝色 Continue 按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 身份错配与多载体混杂特征**：
  * **包名与品牌冲突**：包名 `com.slhytrowb.wfxaicaiw` 随机生成，桌面与无障碍列表却伪装为 `Amazon App`。
  * **无关游戏存根**：`Application` 入口类沿用卡车停车小游戏类名 `com.car.parking.master.puzzle.truck.games.k`，运行期解密约 `819 KB` 恶意载荷接管实际业务。
  * **异常桌面与资源残留**：夹带完整 `Launcher3` 资源并将 `PixelLauncher` 注册为 `HOME` Category 桌面入口；资源目录中混入 `WeTV/Tencent` 视频品牌图标。
* **静态字节核验指标**：
  * 未加壳标准 DEX 结构（1 个 DEX，共 `6,634,476` 字节），Manifest 声明 `25` 项权限，内嵌 `2` 份 HTML/JS 资产。
  * 核心敏感 API 与权限明文命中：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`QUERY_ALL_PACKAGES`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样独立逆向档案，暂无外部权威网页报告链接（关联事件档案见同目录 `[事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密.md`）。
* **真实下载样本**：
  * **来源平台**：本地实测 Android 恶意样本库
  * **完整 SHA-256**：`3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/MaliBot_3eb7efa71648ae81.apk`
