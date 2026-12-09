# [sample] Android_BankBot_2024TurkishEDevlet_9cdd0b82（2024 BankBot 仿土耳其电子政务门户「e-Devlet Kapısı」与「Google Play Hizmetleri」无障碍服务伪装实样）

* **攻击类型**：移动银行木马 / 政务门户仿冒与系统级服务伪装诱导无障碍（`attachBaseContext` 二阶段载荷还原 + 无效算术反分析）
* **活跃时间与地区**：2024 年样本（来源池：`MalwareBazaar_2022_2026`；土耳其国家政务门户 `e-Devlet Kapısı` 与 `Google Play Hizmetleri` 面向土耳其受害者，关联土耳其 HGS 高速过路费欠费短信仿冒链）；原文未披露本单一实样的感染规模与涉案金额
* **涉事软件与样本**：伪装桌面显示名 `e-Devlet Kapısı`（土耳其国家电子政务门户）；伪装无障碍服务名 `Google Play Hizmetleri`（Google Play 服务，类 `bag.beach.arrive.wxbiwojccp`，配置 `res/xml/zujmpglksjqznp.xml` 缺失 `android:description`）；通知监听服务 `bag.beach.arrive.ipniwwosfp`（标签 `wlvvxhvey`）；包名 `frog.chalk.balance`（`targetSdk=29`，体积 `3,887,696` 字节，946 个 ZIP 条目，单 `classes.dex` 无 `.so`）；泄露 AOSP 测试签名证书 `Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California`；恶意家族 `BankBot`；22 项权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`；SHA-256 `9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_9cdd0b8226d5612a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动 `attachBaseContext` 二阶段载荷还原与反仿真填充

* **行为序列与强迫交互**：
  1. 样本主事件归档关联土耳其政务/高速欠费钓鱼短信投递（`[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡`）。进程冷启动后立即进入 `Application` 类 `frog.chalk.balance.UEjPxPwPpFnRjCtBnUdPdJmDrLcEpIb.attachBaseContext()`，在调用 `super.attachBaseContext` 之前先执行 `Application.class.getClassUEjPxPwPpFnRjCtBnUdPdJmDrLcEpIb()`，通过 `talentenhance` / `escapeenergy` / `sicksolve` 解密加密资产并由 `trymargin()` 调用 `ZPuZnDqSbQgFgGeZfMyWeMcKzJzDcEjIqQtUfOuHcGbLjMkTgGfHl.vibrantvictory()` 动态还原二阶段载荷。
  2. `Application.onCreate` 内嵌大量无实际业务意义的算术循环，用于消耗动态分析沙箱时间预算并阻碍反编译阅读。
  3. 桌面启动入口在 Manifest 中声明为 `bag.beach.arrive.dqanxgzxd`（含 `android.intent.action.MAIN`、`LAUNCHER` 及 `android.app.role.SMS` 类别），但该组件实体并不存在于可见 `classes.dex` 中，系由二阶段还原后在运行时注册拉起。
* **真实诱骗原话 / 界面文案**：

> **【桌面与安装器伪装应用名称（AndroidManifest.xml）】**
> * `"e-Devlet Kapısı"`（土耳其电子政务门户 / e-Devlet 门户）

#### 阶段 2：政务品牌外衣掩护与隐蔽组件结构

* **行为序列与强迫交互**：
  1. 安装阶段与桌面图标以土耳其国家级电子政务平台 `"e-Devlet Kapısı"` 外衣建立权威信任感，诱导受害者打开应用。
  2. 在内部架构上，应用主体主题设为 `Theme.Translucent.NoTitleBar`，多个 Activity 声明 `android:label=""` 与 `Theme.NoDisplay` / `excludeFromRecents` 以隐藏任务栈切换痕迹，设备管理员接收器（`@xml/sfmztp`）亦将 `android:label` 置空。
  3. 明文 DEX 中未包含 `ACTION_ACCESSIBILITY_SETTINGS` 字符串或土耳其语界面引导文案，实际弹窗与分步诱导页由 `attachBaseContext` 还原的二阶段载荷呈现（随包 `assets/` 内另含 `UOXMi.json` 约 `425KB` 二进制/JSON 资产及 `andorid-en_1.jpg` / `andorid-chs_1.jpg` 等图片资源）。
* **真实诱骗原话 / 界面文案**：原文未在静态明文 DEX 或 `assets/` 中披露应用内诱导正文原文（引导页面逻辑位于运行时还原的二阶段载荷中）。

#### 阶段 3：系统无障碍列表「Google Play 服务」双重身份割裂诱权

* **行为序列与强迫交互**：
  1. 二阶段载荷触发跳转系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`）后，受害者在系统「已下载的服务」列表中看到的服务名称与桌面上的政务门户 `"e-Devlet Kapısı"` 形成品牌割裂，直接冒充系统核心组件 `"Google Play Hizmetleri"`（Google Play 服务）。
  2. 服务声明 `bag.beach.arrive.wxbiwojccp` 完全省略 `android:description` 属性，系统列表中该条目下方无任何功能说明或权限提示，诱导受害者误以为是正常的 Google Play 系统服务开关而予以开启。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名称（AndroidManifest.xml）】**
> * `"Google Play Hizmetleri"`（Google Play 服务）

#### 阶段 4：全局窗口内容监听与多权限协同窃密边界

* **行为序列与强迫交互**：
  1. 受害者开启权限后，系统绑定无障碍服务 `bag.beach.arrive.wxbiwojccp`。依据 `res/xml/zujmpglksjqznp.xml`，该服务配置 `canRetrieveWindowContent="true"`、`flagReportViewIds` 及 `typeWindowContentChanged | typeWindowStateChanged`，未限定 `packageNames`，获得读取任意前台应用界面文字与控件 ID 的全局能力。
  2. 同时应用声明了 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、设备管理员及通知监听服务（`bag.beach.arrive.ipniwwosfp`，标签 `wlvvxhvey`），构成短信拦截、通话监听、静默安装二阶段应用与后台持久化能力面。
  3. 静态字节核验显示，明文包内未包含钓鱼银行登录覆盖层 HTML（`assets/` 中可见 HTML 实为 `angular-filemanager`、`FileBrowser.html`、`vconsole.js`、`wxjs.js` 等文件管理与调试模板资源），具体 `onAccessibilityEvent` 窃密或覆盖行为由二阶段加密载荷于运行期执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **运行时载荷还原与伪包组件机制**：
  * Manifest 声明的所有 `bag.beach.arrive.*` 核心组件（包括 `dqanxgzxd` 启动 Activity、`wxbiwojccp` 无障碍服务与 `ipniwwosfp` 通知监听服务）在可见 `classes.dex` 类表中完全不存在，可见 DEX 仅含 `com`/`frog`/`inspire`/`deputy`/`waste` 等包。
  * 代码锚点 `frog.chalk.balance.UEjPxPwPpFnRjCtBnUdPdJmDrLcEpIb#attachBaseContext` / `#trymargin` 与 `frog.chalk.balance.ZPuZnDqSbQgFgGeZfMyWeMcKzJzDcEjIqQtUfOuHcGbLjMkTgGfHl#vibrantvictory` 负责在冷启动最早阶段解密还原二阶段载荷，并在 `onCreate` 中塞入大量无效算术循环作静态反分析填充。
* **无障碍与隐藏配置锚点**：
  * `res/xml/zujmpglksjqznp.xml`：开启 `canRetrieveWindowContent="true"`、`flagReportViewIds` 及窗口内容/状态变更监听（`canPerformGestures="false"`、`isAccessibilityTool="false"`），无 `packageNames` 限制且无 `android:description`。
  * 反移除基础结构：Manifest 声明设备管理员配置 `@xml/sfmztp`（空标签）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`FOREGROUND_SERVICE` 及多项无标签/透明 `NoDisplay` Activity。
* **静态可见性边界**：APK 静态扫描未命中传统商业加壳特征且无原生 `.so` 库，属**运行期 `attachBaseContext` 载荷还原**型对抗；`assets/` 中现有 HTML 资源为通用文件管理/调试模板（`angular-filemanager`、`FileBrowser.html`、`onboarding_web.html` 等），并非伪造网银密码框页面，具体窃密与覆盖交互依赖运行期加载的二阶段代码实现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案源自本地实样静态逆向与档案归集，无对应外部公开分析网页链接。
* **真实下载样本**：
  * `BankBot`（`frog.chalk.balance` / `e-Devlet Kapısı`）：MalwareBazaar 归档 SHA-256 [`9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0`](https://bazaar.abuse.ch/sample/9cdd0b8226d5612ac6ca5be00e013a67a6f1f376cbc8558332a986c5f16b51b0/)（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_9cdd0b8226d5612a.apk`；本地归档备份：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__9cdd0b8226.apk`）
