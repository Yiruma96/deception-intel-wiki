# [sample] GodFather 空应用名、应用探测与屏幕捕获窃密样本（`com.motivities.grubroot` / `a6ed100a`）

* **攻击类型**：其他用户行为诱骗（静默窃密与屏幕捕获） · 空白桌面名称隐匿、无障碍与 `MediaProjection` 录屏并行及已装应用侦察 Android 木马
* **活跃时间与地区**：2026 年 4 月 6 日（MalwareBazaar 首次捕获时间 `2026-04-06 06:08:18`） · 未限定单一国家（代码字符串包含中英文诱骗词汇 `服务`、`更新`、`update`、`verify`） · 样本文件大小 `4,134,252` 字节，`minSdk=26` / `targetSdk=33`，声明 `7` 项系统权限
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **样本元数据**：包名 `com.motivities.grubroot`，应用名留空（`app_name=""`），原始文件名 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk`，标签 `apk, GodFather, signed`，`minSdk=26` / `targetSdk=33`，SHA-256 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782`
  * **声明权限与高危能力**：`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；底层字节核验同步命中 `AccessibilityService`、`AccessibilityNodeInfo` 与 `MediaProjection` 屏幕捕获能力
  * **提取外联域名**：`https://plus.google.com/`（过滤系统命名空间后唯一明文 URL）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_a6ed100ae42e_a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_a6ed100ae42e4fda.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：空应用名隐匿落盘与前景保活

* **行为序列与强迫交互**：
  1. 样本以随机化包名 `com.motivities.grubroot` 投递，并将应用名称置空（`app_name=""`）以降低在系统应用列表或桌面中的视觉辨识度；同时申请 `targetSdk=33` 以适配高版本 Android 权限与后台限制。
  2. 声明 `FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限，用于在安装激活后维持后台前台服务驻留并规避系统休眠策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：已安装应用侦察与无障碍/录屏能力激活

* **行为序列与强迫交互**：
  1. 样本申请 `QUERY_ALL_PACKAGES` 权限，在端内枚举受害者设备已安装的银行、支付、借贷或安全类应用列表，为后续精准触发窃密提供目标画像。
  2. 虽然常规元数据提取未发现独立无障碍 XML 配置文件，但深入字节扫描确认 DEX 中命中 `AccessibilityService`、`AccessibilityNodeInfo` 以及 `MediaProjection` 相关 API，表明样本具备诱导用户开启无障碍服务与屏幕共享/捕获的完整代码通路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（代码字符串层命中 `accessibility`、`服务`、`update`、`更新`、`verify`、`security`、`chrome`、`install` 等语义关键词）。

#### 阶段 3：后台窃密能力边界与静态可见性

* **行为序列与强迫交互**：
  1. 样本代码字符串命中金融与凭据类关键词（`password`、`pin`、`cvv`、`otp`、`seed`、`overlay`、`bank`、`loan`、`credit`、`webview`、`login`），指向凭据、一次性验证码与加密助记词窃取场景。
  2. **静态边界说明**：样本未加壳且不包含 Flutter `libapp.so`、UniApp 或本地 HTML/WebView 资产（`html_assets` 与业务 `urls` 均为空，仅检出 `https://plus.google.com/`）；若存在动态覆盖层，其 HTML 页面应由远端在运行期下发，在纯静态边界内无法直接观察到预置网页登录框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与 DEX 规模**：APK 体积 `4,134,252` 字节，ZIP 内含 447 个条目，仅含单一 `classes.dex`（约 `7.27 MB`），未检出加壳特征（`packer_hits` 为空）；Flutter `libapp.so`=`False`、UniApp=`False`、内置 WebView 资产=`False`。
* **核心组件列表**：
  * **Activities（5 个）**：`com.motivities.grubroot.selffertility`、`com.google.android.gms.common.api.GoogleApiActivity`、`com.motivities.grubroot.smitten`、`com.motivities.grubroot.illuviums`、`com.motivities.grubroot.truthfully`。
  * **Services（2 个）**：`com.motivities.grubroot.tatouays`、`com.motivities.grubroot.Collier`。
* **高危能力与字符串指纹**：
  * **权限与 API 命中**：`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`。
  * **诱导与金融凭据关键词**：`accessibility`、`服务`、`update`、`更新`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit`、`webview`、`login`。
  * **外联 URL 与钱包地址**：过滤系统命名空间后仅见 `https://plus.google.com/`；未检出 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782）](https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782)
  * [样本静态提取关联 URL（https://plus.google.com）](https://plus.google.com)
* **真实下载样本**：
  * **MalwareBazaar 链接**：[https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/](https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b4c75bb7a9782)
  * **完整 SHA-256**：`a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_a6ed100ae42e_a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_a6ed100ae42e4fda.apk`
  * **关联归档文件与真机目录**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a6ed100ae42e4fda\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a6ed100ae42e4fda\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip`（归档解压密码 `infected`）；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__a6ed100ae4`
