# [事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect

* **攻击类型**：高危权限诱导 · 借疫情公共卫生热点伪装权威应用，通过远端 WebView 社工引导或温和权限升级弹窗诱导开启无障碍服务，并四步教唆关闭 Google Play Protect 或调暗屏幕静默窃取网银凭据与验证码
* **活跃时间与地区**：2020 年捕获 `CORONA TAKIP`（土耳其，面向土耳其语用户，归属 `MalRadar_2014_2021` 样本池）；2021 年 11 月 9 日捕获同题材 `Sova` 仿 `NHS COVID-19` 样本（面向英国公共卫生防疫场景，来源 `live_malwarebazaar`；均未披露具体感染数量与涉案金额）
* **涉事软件与样本**：
  * **实样 1 · `Banker` 家族（`CORONA TAKIP`）**：
    * **伪装应用名称**：`CORONA TAKIP`（土耳其语“新冠追踪”应用）
    * **应用包名与核心组件**：`com.turenak.ch`；入口 `MainActivity`（启动后通过 `setComponentEnabledSetting` 自禁用桌面图标）、无界面跳转组件 `ActivityAccessibility`、Play Protect 拆盾向导 `ActivityPlayProtect`
    * **无障碍服务配置**：列表显示名 `UYGULAMA AKTIFLESTIRME ONAYI`（土耳其语“应用激活批准”）；省略 `android:description`；`serviceconfig.xml` 中 `settingsActivity` 跨包伪造指向不存在的 `com.example.android.Activity.MainActivity`
    * **高危权限与敏感 API**：`AndroidManifest.xml` 声明 `26` 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`；代码命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`
    * **文件规格与 SHA-256**：未加壳标准 APK（`387,304` 字节，含明文 `classes.dex` `369,920` 字节） · `dfb54d6c468271c73865d45e54b9dd942a18e716d608cf9233f1122cf79bab8c`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_dfb54d6c468271c7.apk`
  * **实样 2 · `Sova` 家族（`NHS COVID-19`）**：
    * **伪装应用名称**：`NHS COVID-19`（无障碍服务显示标签同为 `NHS COVID-19`）
    * **应用包名与签名**：`com.cngegvutkpq.fixfsdf.hdn`（随机三段包名）；采用泄露的 AOSP 测试密钥签发（`leaked-aosp-testkey`）
    * **高危权限与原语**：声明 `21` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、通知监听权限、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `SYSTEM_ALERT_WINDOW`；DEX 命中 `screen_brightness_zero`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader` 与 `AccessibilityNodeInfo`
    * **文件规格与 SHA-256**：未加壳标准 APK（`5,511,659` 字节，含 1 个 DEX 与 8 份内嵌 HTML/JS 资产） · `2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova_2124777f7101_2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova_2124777f710199d4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借疫情官方防疫与医疗机构品牌诱骗侧载落地

* **行为序列与强迫交互**：
  1. **土耳其疫情追踪诱饵（`CORONA TAKIP`）**：攻击者利用 2020 年新冠疫情热点，将银行木马伪装为土耳其语官方防疫追踪应用 `CORONA TAKIP`（包名 `com.turenak.ch`）诱导用户侧载安装。应用 `MainActivity` 启动后调用 `setComponentEnabledSetting` 自禁用桌面启动图标以隐藏应用存在。
  2. **英国公卫通行证诱饵（`NHS COVID-19`）**：2021 年捕获的 `Sova` 木马借英国国家医疗服务体系（NHS）防疫需求，伪装为官方应用 `NHS COVID-19` 诱导侧载安装，底层采用随机包名 `com.cngegvutkpq.fixfsdf.hdn` 与公开泄露的 AOSP 测试证书签名。
* **真实诱骗原话 / 界面文案**：原文未披露包外短信或钓鱼网页的具体引流文案；安装包向用户展示的应用标识分别为 `"CORONA TAKIP"` 与 `"NHS COVID-19"`。

#### 阶段 2：远端 WebView 托管引导或“更新应用权限”温和弹窗铺垫

* **行为序列与强迫交互**：
  1. **远端动态加载社工页（`CORONA TAKIP`）**：为规避本地 APK 静态资源扫描，`CORONA TAKIP` 将全部土耳其语诱骗文案托管于远端加载的 WebView 页面，不在包内硬编码长篇诱导话术；用户按页面引导点击后，交由本地无界面组件 `ActivityAccessibility` 触发系统跳转。
  2. **温和升级借口弹窗（`Sova / NHS COVID-19`）**：`Sova` 不使用恐吓型告警，而是直接弹出温和的系统化升级提示弹窗（标题 `enable_accessibility_title`，正文 `enable_accessibility_message`），将高危无障碍授权包装为更新防疫应用访问权限的常规步骤。
* **真实诱骗原话 / 界面文案**：

> **【`Sova / NHS COVID-19` 包内 ARSC 提取的无障碍诱导弹窗原文】**
> * 弹窗标题（`enable_accessibility_title`）：`"Update app accesses"`（更新应用访问权限）
> * 弹窗正文（`enable_accessibility_message`）：`"Enable access for \"NHS COVID-19\""`（为“NHS COVID-19”启用访问权限）
>
> **【原文转述话术（`CORONA TAKIP` 远端 WebView 引导）】**
> * 将全部疫情追踪与权限授权说辞托管于远端加载的 WebView 页面中，引导用户配合完成后续系统权限激活操作（本地样本无远端网页离线原文留存）。

![阶段 2 机制参照（本机实拍同类样本 `282a4dcdc285` UTG 序列）：展示恶意应用先在端内通过安全检查/激活引导框驱动用户跳转系统无障碍授权弹窗的典型前置流转参照](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：伪装“应用激活批准”诱导开启无障碍并四步教唆关闭 Play Protect

* **行为序列与强迫交互**：
  1. **无界面组件直跳无障碍列表与“审批项”伪装（`CORONA TAKIP`）**：`ActivityAccessibility` 直接调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 将用户送入系统无障碍设置列表（`Accessibility`）。在 `DOWNLOADED APPS` 列表中，服务名被改为系统审批口吻的土耳其语 `"UYGULAMA AKTIFLESTIRME ONAYI"`（应用激活批准），且刻意省略 `android:description`，进入详情页仅显示 `"No description provided."`。
  2. **完全控制弹窗交互与拒权降级表现（`CORONA TAKIP`）**：用户点击开关后触发系统完全控制警告弹窗（`"Allow UYGULAMA AKTIFLESTIRME ONAYI to have full control of your device?"`）。在真机测试中点击 `Deny` 拒绝授权后，设备退回桌面并在底部弹出提示框 `"Enable access for 'UYGULAMA AKTIFLESTIRME ONAYI'"`，本变体未继续死循环强拉设置页。
  3. **专职四步向导关闭 Google Play Protect（`CORONA TAKIP`）**：除无障碍授权外，样本还专门内置独立向导页 `ActivityPlayProtect`，将削弱终端安全检测基线的过程拆分为 4 个可视化步骤，逐步教唆用户打开 Google Play 商店设置并关闭 Google Play Protect 查杀保护开关。
  4. **单步诱导开启无障碍与通知监听（`Sova / NHS COVID-19`）**：经弹窗引导进入系统无障碍列表后，诱导用户开启显示名为 `NHS COVID-19` 的无障碍服务，并同步索取通知监听与短信、联系人权限。
* **真实诱骗原话 / 界面文案**：

> **【`CORONA TAKIP` 系统无障碍列表伪装服务名与桌面提示文案（真机实采）】**
> * 无障碍列表服务名：`"UYGULAMA AKTIFLESTIRME ONAYI"`（应用激活批准）
> * 拒权退回桌面后提示框：`"Enable access for 'UYGULAMA AKTIFLESTIRME ONAYI'"`（为“应用激活批准”启用访问权限）
>
> **【原文转述话术（`CORONA TAKIP` `ActivityPlayProtect` 四步关盾向导）】**
> * 专设 `ActivityPlayProtect` 分 4 步教唆用户定位并关闭 Google Play 保护（Play Protect）开关，解除系统级恶意应用检测与卸载阻断。
>
> **【`Sova / NHS COVID-19` 无障碍服务标签原文】**
> * `"NHS COVID-19"`

![阶段 3 实景（本机实拍 · `Banker / CORONA TAKIP` 样本 `dfb54d6c`）：系统无障碍列表 DOWNLOADED APPS 下显示伪装审批服务名 "UYGULAMA AKTIFLESTIRME ONAYI (Off)"](../../../../assets/samples/android/dfb54d6c4682_raw_frame.png)

![阶段 3 实景（本机实拍 · `Banker / CORONA TAKIP` 样本 `dfb54d6c` UTG 7 帧全链路）：完整记录从无障碍列表进入 UYGULAMA AKTIFLESTIRME ONAYI 服务详情（"No description provided."）、系统完全控制警告弹窗点击 Deny 至退回桌面显示 "Enable access for 'UYGULAMA AKTIFLESTIRME ONAYI'" 提示卡的过程](../../../../assets/samples/android/dfb54d6c4682_utg_storyboard.png)

#### 阶段 4：黑屏调暗掩护、屏幕窃录与银行凭据/验证码收割

* **行为序列与强迫交互**：
  1. **`CORONA TAKIP` 窃录与 OTP 收割**：在获得无障碍控制且 Play Protect 被关闭后，木马借助 `PACKAGE_USAGE_STATS` 监测前台金融应用启动，调用 `MediaProjection` 窃录屏幕画面，并利用 `READ_SMS`、`RECEIVE_SMS` 与 `READ_CONTACTS` 收割银行凭据、一次性短信验证码（OTP）与通讯录。
  2. **`Sova / NHS COVID-19` 黑屏调暗静默窃密**：获权后调用 DEX 中的 `screen_brightness_zero` 原语将设备屏幕亮度调至全黑以伪装息屏，在黑屏掩护下通过 `AccessibilityNodeInfo` 自动化操作网银界面，结合 `keyguard_pin_check`、`webview_js_interface`（向 WebView 注入脚本窃取会话 Cookie）与 `dynamic_dex_loader` 完成凭据、Cookie 及 2FA 验证码窃取。
* **真实诱骗原话 / 界面文案**：原文与样本档案未披露本阶段附加诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Banker / CORONA TAKIP`（`dfb54d6c`）未加壳明文取证特征**：
  * APK 总计 `387,304` 字节（未加壳，含单一明文 DEX `369,920` 字节），包名 `com.turenak.ch`。
  * `MainActivity` 启动后通过 `setComponentEnabledSetting` 自禁用桌面图标；无界面 `ActivityAccessibility` 单步跳转 `ACTION_ACCESSIBILITY_SETTINGS`，独立向导 `ActivityPlayProtect` 专职实施 4 步关闭 Play Protect 教学。
  * 无障碍服务显示为 `UYGULAMA AKTIFLESTIRME ONAYI` 并省略 `android:description`，`serviceconfig.xml` 中 `settingsActivity` 跨包伪造指向不存在的 `com.example.android.Activity.MainActivity`。
  * `AndroidManifest.xml` 声明 `26` 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`；DEX 命中 `AccessibilityService`、`AccessibilityNodeInfo` 与 `MediaProjection`。
* **`Sova / NHS COVID-19`（`2124777f`）ARSC 社工与黑屏原语特征**：
  * 未加壳标准 APK（`5,511,659` 字节，含 1 个 DEX 与 8 份内嵌 HTML/JS 资产），包名 `com.cngegvutkpq.fixfsdf.hdn`，使用泄露 AOSP 测试密钥签名。
  * 包内 ARSC 明文记录 `accessibility_service_label`（`"NHS COVID-19"`）、`enable_accessibility_title`（`"Update app accesses"`）与 `enable_accessibility_message`（`"Enable access for \"NHS COVID-19\""`）。
  * 清单声明 `21` 项权限（含无障碍、通知监听、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`）；DEX 命中 `screen_brightness_zero`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader` 与 `AccessibilityNodeInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案基于本地实测样本（`MalRadar_2014_2021` 样本池与 `live_malwarebazaar` 捕获实样）的静态字节取证与真机 UTG 动态分析生成，原始旧档案未附独立外部厂商网页链接。
* **真实下载样本**：
  * **样本 1（`Banker / CORONA TAKIP`）**：完整 SHA-256 `dfb54d6c468271c73865d45e54b9dd942a18e716d608cf9233f1122cf79bab8c` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_dfb54d6c468271c7.apk`
  * **样本 2（`Sova / NHS COVID-19`）**：完整 SHA-256 `2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Sova_2124777f7101_2124777f710199d4051c9d67185dc4dbb55252d65b57642222eee444c5c06d88.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Sova_2124777f710199d4.apk`
* 无外部网页来源（本档案基于 `MalRadar_2014_2021` 样本池实测 APK 的静态取证与真机 UTG 动态分析生成；关联母事件见 `[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect`）
* 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_dfb54d6c468271c7.apk`
* 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__dfb54d6c46.apk`
* 本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__dfb54d6c46`
