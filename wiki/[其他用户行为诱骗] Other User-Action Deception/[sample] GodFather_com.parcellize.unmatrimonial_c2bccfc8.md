# [sample] GodFather 关联土耳其音乐下载伪装轻量投递样本（`com.parcellize.unmatrimonial` / `c2bccfc8`）

* **攻击类型**：其他用户行为诱骗（恶意应用投递器 / 下载器） · 伪装音乐下载工具、无无障碍声明的轻量级侧载投递与定位采集 Android 样本
* **活跃时间与地区**：2025 年 2 月 26 日（MalwareBazaar 首次捕获时间 `2025-02-26 16:16:29`） · 土耳其语区（伪装应用名为土耳其语 `Müzik İndir`，意为“音乐下载”） · 样本文件大小 `4,857,276` 字节，`classes.dex` 仅 `877,728` 字节（约 `877 KB`），`minSdk=26` / `targetSdk=33`
* **涉事软件与样本**：
  * **标注家族**：`GodFather`（注：该样本无 `BIND_ACCESSIBILITY_SERVICE` 声明且 DEX 体积仅约 `877 KB`，结构特征更接近轻量级二阶段投递器而非典型大型 GodFather 载荷）
  * **样本元数据**：伪装应用名 `Müzik İndir`，原始文件名 `Muzik indir.apk`，包名 `com.parcellize.unmatrimonial`，标签 `apk, GodFather, signed`，`minSdk=26` / `targetSdk=33`，SHA-256 `c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3`
  * **声明权限**：摘要记录含 `android.permission.QUERY_ALL_PACKAGES`、`android.permission.REQUEST_INSTALL_PACKAGES`；底层清单扫描共检出 4 项权限，涵盖 `REQUEST_INSTALL_PACKAGES` 与精确定位权限
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_c2bccfc8b3bd_c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_c2bccfc8b3bdf2da.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其语音乐下载应用伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将 APK 伪装为土耳其语音乐下载工具 `Müzik İndir`（`Muzik indir.apk`），包名使用随机拼合词 `com.parcellize.unmatrimonial`，针对搜索免费音乐下载工具的用户开展社工侧载投递。
  2. 与常规高危恶意软件不同，该样本仅注册 3 个 Activity 组件，未注册任何后台 `Service` 组件，也未申请 `BIND_ACCESSIBILITY_SERVICE` 或配置无障碍 XML，在真机 UTG 跑测中未触发无障碍引导界面。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称】**
> * `"Müzik İndir"`（土耳其语，意为“下载音乐”）

#### 阶段 2：安装未知应用与定位/已装软件信息采集

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中申请 `REQUEST_INSTALL_PACKAGES` 权限，具备在端内诱导用户安装后续 APK 载荷（Dropper 投递）的能力。
  2. 同时申请 `QUERY_ALL_PACKAGES` 与精确定位权限，可用于读取终端已安装应用清单及地理位置信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默载荷投递边界与静态特征

* **行为序列与强迫交互**：
  1. 样本不含 Flutter `libapp.so`、UniApp 或内置 HTML/WebView 资产（`html_assets` 与明文 `urls` 均为空），静态代码未发现本地登录覆盖页。
  2. 代码字符串层仅命中 `password`、`login` 及 `accessibility`、`update`、`pin`、`otp`、`install`、`overlay`、`security`、`verify` 等常规关键词，外联下载链接可能以加密方式存储或位于原生组件中，具体投递载荷需结合动态网络流量观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与代码体量差异**：APK 总大小 `4,857,276` 字节，ZIP 共 422 个条目，未加壳；其中 `classes.dex` 合计仅 `877,728` 字节（约 `877 KB`），明显小于同批典型 GodFather 样本（通常在 `4 MB–9 MB` 以上），表明其更可能是前置投递壳/加载器而非完整网银窃密本体。
* **无障碍缺失特征**：`AndroidManifest.xml` 中未声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 服务组件，无无障碍 XML 配置；字符串扫描仅存在 `AccessibilityNodeInfo` 引用。
* **组件拓扑**：
  * **Activities（3 个）**：`com.parcellize.unmatrimonial.Okawville`、`com.parcellize.unmatrimonial.Tatarian`、`com.parcellize.unmatrimonial.botanics`。
  * **Services**：无。
* **权限与资产边界**：清单共 4 项权限，核心为 `QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 与精确定位；未检出明文外联 URL、TRC-20 地址及本地 HTML 覆盖层资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3）](https://bazaar.abuse.ch/sample/c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3)
* **真实下载样本**：
  * **MalwareBazaar 链接**：[https://bazaar.abuse.ch/sample/c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3/](https://bazaar.abuse.ch/sample/c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3)
  * **完整 SHA-256**：`c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GodFather_c2bccfc8b3bd_c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GodFather_c2bccfc8b3bdf2da.apk`
  * **关联归档文件与真机目录**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2bccfc8b3bdf2da\c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2bccfc8b3bdf2da\c2bccfc8b3bdf2da5fb5c22055a9c4859256be7904933e9e0b92fa31fd0420d3.zip`（归档解压密码 `infected`）；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GodFather__c2bccfc8b3`
