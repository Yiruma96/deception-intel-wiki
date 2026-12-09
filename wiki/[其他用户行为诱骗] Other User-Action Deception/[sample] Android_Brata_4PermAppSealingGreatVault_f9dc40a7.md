# [sample] Android_Brata_4PermAppSealingGreatVault_f9dc40a7（BRATA 伪装保险库应用「GreatVault」商业加固及空描述协助服务诱权实样）

* **攻击类型**：移动银行木马 / 安卓极简权限商业加固壳无障碍权限诱导（商业加密壳遮蔽全套引导与载荷 + 保险库工具伪装与中性无障碍服务名审查淡化）
* **活跃时间与地区**：2021 年样本（来源池：`MalRadar_2014_2021`；默认葡语服务名面向巴西/葡语区，附英文资源兼顾美国与西班牙等市场，关联 McAfee Labs 2021 年披露的 BRATA 渗入 Google Play 及跨区扩散活动）；原文未单独披露本单一实样的发案数与涉案金额
* **涉事软件与样本**：伪装桌面显示名 `GreatVault`（保险库/密码管理类安全工具外观）；包名 `com.greatvault.mobile`（`targetSdk=29`，体积 `4,254,607` 字节，471 个 ZIP 条目，含 `classes.dex`、`assets/aws_classes.dex`、`assets/sealed1.dex` 及双架构 `libcovault-appsec.so`）；签名证书 `META-INF/GOOGPLAY.RSA`（伪造 Google 主题：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`）；恶意家族 `Brata`；无障碍服务 `com.greatvault.PesphoService`（列表名 `Serviço de Assistência` / `Assistance Service`，`priority=999`，配置 `res/xml/pespho_service_cfg.xml` 缺失 `android:description`）；权限配置：原报告归类为极简 4 权限轮廓，静态清单实测声明 5 项权限（`INTERNET`、`WAKE_LOCK`、`FOREGROUND_SERVICE`、`ACCESS_NETWORK_STATE`、`BIND_ACCESSIBILITY_SERVICE`）；SHA-256 `f9dc40a7dd2a875344721834e7d80bf7dbfa1bf08f29b7209deb0decad77e992`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brata_f9dc40a7dd2a8753.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安全保险库与伪造 Google 签名诱导冷启动

* **行为序列与强迫交互**：
  1. 样本主事件归档关联巴西银行木马诱导架构（`[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案`），原报道背景为 BRATA 借合法工具外壳向多国渗透。该实样在应用商店/分发环节伪装为密码与资产保险库工具 `"GreatVault"`，并采用 `O=Google Inc.` 伪造证书主题以增强可信度。
  2. 受害者点击桌面图标后由 `com.greatvault.MainActivity`（`LAUNCHER`）触发壳入口 `com.inka.appsealing.AppSealingApplication`（配套 `AppSealingService` / `AppSealingIPService`），于运行期解密 `assets/sealed1.dex`、`assets/borlam` 与 `assets/eidask` 中的核心业务与引导逻辑。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用伪装名称（res/values/strings.xml#L31）】**
> * `"GreatVault"`（大保险库，密码与资产管理安全工具语义）

#### 阶段 2：单按钮整屏分步图文引导页阻断推进

* **行为序列与强迫交互**：
  1. 解密后由混淆命名的 6 个原生 Activity（`UcaphyActivity`、`HeaskiActivity`、`AxicamActivity`、`GroveaActivity`、`RelitzActivity`、`AbrimuActivity`，竖屏锁定）依次渲染 5 套自有布局骨架（`res/layout/activity_verazz.xml`、`activity_spudid.xml`、`activity_sosted.xml`、`activity_drimez.xml`、`activity_ukenae.xml`）。
  2. 所有布局均采用「整屏白底 + 居中加粗标题 + 说明文本 + `128dp` 分步引导插图（`res/drawable-*/murial.png`、`wwilla.png`、`tikily.png`）+ 单个推进按钮」结构，布局中未定义任何取消、跳过或拒绝控件，强制受害者按步骤点击推进。
  3. 布局文件中的所有 `TextView` 均刻意省略静态 `android:text` 属性，完整诱导文字由加密 DEX 于运行期调用 `setText()` 动态写入界面。
* **真实诱骗原话 / 界面文案**：原文说明具体应用内引导标题与正文封存于 `AppSealing` 加密资产内，静态阶段未披露逐字诱导语句。

#### 阶段 3：系统无障碍列表「协助服务」中性名称审查淡化诱权

* **行为序列与强迫交互**：
  1. 受害者点击单按钮引导页后，加密载荷在运行期触发跳转系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`），引导用户在「已下载/已安装的服务」列表中启用对应开关。
  2. 在系统列表中，无障碍服务 `com.greatvault.PesphoService` 既不显示 `GreatVault` 品牌名，也不说明任何具体用途，仅以中性名称 `"Serviço de Assistência"`（葡语默认）或 `"Assistance Service"`（英文）示人，且未声明 `android:description`，使系统列表说明栏完全空白，淡化高危权限授予风险。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称（res/values/strings.xml & values-en-rUS/strings.xml）】**
> * `"Serviço de Assistência"`（协助服务 / 辅助服务，葡语默认）
> * `"Assistance Service"`（协助服务 / 辅助服务，英文）

#### 阶段 4：全局读屏与手势注入能力接管边界

* **行为序列与强迫交互**：
  1. 受害者在系统设置中开启开关后，系统回调绑定 `com.greatvault.PesphoService`（声明 `priority=999`）。依据 `res/xml/pespho_service_cfg.xml`，该服务仅配置两项强权限能力位：`canRetrieveWindowContent="true"` 与 `canPerformGestures="true"`，且不限定目标 `packageNames`，在后台对任意前台应用具备全屏内容读取与手势模拟注入能力。
  2. 静态逆向核验显示，包内无本地 HTML/WebView 资产，也无静态明文 URL 或密码框布局字符串；包括拒权循环重跳、防撤权对抗及后续远程窃密/覆盖交互在内的完整运行期逻辑均封装于加密资产 `assets/sealed1.dex` 中，需在动态运行环境下观测验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **商业手游加固壳（AppSealing）深度遮蔽与多 DEX 结构**：
  * `classes.dex` 仅包含 28 个 `com.inka.appsealing.*` 壳类；APK 体积 `4,254,607` 字节，内含 `classes.dex`、`assets/aws_classes.dex`、`assets/sealed1.dex`（3 个 DEX 共 `614,008` 字节）及密文资产 `assets/borlam`、`assets/eidask` 和双架构原生库 `libcovault-appsec.so`（头部为随机密文，明文检索无 `ACTION_ACCESSIBILITY_SETTINGS` 或 `PesphoService` 实现）。
  * 虽部分通用扫描器未标记传统压缩壳指纹，但结合 `com.inka.appsealing.AppSealingApplication` 入口、`libcovault-appsec.so` 及 `assets/sealed1.dex` 可明确证实其商业加固保护机制。
* **布局与资源无意义混淆及运行期注入**：
  * 6 个引导 Activity 与资源文件（`activity_verazz.xml`、`murial.png`、`tikily.png`、`wwilla.png`、`aalind`/`miperl`/`sappoo` 等）全部采用无意义随机词命名。
  * 原生界面布局保留骨架而抽空静态 `android:text`，通过运行期 `setText()` 注入配合 3 套多密度分步教学插图（`128dp`）绕过静态文本审核。
* **极简权限轮廓与无障碍配置锚点**：
  * `AndroidManifest.xml` 实测仅声明 5 项基础权限（`INTERNET`、`WAKE_LOCK`、`FOREGROUND_SERVICE`、`ACCESS_NETWORK_STATE`、`BIND_ACCESSIBILITY_SERVICE`，其中 `FOREGROUND_SERVICE` 为原 4 权限摘要口径之外的实测项），不申请任何短信、联系人或存储权限，完全依赖无障碍读屏与手势注入达成控制目标。
  * `res/xml/pespho_service_cfg.xml`：`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`isAccessibilityTool="false"`，无 `packageNames` 限定与 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BRATA Keeps Sneaking into Google Play, Now Targeting USA and Spain (McAfee Labs)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/brata-keeps-sneaking-into-google-play-now-targeting-usa-and-spain/?hilite=%27Android%27%2C%27Malware%27)
* **真实下载样本**：
  * `Brata`（`com.greatvault.mobile` / `GreatVault`）：本地 `MalRadar_2014_2021` 实样 SHA-256 `f9dc40a7dd2a875344721834e7d80bf7dbfa1bf08f29b7209deb0decad77e992`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brata_f9dc40a7dd2a8753.apk`；本地归档备份：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__f9dc40a7dd.apk`）
