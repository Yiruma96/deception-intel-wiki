# [sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore 仿原生安装向导 DMG 实样：1.79 MB 捆绑投毒安装器调用 Security 提权接口静默下发多款流氓载荷）

* **攻击类型**：高危权限诱导 · macOS DMG 假冒原生安装向导诱导管理员密码提权与静默捆绑分发（Adware/PUP Bundler）
* **活跃时间与地区**：macOS 历史上长期活跃且影响面最广的捆绑安装器家族之一（通过搜索引擎盗版/免费软件下载站分发；Objective-See 收录归档，具体首发时间与涉案人数原文未披露）
* **涉事软件与样本**：
  * **伪装安装器**：`installCore.dmg`（压缩包内路径 `InstallCore/installCore.dmg`，体积 `1,787,406` 字节，DMG 解压后 `4,651,008` 字节）
  * **内层 App Bundle 元数据**：`CFBundleIdentifier=com.overlaunch.leachy`、`CFBundleName=Installer`、`CFBundleExecutable=tirocinium`、版本 `104.53`、`LSUIElement=false`
  * **代码签名证书**：`Developer ID Application: Maksim Noskov (SHPB74W374)`（`signing_id=MLLRQQy`，`entitlements=[]`）
  * **恶意家族**：`InstallCore`（同类变体另见同期 `MacInstaller.dmg` `6e22a1d9`、`Xamloader.dmg` `11ae97b5`、`MacVX.dmg` `c0a0c4ca`）
  * **样本哈希**：
    * 主载荷 `installCore.dmg` SHA-256：`61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118`
    * 原始加密归档 `InstallCore.zip` SHA-256：`c7c6da4840fa79e6682b3de0701bf42bd5d7f9b41e9824b7f0d9b2452c45e984`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InstallCore_61c941280e3f_InstallCore.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InstallCore_61c941280e3f49e1.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎盗版下载站引流投递

* **行为序列与强迫交互**：
  1. 攻击者依托搜索引擎优化与盗版/免费软件下载站分发打包后的 `installCore.dmg`（1.79 MB），以常见应用安装器名义诱使 macOS 用户下载镜像。
  2. 镜像内部携带个人开发者证书 `Developer ID Application: Maksim Noskov (SHPB74W374)` 的签名（`signing_id=MLLRQQy`），用于降低 Gatekeeper 拦截概率并提升用户对安装器合法性的信任。
* **真实诱骗原话 / 界面文案**：原文未披露下载落地页具体文案。

#### 阶段 2：DMG 挂载与 Gatekeeper 绕过引导

* **行为序列与强迫交互**：
  1. 用户双击挂载 `installCore.dmg`，DMG 挂载窗口配置了自定义背景图（`has_bg_image=true`），内含伪装为系统原生安装器的应用 `Installer`（`CFBundleName=Installer`，可执行体 `tirocinium`，无内嵌安装脚本 `scripts=[]`）。
  2. 围绕同类未公证或被系统拦截的 DMG 投毒流程，攻击链常在挂载窗或下载页附带“右键 → 打开”或“系统设置 → 隐私与安全性 → 仍要打开”的图文步骤，引导用户主动绕过 macOS `"Not Opened"` 默认告警。
* **真实诱骗原话 / 界面文案**：原文及本地静态解包未直接提取到本样本背景图文字（下附同类 DMG 两步绕过指引、macOS Gatekeeper 默认拦截框及「隐私与安全性 → 仍要打开」界面参照）。

![阶段 2 实景（同行为序列 DMG 引导界面参照）：Huntress 披露的 WormGPT DMG 挂载窗口两步绕过指引（STEP 1 左键双击；STEP 2 遇“Not opened”报错时前往系统设置隐私与安全性点击“Open Anyway”）](../../assets/samples/macos/ref_lab_huntress_dmg_open_anyway_guide.png)

![阶段 2 实景（macOS 官方拦截界面参照）：Gatekeeper 默认阻断提示弹窗“Example App Not Opened”，提示 Apple 无法验证该应用是否包含恶意软件](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景（macOS 官方放行界面参照）：系统设置「隐私与安全性」面板中的“Example App was blocked to protect your Mac.”提示与「Open Anyway」按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：仿原生分步安装向导与管理员授权提权

* **行为序列与强迫交互**：
  1. 用户启动名为 `Installer` 的应用后，界面通过 Objective-C 视图控制器 `ICInstallerViewController` 与分步模型 `ICInstallationStep` 呈现仿冒 macOS 原生 `Installer.app` 的多步安装向导（含进度展示、EULA 等常规安装流程外观）。
  2. 安装流程诱导用户同意协议并点击继续安装，随后内层第二个 Mach-O 调用 Apple `Security.framework` 的 `_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges` API 触发系统级管理员密码授权框。
  3. 用户本意仅为安装单一目标软件而输入一次管理员密码，安装器随即复用该次特权“一票多用”，越权执行后台特权操作。
  4. 静态边界说明：向导界面逐字文案封装于 nib/本地化资源文件，未在二进制明文字符串中直接提取；本地解包静态 URL 仅见 XML 命名空间 `hxxp://purl[.]org/dc/elements/1[.]1/` 与 `hxxp://www[.]iec[.]ch`。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节未披露本样本安装向导逐字文案（仅静态证实 `CFBundleName="Installer"` 与分步向导类名）。

#### 阶段 4：加密配置拉取与静默捆绑下发

* **行为序列与强迫交互**：
  1. 获得管理员权限后，样本结合 `ICJavaScriptInstaller`（联动 WebKit 运行 JS 安装逻辑）、`ICEncryptedFileURLProtocol`（加密协议处理/配置读取）以及 `NSTask`、`NSAlert`、`NSWorkspace` 等系统接口推进安装收尾动作。
  2. 据 InstallCore 家族公开披露的典型安装后行为，其在用户授权后静默捆绑下发多款未披露的流氓载荷、广告木马、浏览器劫持扩展与配置描述文件并写入持久化启动项。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 与签名实证（纠正早期“无签名”误记）**：
  * `installCore.dmg` 实测 `1,787,406` 字节，解包后展开为 `4,651,008` 字节，包含 2 个 Mach-O 二进制，`dmg.has_bg_image = true`，`dmg.scripts = []`。
  * `Info.plist`：`CFBundleIdentifier = com.overlaunch.leachy`、`CFBundleName = Installer`、`CFBundleExecutable = tirocinium`、版本号 `104.53`、`LSUIElement = false`。
  * 签名链实证为有效第三方个人开发者证书：`Developer ID Application: Maksim Noskov (SHPB74W374)`，`signing_id = MLLRQQy`，`entitlements = []`。
* **核心 Objective-C 类与提权 API 符号**：
  * 管理员提权 API（第 2 个内层 Mach-O 导出/导入实证）：`_AuthorizationCreate`、`_AuthorizationExecuteWithPrivileges`（来自 `Security.framework`）。
  * Objective-C 类与系统交互框架：
    * `ICInstallerViewController`、`ICInstallationStep`（分步 GUI 安装向导控制）
    * `ICJavaScriptInstaller`、`ICEncryptedFileURLProtocol`（JS 安装脚本引擎与加密 URL 协议封装）
    * `_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace`
* **静态边界声明**：
  * 安装向导具体按钮/EULA 逐字文本存于 nib 或本地化资源中；静态字符串提取出的外部 URL 仅包含 `hxxp://purl[.]org/dc/elements/1[.]1/` 与 `hxxp://www[.]iec[.]ch` 两个 XML 命名空间，具体远程推广载荷列表需动态抓包验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于 Objective-See 样本元数据与本地静态解包逆向重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118`
  * 归档包 SHA-256：`c7c6da4840fa79e6682b3de0701bf42bd5d7f9b41e9824b7f0d9b2452c45e984`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InstallCore_61c941280e3f_InstallCore.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InstallCore_61c941280e3f49e1.dmg`
  * 本地工作区实样与加密归档（Objective-See，密码 `infect3d`）：
    * [installCore.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/61c941280e3f49e1/installCore.dmg)
    * [InstallCore.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/InstallCore.zip)
