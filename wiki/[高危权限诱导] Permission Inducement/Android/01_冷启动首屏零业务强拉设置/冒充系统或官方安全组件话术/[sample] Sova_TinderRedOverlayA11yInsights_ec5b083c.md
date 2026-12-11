# [sample] Sova 假冒 Tinder Platinum 叠加 Chrome 更新引导、红色全屏遮罩与盗用无障碍说明窃密（ec5b083c）

* **攻击类型**：密码框诱导 · Android 移动银行木马（`Sova` 家族 · `Tinder Platinum` 外壳与 `Chrome` 更新引导页跨品牌错配 + 整屏红色悬浮遮罩 + 盗用微软 `Accessibility Insights` 文案诱开无障碍 + WebView 覆盖层窃密）
* **活跃时间与地区**：2023 年捕获（来源池 `MalwareBazaar_2022_2026`）· 面向海外社交交友及移动银行用户广撒网投放（原档案未披露该单包具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Sova`
  * **伪装应用与桌面名**：`Tinder Platinum`（桌面名称与系统无障碍服务列表项均显示 `Tinder Platinum`，而包内引导页却冒用 `Google Chrome` 浏览器更新，服务描述又冒用 `Accessibility Insights` 无障碍检测工具）
  * **包名**：`com.royal.bottom`
  * **核心恶意组件与资产**：引导页组件 `AccessibilityGuideAc`；包内嵌 `4` 份本地 HTML/JS 资产；整屏红色悬浮遮罩组件；加密动态载荷与 `accessibility_insights_service` 关联字符串
  * **核心高危权限**：AndroidManifest 共声明 `35` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`
  * **SHA-256**：`ec5b083c017570f846f6925b7c79d9e5886525a9b7ba7e514dabad0325c0af5e`（APK 体积 `4,729,164` 字节；含 `2` 个未加壳 DEX，体积共 `1,980,176` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_ec5b083c017570f8.apk`（历史本地实样库路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__ec5b083c01.apk`，真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__ec5b083c01`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 `Tinder Platinum` 会员应用诱导侧载与通知催权

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为付费交友会员应用 `Tinder Platinum`（底层包名为毫不相干的 `com.royal.bottom`）吸引受害者下载侧载。
  2. 应用冷启动后立即通过系统通知栏持续悬挂 `Update app accesses` 横幅，点名催促为 `"Tinder Platinum"` 启用系统访问权限（`Activate`），但紧接着加载的端内引导页却完全脱离交友应用语境。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称与顶部常驻通知横幅原文】**
> * 桌面应用名称：`"Tinder Platinum"`
> * 系统通知横幅：`"Update app accesses"` / `"Enable access for \"Tinder Platinum\""` / 动作按钮 `"Activate"`（更新应用访问权限 / 为 "Tinder Platinum" 启用访问权限 / 激活）

#### 阶段 2：冷启动加载「假 Chrome 更新」本地 HTML 分步教学页

* **行为序列与强迫交互**：
  1. 应用进入 `AccessibilityGuideAc` 界面后，并未展示任何与 Tinder 相关的交友界面，而是直接渲染出一套写着 `Welcome to Chrome`、`Browser updated successfully` 的本地 HTML 引导页，要求点击 `CONTINUE` 并按三步指引开启所谓 `Chrome services`。
  2. 同一屏幕内同时出现通知栏里的 `"Tinder Platinum"` 与正文里的 `"Welcome to Chrome"` 两个毫无关联的品牌；界面未提供任何跳过或关闭按钮，点击 `CONTINUE` 即跳转至系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 引导页逐字原文】**
> * 标题与状态：`"Welcome to Chrome"` / `"Browser updated successfully"`（欢迎使用 Chrome / 浏览器更新成功）
> * 核心诱导正文：`"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“Continue”按钮，然后启用 Chrome 服务。）
> * 三步教学列表：
>   * `"1 Open settings"`（1 打开设置）
>   * `"2 Select Accessibility"`（2 选择无障碍）
>   * `"3 Slide the switch to enable"`（3 滑动开关以启用）
> * 确认按钮：`"CONTINUE"`

![阶段 2 实景（本样本真机 UTG 实测单帧）：顶部通知横幅要求“Enable access for "Tinder Platinum"”，而下方 AccessibilityGuideAc 正文却显示“Welcome to Chrome / Browser updated successfully”与三步无障碍指引及“CONTINUE”按钮，呈现明显跨品牌错配](../../../../assets/samples/android/ec5b083c0175_raw_frame.png)

#### 阶段 3：整屏红色悬浮遮罩、盗用无障碍扫描说明与拒权死锁

* **行为序列与强迫交互**：
  1. 跳转进入系统 `Accessibility` -> `DOWNLOADED APPS` 列表后，待授权条目恢复为与桌面同名的 `Tinder Platinum`；在特定诱导流程下，样本还会利用悬浮窗权限叠加**整屏红色悬浮遮罩**配合受限设置教学，迫使受害者在视觉遮挡或强引导下手动开启开关。
  2. 点开 `Tinder Platinum` 服务详情页时，`android:description` 字段直接盗用微软开源 `Accessibility Insights` 工具的合规说明文案（`"Service allows Accessibility for Android to scan your device for accessibility issues."`），谎称服务仅用于扫描设备无障碍问题以掩饰窗口内容读取与模拟手势能力。
  3. 在真机 UTG 实测中，若受害者拒绝授权（`Deny`）并返回，系统立刻将其弹回并死锁在 `Welcome to Chrome` 引导页（+2.0s 与 +10.5s 均无退出路径），通知横幅持续挂起催促授权。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页伪装描述逐字原文】**
> * 系统列表服务名称：`"Tinder Platinum"`
> * 服务说明正文（`android:description`）：`"Service allows Accessibility for Android to scan your device for accessibility issues."`（该服务允许 Android 无障碍功能扫描您的设备以排查无障碍问题。）

![阶段 3 实景（本样本真机 UTG 实测 8 帧全链路）：从假 Chrome 更新引导页跳转系统无障碍列表中的“Tinder Platinum (Off)”与详情页（显示“scan your device for accessibility issues”伪装描述），并在拒权返回后死锁于引导页的完整轨迹](../../../../assets/samples/android/ec5b083c0175_utg_storyboard.png)

#### 阶段 4：监测前台金融应用覆盖窃密、信息收割与防卸载驻留

* **行为序列与强迫交互**：
  1. 取得无障碍全控授权后，木马持续监听前台应用切换；一旦检测到目标移动银行或支付应用切至前台，即拉起全屏 WebView 钓鱼覆盖层，依次套取网银登录账密与银行卡卡号/有效期/CVV 信息。
  2. 借助 Manifest 声明的 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 与 `BIND_DEVICE_ADMIN` 权限，木马在后台截获短信验证码、窃取联系人与浏览器 Cookie，并通过设备管理与自动点击阻断用户撤权和卸载。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发银行覆盖层表单的具体逐字正文。

![阶段 4 实景（同序列机制参照 · 一阶段账密表单）：移动木马侦测目标应用切前台后压栈的全屏 WebView 登录覆盖层机制参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，伴随软键盘输入与跳转页面）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 二阶段卡密核验）：网银覆盖层木马套取登录凭据后串联的银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **三层毫无关联的跨品牌身份割裂**：
   * 样本在同一生命周期内混用三套互不相关的品牌身份：包外桌面图标与无障碍服务名称冒用交友应用 `Tinder Platinum`（底层包名为 `com.royal.bottom`），端内引导页 HTML 硬编码冒充 `Chrome` 浏览器更新，而无障碍详情页的 `android:description` 则照搬微软 `Accessibility Insights` 工具说明（代码内亦命中 `accessibility_insights_service` 相关字符串）。
2. **双 DEX 结构、内嵌 HTML 资产与权限清单**：
   * 样本 APK 体积 `4,729,164` 字节，无商用加壳特征，包含 `2` 个未加壳 DEX（共 `1,980,176` 字节）及 `4` 份内嵌 HTML/JS 资产，部分核心载荷采用加密动态加载。
   * AndroidManifest 声明 `35` 项权限，明文检出 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
3. **真机实测与静态分析边界**：
   * 真机 UTG 实测已直接证实 `Tinder Platinum` 通知横幅、`Welcome to Chrome` 引导页、系统无障碍列表与详情页借用扫描说明，以及拒权返回后的界面死锁（`TRAPPED_ON_LURE_SCREEN`）；整屏红色悬浮遮罩的特定触发路径与获权后的远端银行 HTML 覆盖层渲染基于静态组件分析及 Sova 家族同序动态行为归纳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`ec5b083c017570f846f6925b7c79d9e5886525a9b7ba7e514dabad0325c0af5e`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_ec5b083c017570f8.apk`
  * **历史本地样本与实测目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__ec5b083c01.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__ec5b083c01`
