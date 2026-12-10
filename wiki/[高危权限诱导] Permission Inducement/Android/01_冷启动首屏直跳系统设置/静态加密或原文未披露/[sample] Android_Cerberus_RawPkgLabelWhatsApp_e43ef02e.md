# [sample] Android Cerberus 冒用包名字符串「com.whatsapp」并隐藏无障碍描述的加密载荷投递案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、知名包名字符串桌面/无障碍双重伪装、空白服务描述挤空警告与二阶段加密载荷投递
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池） · 全球 · 实样体积 `1,544,899` 字节（单一 `classes.dex` 含 472 类、6 个包，核心载荷加密存储于 `assets/` 私有容器）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`com.whatsapp` / `com.whatsapp` / `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub`（`targetSdkVersion=29`）
  * **签名证书**：泄露的 AOSP 测试签名证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`）
  * **恶意家族**：`Cerberus`
  * **无障碍与核心组件**：无障碍服务类 `seqydttlpalajgmhmj.sdortecrxqaqiwsl.cluuac.znxuix`（配置 `res/xml/logvhecjds.xml`）、Application 解密入口 `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub.Amuffinpromote`、设备管理员接收器 `qrairjiyyaj`（`@xml/gtaffnmjqvimtuee`）、持久化广播接收器 `radrbxzopl`、隐身 Activity `ktxezfmbeebjga` / `upkaszm`
  * **Manifest 声明权限（实测 24 项，核心高危权限）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **样本 SHA-256**：`e43ef02e91e34cc255d2d76b681e8b021532d00ad7fbbff7f8b2e3a1df843243`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_e43ef02e91e34cc2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：直接冒用包名字符串 `com.whatsapp` 伪造桌面与系统列表身份

* **行为序列与强迫交互**：
  1. 攻击者使用随机字母包名 `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub` 封装 `Cerberus` 银行木马，并采用泄露的 AOSP 测试密钥签名；但在 `AndroidManifest.xml` 中，样本将应用桌面显示名称（`application@android:label`）与无障碍服务名称（`service@android:label`）同时直接设为合法头部应用包名字符串 `com.whatsapp`，制造 WhatsApp 或系统内部组件的身份错觉。
  2. 样本在清单中注册了多个 `android:label=""`、`Theme.NoDisplay` 且 `excludeFromRecents` 的隐身 Activity（`ktxezfmbeebjga`、`upkaszm`），部分界面使用 `label_want`、`label_plastic`、`label_oxygen` 等无意义占位资源名，全部业务类名做随机字符串混淆。
  3. 安装包内同时捆绑了 `assets/consent_policy.html` 与 `assets/eula.html`（Avast Software s.r.o. 同意政策及 2018 年 6 月 29 日版 EULA 文档）作为外层合规掩护资产。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面与无障碍列表伪装名称（`AndroidManifest.xml`）】**
> * `"com.whatsapp"`（直接冒用 WhatsApp 官方包名字符串）
>
> **【包内捆绑外层合规掩护文本（`assets/consent_policy.html`、`assets/eula.html`）】**
> * `"Consent Policy This Consent Policy applies to the products and services of Avast Software s.r.o. and its affiliates (collectively as"`（“同意政策：本同意政策适用于 Avast Software s.r.o. 及其关联公司的产品与服务……”）
> * `"Version 1.9 (Revised June 29, 2018) End User License Agreement Please read the terms and conditions of this End User License Agreement (“ Agre"`（“版本 1.9（2018 年 6 月 29 日修订）最终用户许可协议：请阅读本最终用户许可协议的条款与条件……”）

#### 阶段 2：冷启动 `attachBaseContext` 解密二阶段私有容器与 Base64 密文文案

* **行为序列与强迫交互**：
  1. 进程冷启动时，系统回调自定义 `Application` 类 `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub.Amuffinpromote` 的 `attachBaseContext(Context)`，依次调用 `noblehope(Context)` → `chargemansion(Context, ...)`（释放文件）→ `alreadyfamily(File)` → `girlmyth` → `gatemotion`；当 `gatemotion(...)` 返回 `true` 后，调用 `enrichcase(...)` 装载二阶段加密 DEX（随后在 `onCreate()` 中再次调用 `enrichcase`）。
  2. 一阶段 `classes.dex`（仅 472 个类、6 个包）中完全不包含 `AndroidManifest.xml` 声明的无障碍服务类 `seqydttlpalajgmhmj.sdortecrxqaqiwsl.cluuac.znxuix`，亦无静态 `ACTION_ACCESSIBILITY_SETTINGS` 调用字面量；真实无障碍实现与弹窗/跳转控制逻辑藏于 `assets/db_dex.nmp`（文件头 `00 25 36 41 67 7f 48 54…`）、`assets/db_crt.dat` 与 `assets/db_evoapk.dat`（文件头为 `AvastVpsAC1+bh` / `AvastVpsEA1+` 私有加密容器格式）及 `db_elfa.nmp`、`db_elfa.map` 中。
  3. 同时，`res/values/strings.xml` 中预置 `LogSMS`、`actionSettingInection`（字面指向设置页注入）、`autoClick`、`app_inject`、`arrayInjection`、`active_app` 与长达 13K 字符的 `base6401` 等 Base64 密文键，需在运行期由解密载荷解码并渲染诱导对话框或悬浮指引（静态层面无法明文还原运行期动态拉起的前置提示弹窗文稿）。
* **真实诱骗原话 / 界面文案**：原文静态层未见明文弹窗话术（引导配置与文本以 `base6401`、`actionSettingInection` 等 Base64 密文及 `AvastVps` 容器加密保存）。

![阶段 2 实景（同序列机制参照）：通讯服务修复前置阻断弹窗参照画面——Voicemail 灰色背景上弹出白色“Action Required ( 1/2 )”对话框，要求为“Voicemail”开启无障碍服务并仅提供“OK”确认按钮](../../../../assets/samples/android/36158735c544_emu_step1.png)

#### 阶段 3：跳入系统无障碍设置并以空白 `android:description` 挤空风险警示

* **行为序列与强迫交互**：
  1. 加密载荷运行期预期拉起系统无障碍设置页（`Settings.ACTION_ACCESSIBILITY_SETTINGS`），将受害者引导至系统「已下载的服务 / 无障碍」列表中的 `com.whatsapp` 条目（对应声明服务 `seqydttlpalajgmhmj.sdortecrxqaqiwsl.cluuac.znxuix`）。
  2. 该服务的配置文件 `res/xml/logvhecjds.xml` 仅有三行配置（`canRetrieveWindowContent="true"`、事件类型 `typeWindowContentChanged|typeWindowStateChanged` 与 Flags），刻意不声明 `android:description`、`android:summary`、`android:settingsActivity` 与 `packageNames`。
  3. 由此在系统无障碍服务列表项中，该条目仅展示 `com.whatsapp` 名称与图标，描述说明区呈完全空白，利用受信任品牌字符串叠加空白描述来弱化风险警示，诱导用户开启无障碍服务（在同类跨窗催权与后台常驻流转中，攻击者亦常于设置页顶部叠加通知卡片并诱发后台常驻权限确认）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表条目显示文案（`AndroidManifest.xml` `service@android:label`）】**
> * `"com.whatsapp"`（服务描述 `android:description` 与 `android:summary` 均刻意省略留空）

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部叠加“Install-app / Update / Attention required”通知卡片，中央弹出“Let app always run in background?”对话框（含 Deny / Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：全局窗口读屏监听、短信/通讯录窃取与设备管理员抗卸载

* **行为序列与强迫交互**：
  1. 当无障碍服务 `znxuix` 获权被系统绑定后，依托 `res/xml/logvhecjds.xml` 中 `canRetrieveWindowContent="true"`、全局监听范围（`packageNames` 为空）以及 `typeWindowContentChanged|typeWindowStateChanged` 事件配置，可在 `onAccessibilityEvent` 中读取设备全部前台应用窗口内容（具体银行覆盖层与自动点击逻辑封装于二阶段加密载荷，静态未明文暴露，且包内未见静态本地银行登录 HTML 覆盖层）。
  2. 样本同步通过接收器 `qrairjiyyaj` 申报 `BIND_DEVICE_ADMIN` 设备管理员（配置 `@xml/gtaffnmjqvimtuee`）抗卸载，通过高优先级接收器 `radrbxzopl` 监听 `BOOT_COMPLETED` 与 `SMS_RECEIVED` 实现开机自启与短信截获，并请求 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；另在公共组件 `com.eset.commoncore.core.accessibility.CoreAccessibilityService.performActionGuardedApi16` 中可见 `performGlobalAction` 调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 双重伪装标签、隐身 Activity 与高危权限声明**：
  * `application@android:label="com.whatsapp"` 与无障碍服务 `seqydttlpalajgmhmj.sdortecrxqaqiwsl.cluuac.znxuix` 的 `android:label="com.whatsapp"` 同名伪装，而真实包名为随机串 `xpmwjinzd.qzcwcqqkimadlxdk.hsomeub`。
  * 声明无障碍服务 `BIND_ACCESSIBILITY_SERVICE`（`meta-data` 指向 `res/xml/logvhecjds.xml`）、设备管理员 `qrairjiyyaj`（`BIND_DEVICE_ADMIN`，指向 `@xml/gtaffnmjqvimtuee`）、导出服务 `ysebd` / `ecjh` / `fachleegukloo`、开机与短信广播接收器 `radrbxzopl`（`BOOT_COMPLETED` / `SMS_RECEIVED`），以及 `android:label=""` + `Theme.NoDisplay` + `excludeFromRecents` 隐身 Activity（`ktxezfmbeebjga`、`upkaszm`）。
* **`res/xml/logvhecjds.xml` 刻意留空描述配置与 `Amuffinpromote` 二阶段解密加载链**：
  * `res/xml/logvhecjds.xml` 仅含三行基础声明：`canRetrieveWindowContent="true"`、事件类型 `typeWindowContentChanged|typeWindowStateChanged` 与 Flags，缺失 `android:description`、`android:summary`、`android:settingsActivity` 与 `packageNames`。
  * `Amuffinpromote.attachBaseContext()` 装载链：`noblehope(Context)` → `chargemansion(Context, ...)` → `alreadyfamily(File)` → `girlmyth` → `gatemotion` → `enrichcase(...)`，从 `assets/db_dex.nmp`（魔数 `00 25 36 41 67 7f 48 54…`）、`assets/db_crt.dat` / `db_evoapk.dat`（魔数 `AvastVpsAC1+bh` / `AvastVpsEA1+`）及 `db_elfa.nmp` / `db_elfa.map` 解密加载二阶段载荷。
* **`res/values/strings.xml` Base64 密文资产键名**：
  * 包含 `LogSMS=N2JjNA==`、`actionSettingInection=NmJjNw==`、`arrayInjection=NmJjMg==`、`autoClick=NmljNg==`、`app_inject`、`active_app` 及 13K 字符大块密文 `base6401`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalRadar_2014_2021` 样本池在野实样静态逆向分析）
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`e43ef02e91e34cc255d2d76b681e8b021532d00ad7fbbff7f8b2e3a1df843243`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_e43ef02e91e34cc2.apk`
