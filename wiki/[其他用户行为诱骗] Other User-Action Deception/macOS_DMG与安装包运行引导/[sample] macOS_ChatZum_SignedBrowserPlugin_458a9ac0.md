# [sample] macOS ChatZum 有效签名安装器插件（InstallerPlugin）浏览器劫持样本分析（458a9ac0）

* **攻击类型**：高危权限诱导 · macOS 有效开发者签名滥用、`InstallerPlugin` 安装器插件捆绑与浏览器会话劫持（`OSX.ChatZum` 家族）
* **活跃时间与地区**：未在原始情报与样本元数据中披露具体活跃时间、地区与感染规模（来源池：`ObjectiveSee_Local`）
* **涉事软件与样本**：
  * **恶意家族与归档名**：`OSX.ChatZum`（关联别名 `Okaz`、`Zako`），原始归档名 `ChatZum (Okaz, Zako).zip`，内层载荷路径 `ChatZum (Okaz, Zako)/ChatZum`
  * **开发者签名与 Bundle ID**：持有有效 Apple 第三方开发者签名 `Developer ID Application: Eyal Fishler (9ZPZJDE55W)`（证书链：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Eyal Fishler (9ZPZJDE55W)`），签名标识 `com.zako.chatzum.PackagePlugin`
  * **载体形态与链接框架**：`Mach-O x86_64`（`39,456` 字节，magic `cffaedfe07000001`），链接 `InstallerPlugins`、`AppKit`、`Cocoa`、`Foundation` 框架
  * **样本内提取 URL（Apple 证书基础设施）**：`hxxp://crl[.]apple[.]com/root[.]crl`、`hxxps://www[.]apple[.]com/appleca/`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`、`hxxp://crl[.]apple[.]com/timestamp[.]crl`
  * **主载荷 SHA-256**：`458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c`
  * **归档包 SHA-256**：`c5d05e532d9f98cf693a7956819281556b6886fb53139495e3034e08b1f1c794`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.ChatZum_458a9ac08611_ChatZum (Okaz, Zako).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.ChatZum_458a9ac086116fa0.bin`
  * **本地解包实样路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\458a9ac086116fa0\ChatZum`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法 `.pkg` 安装向导捆绑与有效签名信任伪装

* **行为序列与强迫交互**：
  1. `OSX.ChatZum` 借助第三方免费软件或工具的 `.pkg` 安装包进行捆绑分发，在 macOS 原生 `Installer.app` 安装器向导流程中作为 `InstallerPlugin` 插件加载执行。
  2. 由于插件二进制 `com.zako.chatzum.PackagePlugin` 持有有效的 Apple 第三方开发者签名（`Developer ID Application: Eyal Fishler (9ZPZJDE55W)`，可完整验证至 Apple 根证书），可在不触发 Gatekeeper「未识别开发者」拦截告警的前提下顺利加载。
* **真实诱骗原话 / 界面文案**：本样本静态字节未提取到前端展示的欢迎页或插件勾选文案。

![阶段 1 实景（同行为序列原生安装器向导界面参照）：macOS Installer.app 标准多步安装向导界面（含 Introduction、Destination Select、Installation Type 等步骤），攻击插件即嵌入此类原生向导流程以降低用户戒心](../../assets/samples/macos/ref_macos_pkg_installer_wizard.png)

#### 阶段 2：安装面板勾选交互诱导授权

* **行为序列与强迫交互**：
  1. 在安装向导交互面板中，插件通过 `InstallerPlugins` 框架向用户呈现勾选框控件（静态逆向实测 ObjC 方法 `installCheckBox`、`setInstallCheckBox:`、`setInstall:`）。
  2. 用户在常规软件安装心理预期下连续点击向导的「Continue / 安装」按钮，即可同时触发插件的安装授权逻辑，无需额外弹出可疑的系统密码框。
* **真实诱骗原话 / 界面文案**：本样本静态字符串面未保留勾选框具体展示文本（仅确认控件方法绑定逻辑存在）。

![阶段 2 实景（同行为序列权限诱导前置跳板参照）：利用常规功能引导步骤诱使用户点击确认，进而借合法宿主身份发起高敏脚本或访问授权请求](../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 3：浏览器配置目录写入与会话劫持（静态边界说明）

* **行为序列与强迫交互**：
  1. 根据 `OSX.ChatZum` 家族外部情报及档案记录，插件在获得执行与目录访问能力后，向 Safari、Chrome 等浏览器扩展及配置目录植入恶意插件或工具栏，篡改默认主页与搜索引擎，长期驻留并劫持浏览会话与登录凭据。
  2. 静态边界说明：对本地 `39,456` 字节 Mach-O 二进制的静态字符串提取仅命中 5 条 Apple CRL/OCSP/CA 证书基础设施 URL，未在明文字符串中检出具体浏览器扩展路径、钱包关键字或外传 C2 地址，相关浏览器篡改与凭据收集细节属于 `OSX.ChatZum` 家族动态行为情报。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

![阶段 3 实景（同行为序列 TCC 目录访问授权框参照）：macOS 系统弹窗请求访问受保护用户目录文件（含 Don't Allow 与 Allow 按钮），对应借合法应用或安装器身份撬动全盘/受保护目录读取权的典型界面](../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与有效开发者签名链**：
  * 实测文件体积 `39,456` 字节，magic 为 `cffaedfe07000001`（64 位小端 `x86_64` Mach-O）。
  * `code_sig.signed=true`，`signing_id="com.zako.chatzum.PackagePlugin"`；证书链验证路径为 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Eyal Fishler (9ZPZJDE55W)`。
* **Objective-C 方法与链接框架**：
  * 链接框架：`InstallerPlugins`、`AppKit`、`Cocoa`、`Foundation`。
  * 实测 ObjC 方法符号：`setInstall:`、`installCheckBox`、`setInstallCheckBox:`（对应 macOS `.pkg` 安装器插件的勾选框控件绑定逻辑）。
* **静态可提取 URL 字符串**：
  * 仅检出 Apple 证书校验相关基础设施 URL（`hxxp://crl[.]apple[.]com/root[.]crl`、`hxxps://www[.]apple[.]com/appleca/`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`、`hxxp://crl[.]apple[.]com/timestamp[.]crl`），无明文浏览器路径或外联 C2。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告链接（本篇为本地落盘恶意样本静态逆向分析档案；原始情报来源池为 `ObjectiveSee_Local`）。
* **真实下载样本**：
  * **主载荷 SHA-256**：`458a9ac086116fa011c1a7bd49ac15f386cd95e39eb6b7cd5c5125aef516c78c`
  * **原始归档包 SHA-256**：`c5d05e532d9f98cf693a7956819281556b6886fb53139495e3034e08b1f1c794`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.ChatZum_458a9ac08611_ChatZum (Okaz, Zako).zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.ChatZum_458a9ac086116fa0.bin`
  * **本地归档与解包路径**：
    * 解包主载荷：[ChatZum](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/458a9ac086116fa0/ChatZum)
    * 加密归档包（Objective-See，密码 `infect3d`）：[ChatZum (Okaz, Zako).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ChatZum%20(Okaz,%20Zako).zip)
