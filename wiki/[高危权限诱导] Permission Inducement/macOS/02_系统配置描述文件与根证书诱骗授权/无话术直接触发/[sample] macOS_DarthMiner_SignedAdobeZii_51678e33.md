# [sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner 盗版激活器 Adobe Zii.app 有效签名隐身投放 Empyre 后门与挖矿模块）

* **攻击类型**：高危权限诱导 · 盗版设计软件激活器诱饵 + 有效第三方 Developer ID 签名绕过与 `LSUIElement` 无窗口后台驻留拉取二阶段载荷
* **活跃时间与地区**：原文未披露具体活跃起止时间、地区分布及定量感染规模（Objective-See 收录样本，同族分析参考 Malwarebytes 对 `OSX.DarthMiner` 的公开披露）
* **涉事软件与样本**：
  * **伪装应用**：`Adobe Zii.app`（盗版 Adobe 套件激活器，主二进制路径 `DarthMiner/Adobe Zii.app/Contents/MacOS/Application Stub`）
  * **Bundle ID / 签名标识**：`com.apple.automator.Adobe Zii`（冒充 Apple Automator 系统命名空间）
  * **开发者签名证书**：有效第三方个人证书 `Developer ID Application: Fatih Eroglu (3977268L2F)`（完整签名链：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Fatih Eroglu (3977268L2F)`）
  * **恶意家族**：`OSX.DarthMiner`
  * **隐身配置**：`LSUIElement=True`（隐藏 Dock 图标与主窗口）
  * **二阶段 C2 / 载荷地址**（原档案及同族分析记录）：`ptpb[.]pw/jj9a`（经 `osascript` 拉取 Empyre Python 后门、XMRig 挖矿模块及流氓代理/根证书）
  * **SHA-256 哈希**：
    * 主载荷（`Application Stub`）：`51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb`
    * 原始加密归档包（`DarthMiner.zip`）：`f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.DarthMiner_51678e33f687_DarthMiner.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.DarthMiner_51678e33f687bea9.bin`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/51678e33f687bea9/Application_Stub`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版激活器诱饵分发与有效签名绕过

* **行为序列与强迫交互**：
  1. 攻击者瞄准设计人员高频搜索的盗版 Adobe 激活工具需求，通过网盘或社群渠道分发伪装的 `Adobe Zii` 激活补丁（归档为 `DarthMiner.zip`，内部结构为标准 macOS Automator `.app` 捆绑包）。
  2. 主执行文件 `Application Stub`（`79,856` 字节）持有经 Apple CA 签发的真实个人开发者证书 `Developer ID Application: Fatih Eroglu (3977268L2F)`，同时将签名标识与 Bundle ID 设为 `com.apple.automator.Adobe Zii`，使其得以顺利通过 Gatekeeper 校验并利用 `com.apple.automator.*` 命名空间降低用户防备。
* **真实诱骗原话 / 界面文案**：本地二进制内未嵌入文字诱骗话术，欺骗载体主要为 `Adobe Zii` 应用名称及合法开发者签名包装。

#### 阶段 2：`LSUIElement` 隐身运行与错误弹窗掩护

* **行为序列与强迫交互**：
  1. 用户双击运行 `Adobe Zii.app` 后，由于 `Info.plist` 设置了 `LSUIElement=True`，应用不在 Dock 栏出现，也不展示正常激活器主界面，转入后台隐身执行。
  2. 符号表实测导入 `_OBJC_CLASS_$_NSAlert` 与 `alertWithError:`、`runModal` 方法；同族样本在后台拉取载荷期间，至多弹出一条 Automator 错误对话框充当障眼法，让用户误以为激活器运行异常或兼容报错而放松警惕。
* **真实诱骗原话 / 界面文案**：本地实样静态字符串未包含具体的报错弹窗文本，原档案亦未记录该单包报错框的逐字原文。

#### 阶段 3：高仿系统命名授权与 Automator 工作流执行

* **行为序列与强迫交互**：
  1. 恶意应用桩调用 `NSWorkspace` 与 Automator 运行链（`runWorkflowAtPath:withInput:error:`、`runWorkflowWithInput:error:`、`launchApplicationAtURL:options:configuration:error:`），执行包内独立工作流资源中的脚本逻辑。
  2. 结合高仿 `com.apple.*` 前缀的应用标识，当后续脚本请求系统权限、安装根证书或修改系统配置时，容易诱导用户误以为是系统组件请求而输入管理员密码或授予辅助功能控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同序列真实界面参照）：高仿 `com.apple.*` 系统服务名弹出管理员密码授权框（`com.apple.audio.driver2 wants to make changes. Enter your password to allow this.`）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列真实界面参照）：macOS「Security & Privacy → Privacy → Accessibility」列表中勾选允许高仿系统组件控制电脑](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：剪贴板站拉取二阶段载荷、根证书植入与持久化

* **行为序列与强迫交互**：
  1. 依据原档案及 Malwarebytes 对 `OSX.DarthMiner` 家族的公开分析，外层 Automator 工作流通过 `osascript` 与 shell 管道从远程文本分享站 `ptpb[.]pw/jj9a` 动态拉取二阶段脚本执行。
  2. 二阶段脚本在本地植入恶意代理设置与流氓根证书（用于中间人劫持流量），并下载运行 Empyre Python 后门及 XMRig 挖矿模块。
  3. 通过写入 `LaunchAgent` 建立开机持久化，潜伏后在后台持续窃取信息并消耗算力挖矿（注：由于恶意工作流脚本位于 `Application Stub` 二进制外部资源目录，本地单文件二进制字节未直接检出 `ptpb[.]pw` 与 `osascript` 字符串）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与完整证书链实测**：
  * 本地解包文件 `Application_Stub` 体积 `79,856` 字节，magic 为 `cffaedfe07000001`（64 位 `x86_64` Mach-O 可执行体）。
  * 签名实测 `signed = true`，`signing_id = com.apple.automator.Adobe Zii`，签名链经 Apple CA 逐级校验：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Fatih Eroglu (3977268L2F)`。
* **Objective-C 类与方法实证**：
  * 导入类：`_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSWorkspace`。
  * Automator 工作流与启动方法：`runWorkflowAtPath:withInput:error:`、`runWorkflowWithInput:error:`、`loadWorkflowAtPath:error:`、`launchApplicationAtURL:options:configuration:error:`、`alertWithError:`、`runModal`。
* **不透明解耦打包对抗与静态边界**：
  * 攻击者采用标准 macOS Automator `Application Stub` 作为合法签名的外层躯壳，二进制本体仅含证书链校验证书 URL（`hxxp://crl[.]apple[.]com/root[.]crl`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`、`hxxp://www[.]apple[.]com/appleca`）及 plist DTD 字符串，将核心 `osascript` 下载命令剥离至外部 `.workflow` 资源文件中。
  * 因此，对单 `Application Stub` 二进制的静态扫描无法直接命中 `osascript` 或 `ptpb[.]pw/jj9a` 明文字符串，需结合外层 `.app` 捆绑包中的 workflow 资源或运行时进程树进行完整还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（相关家族行为参考 Objective-See 样本库与 Malwarebytes 对 `OSX.DarthMiner` 的公开分析）。
* **真实下载样本**：
  * **样本池来源**：Objective-See macOS Malware Collection（`DarthMiner.zip`，归档密码 `infect3d`）
  * **主载荷 SHA-256**：`51678e33f687bea9f4930599c5483a1b0dba74dc9511a740855a20abe07bcfdb`
  * **归档包 SHA-256**：`f07c4344eb9dbec22c4ae3c571062628dec4afc45e654ca4002ac9feaa1662fd`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.DarthMiner_51678e33f687_DarthMiner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.DarthMiner_51678e33f687bea9.bin`
