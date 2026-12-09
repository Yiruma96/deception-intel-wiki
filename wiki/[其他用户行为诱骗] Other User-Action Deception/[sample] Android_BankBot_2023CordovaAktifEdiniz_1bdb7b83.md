# [sample] Android_BankBot_2023CordovaAktifEdiniz_1bdb7b83（2023 BankBot Cordova 壳「Asistan」土语祈使句双标伪装「Aktif Ediniz」诱开无障碍实样）

* **攻击类型**：移动银行木马 / 安卓 Cordova 混合壳无障碍与设备管理员诱导（祈使动词短语双标签伪装 + AES 二阶段加密 DEX 动态装载）
* **活跃时间与地区**：2023 年样本（来源池：`MalwareBazaar_2022_2026`；采用土耳其语祈使句 `Aktif Ediniz` 面向土耳其语区用户，关联土耳其仿冒 HGS 高速过路费欠费短信与高仿政务网页盗刷银行卡攻击链）；原文未披露本单一实样的具体感染量与涉案金额
* **涉事软件与样本**：伪装桌面显示名 `Asistan`（内部 `assets/app.xml` 配置 `appname="IG Plus"`）；包名 `melt.pull.leg`（`targetSdk=29`，文件体积 `3,616,948` 字节，声明约 14 项权限）；泄露 AOSP 测试签名证书 `Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California`；恶意家族 `BankBot`；无障碍服务 `spin.window.mobile.lyugp.qvxzpe`（配置 `res/xml/wxgw.xml`，服务名 `Aktif Ediniz`，缺失 `android:description`）与设备管理员 Receiver `spin.window.mobile.wmmrh.osqrcezxrytkr`（同名 `Aktif Ediniz`）；共现高危权限包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_1bdb7b83f3964b84.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动解密二阶段载荷与 Cordova WebView 壳加载

* **行为序列与强迫交互**：
  1. 样本主事件归档关联土耳其仿冒 HGS 欠费短信/政务钓鱼投递链路（`[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡`）。应用冷启动时，首先由 `melt.pull.leg.ZFlSyMqEeNo#attachBaseContext` 与 `melt.pull.leg.STeScUbXqNfMkWo#spoildecide` 触发反射构造 `DexClassLoader`，结合 `com.tkyaji.cordova.DecryptResource` 对高熵加密资产 `assets/uL.json`（`713,992` 字节）执行 AES/CBC 解密并加载二阶段 DEX 载荷。
  2. 前端由 `spin.window.mobile.gkab`（`LAUNCHER` 入口，含 `android.app.role.SMS` 类别）及 Cordova 壳 `com.electroneum.mobile.MainActivity#onCreate` 驱动 WebView 加载页面，依据 `assets/app.xml` 页面清单登记分步教学流程入口（`index`、`intro`、`menututoriales`、`igpluspaso1` ~ `igpluspaso4` 等），同时随包附带通用隐私政策模板 `assets/POLITICAS.html`。
* **真实诱骗原话 / 界面文案**：

> **【Cordova 配置清单与内置通用模板页面标题（assets/app.xml & assets/POLITICAS.html）】**
> * 应用配置名：`appname = "IG Plus"`（与桌面显示名 `Asistan` 错配）
> * 分步页面标题：`"Inicio"`（首页）、`"Tutoriales"`（教程）、`"Paso 1"`（第 1 步）、`"Paso 2"`（第 2 步）、`"Paso 3"`（第 3 步）、`"Paso 4"`（第 4 步）
> * 通用隐私模板文案：`"AppModelo Políticas de Privacidad Nos damos cuenta de que la privacidad de su información personal es importante."`（AppModelo 隐私政策：我们认识到您个人信息的隐私很重要。）

#### 阶段 2：Cordova 插件静默路由跳转无障碍、受限设置与电池优化页

* **行为序列与强迫交互**：
  1. 当受害者在 WebView 引导页中点击继续操作时，页面脚本调用通用 Cordova 插件 `cordova.exec(..., "nativesettings", ...)`，由明文 DEX 中的 `com.phonegap.plugins.nativesettings.NativeSettings#execute` 分发系统设置跳转 Intent。
  2. 插件按传入参数提供三条关键系统设置跳转通道：`"accessibility"` 分支跳转 `android.settings.ACCESSIBILITY_SETTINGS`（系统无障碍列表）；`"application_details"` 分支携带 `package:melt.pull.leg` URI 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`（支持 Android 13+ 受限设置解锁教学）；`"battery_optimization"` 分支跳转 `android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS`（配合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限引导关闭电池优化，保障后台存活）。
  3. 登记在 `assets/app.xml` 中的分步引导页面 `igpluspaso1.html` ~ `igpluspaso4.html` 实际未明文打包于 `assets/` 中，具体诱导话术、按钮设置及拒权处理逻辑由加密二阶段载荷或远端运行期供给。
* **真实诱骗原话 / 界面文案**：原文未在明文 `assets/` 或 DEX 中披露具体土耳其语分步诱导文案原文（引导页面实体位于加密二阶段载荷或远端）。

#### 阶段 3：以土耳其语祈使句「Aktif Ediniz」双标伪装诱使激活高危权限

* **行为序列与强迫交互**：
  1. 受害者进入系统无障碍设置列表或设备管理员授权界面后，面临身份与用途双重遮蔽。
  2. `AndroidManifest.xml` 中无障碍服务 `spin.window.mobile.lyugp.qvxzpe` 的 `android:label` 未填写服务名称，而是直接设为土耳其语祈使动词短语 `"Aktif Ediniz"`（请将其激活），且完全缺失 `android:description` 用途说明，在系统列表中呈现为空白描述。
  3. 与此同时，设备管理员接收器 `spin.window.mobile.wmmrh.osqrcezxrytkr` 同样将 `android:label` 设为 `"Aktif Ediniz"`，利用跨系统权限界面的「一致祈使命令」心理暗示诱导受害者顺从点击开启。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与设备管理员弹窗复用标签（AndroidManifest.xml）】**
> * `"Aktif Ediniz"`（请将其激活）

#### 阶段 4：获权后全局窗口读取与抗卸载持久化结构

* **行为序列与强迫交互**：
  1. 受害者开启 `"Aktif Ediniz"` 无障碍服务后，系统绑定 `spin.window.mobile.lyugp.qvxzpe`。根据 `res/xml/wxgw.xml` 配置，该服务启用 `canRetrieveWindowContent="true"`，监听全局 `typeWindowContentChanged | typeWindowStateChanged` 事件并开启 `flagDefault | flagIncludeNotImportantViews | flagReportViewIds`，未限定目标 `packageNames`，获取读取任意前台应用界面文本与控件树的能力。
  2. 结合 Manifest 部署的 `BIND_DEVICE_ADMIN` 接收器与 `RECEIVE_BOOT_COMPLETED`、`USER_PRESENT` 广播接收器，样本具备开机复活、防卸载与结合短信/通话/通讯录权限窃取敏感数据的完整结构；具体 `onAccessibilityEvent` 执行体封装在 `assets/uL.json` 解密后的二阶段 DEX 中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密二阶段装载与类名随机化**：
  * 可见 `classes.dex`（`dex_count=1`，无原生 `.so` 库）仅保留 Cordova 外壳与 `NativeSettings` 分发器，应用层包名与类名全量随机化（如 `melt.pull.leg.ZFlSyMqEeNo`、`melt.pull.leg.STeScUbXqNfMkWo#spoildecide`、`spin.window.mobile.lyugp.qvxzpe`、`spin.window.mobile.wmmrh.osqrcezxrytkr`、`spin.window.mobile.cimtbvqevr.*` 含多个 `Theme.NoDisplay` 与 `excludeFromRecents` 隐藏界面 Activity）。
  * `assets/uL.json`（`713,992` 字节）头部为高熵密文，由 `com.tkyaji.cordova.DecryptResource` 执行 AES/CBC 解密并由反射 `DexClassLoader` 动态加载；因此无障碍服务 `onAccessibilityEvent` 与拒绝返回重跳循环均不在明文 DEX 中。
* **无障碍与插件跳转配置锚点**：
  * `com.phonegap.plugins.nativesettings.NativeSettings#execute`：分别构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`、`Intent("android.settings.APPLICATION_DETAILS_SETTINGS", uri)` 与 `Intent("android.settings.IGNORE_BATTERY_OPTIMIZATION_SETTINGS")`。
  * `res/xml/wxgw.xml`：`android:accessibilityEventTypes="typeWindowContentChanged|typeWindowStateChanged"`、`android:accessibilityFlags="flagDefault|flagIncludeNotImportantViews|flagReportViewIds"`、`android:canRetrieveWindowContent="true"`，且缺省 `android:description`。
* **静态资产与行为边界说明**：离线静盘资产检查确认 APK 内明文 HTML 资源为内置微软登录/MRAID 广告 SDK 模板文件（如 `msa`/`signup[.]live[.]com` 资源及 `mraid.js`）与通用 `POLITICAS.html` / `LICENSE.html` / `CertificateWarning.html`，未发现攻击者自建的静态明文银行覆盖层登录界面；最终覆盖层与窃密载荷需在 AES 二阶段 DEX 解密运行后方能触发验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案源自本地实样静态逆向与档案归集，无对应外部公开分析网页链接。
* **真实下载样本**：
  * `BankBot`（`melt.pull.leg` / `Asistan`）：MalwareBazaar 归档 SHA-256 [`1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e`](https://bazaar.abuse.ch/sample/1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e/)（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_1bdb7b83f3964b84.apk`；本地归档备份：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__1bdb7b83f3.apk`）
