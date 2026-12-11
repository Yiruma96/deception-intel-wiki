# [sample] Android TeaBot/Anatsa（QR Code Scanner: Add-On）9 个空标签 Activity 与自定义解密载荷劫持无障碍案

* **攻击类型**：高危权限诱导 · Android 银行木马（TeaBot/Anatsa）、伪装实用工具附加组件、加密载荷动态解密加载与全权无障碍劫持
* **活跃时间与地区**：2022 年样本（`MalwareBazaar_2022_2026` 样本池） · 跨区传播（英文界面伪装，内嵌南京 NP Manager 默认重签证书） · 外层无商用加壳（1 个 `classes.dex` 共 `7,143,264` 字节）但核心业务类由自定义 `Application` 从 `assets/` 加密载荷动态解密加载，APK 体积 `3,371,203` 字节（`targetSdkVersion=28`）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`QR Code Scanner: Add-On` / 空名称与无描述（`res/xml/asclllservizio.xml` 未声明 `android:label` 与 `android:description`）/ `com.nnawozvvi.pamwhbawm`（自定义 `Application` 位于独立命名空间 `com.honey.wine.g`）
  * **签名证书主题**：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（NP Manager 默认证书）
  * **恶意家族**：`TeaBot / Anatsa`
  * **高危权限与组件**：Manifest 离线字节清单声明 `30` 项权限（精简核心权限口径 `17` 项），包含 `BIND_ACCESSIBILITY_SERVICE`（`com.nnawozvvi.pamwhbawm.UIDNwaidobaWIODb`，配置 `res/xml/asclllservizio.xml` 声明 `typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`flagRetrieveInteractiveWindows`）、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`RECEIVE_MMS`、优先级 `999` 的 `SMS_DELIVER/SMS_RECEIVED` 接收器 `receiver.AIUbawuidBAWUdi`、专用无标题注入窗口 `inject.uibwduIABuIaw`（`singleTask + excludeFromRecents + Theme.NoTitleBar`）及内置 HTML/JS 资产（`assets/aigames/sConsole.html`）
  * **样本 SHA-256**：`47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot-Anatsa_47bb7f855cdf116c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装「QR Code Scanner: Add-On」工具插件外衣与 9 空标签隐身

* **行为序列与强迫交互**：
  1. 样本以实用工具附加组件名 `"QR Code Scanner: Add-On"`（包名 `com.nnawozvvi.pamwhbawm`）伪装为二维码扫描增强插件诱导侧载安装，并使用南京 NP Manager 默认证书重签名。
  2. `AndroidManifest.xml` 故意构造三套完全割裂的命名空间——桌面显示名 `"QR Code Scanner: Add-On"`、业务包名 `com.nnawozvvi.pamwhbawm` 与解密加载器包名 `com.honey.wine`，同时将全部 9 个业务 Activity（`util.AUInawiOBFA`、`nawIODnaiowdna`、`util.nidwoanAIOWDbwaiuBa`、`util.uaiwdBuaiwbdaD`、`inject.uibwduIABuIaw`、`ioNWOADnaoidWNaod`、`util.InioawndOIADNwaiond`、`opnoPAWNDioaNDW`、`WNiudwabNUDIba`）的 `android:label` 统一置为空字符串 `""`，彻底抹除组件列表与最近任务栏中的可读标识。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装显示名称与空标签对抗配置（`AndroidManifest.xml`）】**
> * 应用桌面显示名（`application@android:label`）：`"QR Code Scanner: Add-On"`（“二维码扫描器：附加组件”）
> * 全部 9 个业务 Activity 的 `android:label`：`""`（空字符串）

#### 阶段 2：冷启动解密 `assets/yftggfU/gg8GIauj91.68w` 载荷并直转无障碍设置

* **行为序列与强迫交互**：
  1. 进程创建时，自定义 `Application` 类 `com.honey.wine.g` 在 `attachBaseContext()` 中调用加载器 `com.honey.wine.a#a(Context)`（内部采用整数 key 异或解密字符串常量表，使外层 DEX 中 `ACCESSIBILITY_SETTINGS` 等关键 API 明文零命中），从 `assets/yftggfU/gg8GIauj91.68w`（zlib 封装 `262,045` 字节、香农熵 `7.995`、无 DEX/PK 魔数的加密态载荷）动态解密释放实际业务类与引导逻辑。
  2. 在真机/模拟器运行实采中，应用从 Activity `InioawndOIADNwaiond` 以 `"QR Code Scanner: Add-On"` 顶部栏外观进入，随即直接切入系统 `Accessibility` 设置页（列表中展示 `Screen reader`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings` 与 `Installed services / 5 services`），并在页面底部叠放圆形 `>` 悬浮按钮及红色提示浮条 `"Tooltip: You need enable Accessibility"` 诱导用户开启无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【真机动态实采引导与提示条文案（`47bb7f855cdf` 实采画面）】**
> * 顶部栏应用名：`"QR Code Scanner: Add-On"`（“二维码扫描器：附加组件”）
> * 红色引导提示条：`"Tooltip: You need enable Accessibility"`（“提示：你需要开启无障碍权限”）

![阶段 2 实景（本机实拍）：TeaBot/Anatsa 启动后以 QR Code Scanner: Add-On 外观转向系统无障碍设置页，并在底部弹出红色提示条 Tooltip: You need enable Accessibility 诱导启用已安装服务](../../../../assets/samples/android/47bb7f855cdf_utg_storyboard.png)

#### 阶段 3：空名称裸服务声明全权能力与专用无标题注入窗口叠层配合

* **行为序列与强迫交互**：
  1. 在系统无障碍服务配置 `res/xml/asclllservizio.xml` 中，样本彻底省略 `android:label` 与 `android:description`，使系统无障碍服务列表中该条目呈现为空名称与无用途说明状态，以规避用户对敏感权限用途的审查；但实际能力位一次性声明 `typeAllMask` 全量事件监听、`canRetrieveWindowContent="true"` 全局屏幕读取、`canPerformGestures="true"` 手势派发及 `flagRetrieveInteractiveWindows`。
  2. 同时在 Manifest 中注册专用注入窗口 `com.nnawozvvi.pamwhbawm.inject.uibwduIABuIaw`（`singleTask`、`excludeFromRecents=true`、`Theme.NoTitleBar`），配合 `SYSTEM_ALERT_WINDOW` 权限用于叠放引导遮罩或金融应用仿冒覆盖层，且不在最近任务中留痕。
* **真实诱骗原话 / 界面文案**：引导文案与叠层内容编译于加密载荷内部（外层 `classes.dex` 仅含通用 `com.google.android.gms` SDK 字符串资源，非应用自研引导文言）；系统无障碍服务配置 `res/xml/asclllservizio.xml` 未提供任何用户可读描述。

#### 阶段 4：优先级 999 短信拦截、电池白名单豁免与全生态持久化窃密

* **行为序列与强迫交互**：
  1. 无障碍服务 `UIDNwaidobaWIODb` 获权后，样本结合 `QUERY_ALL_PACKAGES` 枚举设备上安装的银行与目标应用列表，依托全局读屏与手势注入能力实施界面劫持、凭据窃取与自动化转账操作。
  2. 同时借助优先级 `999` 的 `SMS_DELIVER` / `SMS_RECEIVED` 广播接收器 `receiver.AIUbawuidBAWUdi` 及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`RECEIVE_MMS` 权限拦截与篡改短信验证码，并利用 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与监听 `BOOT_COMPLETED`、`USER_PRESENT`、`PACKAGE_REMOVED` 实现后台驻留、开机自启与卸载感知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与加密载荷分离**：外层 `classes.dex`（`7,143,264` 字节）未加商用壳，Manifest 与无障碍 XML 配置完全可读，但无障碍服务类 `UIDNwaidobaWIODb`、启动 Activity `WNiudwabNUDIba` 与注入 Activity `inject.uibwduIABuIaw` 的实际类体在 `classes.dex` 中均缺失（`com.nnawozvvi` 零命中），由 `com.honey.wine.g#attachBaseContext` 调用 `com.honey.wine.a#a(Context)` 解密加载 `assets/yftggfU/gg8GIauj91.68w`（zlib 封装 `262,045` 字节，香农熵 `7.995`）。
* **字符串解密与反静态分析**：`com.honey.wine.a` 使用整数 key（`262`、`463`、`482`、`513`、`525` 等）异或解密字符串常量表，外层 DEX 搜不到自研 `ACCESSIBILITY_SETTINGS` 明文（所含 `accessibility` 字符串来自 `com.facebook.*` 通用 React Native SDK）。
* **关键配置与代码锚点**：
  * **无障碍全权 XML（`res/xml/asclllservizio.xml`）**：声明 `android:accessibilityEventTypes="typeAllMask"`、`android:canRetrieveWindowContent="true"`、`android:canPerformGestures="true"`、`android:accessibilityFlags="flagDefault|flagIncludeNotImportantViews|flagReportViewIds|flagRetrieveInteractiveWindows"`，刻意缺失 `android:description` 与 `android:label`。
  * **隐身注入窗口与持久化接收器**：`inject.uibwduIABuIaw`（`singleTask + excludeFromRecents + Theme.NoTitleBar`）、`receiver.AIUbawuidBAWUdi`（优先级 `999` 短信接收器）及 `assets/aigames/sConsole.html` 内嵌资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机动态实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot-Anatsa_47bb7f855cdf116c.apk`
