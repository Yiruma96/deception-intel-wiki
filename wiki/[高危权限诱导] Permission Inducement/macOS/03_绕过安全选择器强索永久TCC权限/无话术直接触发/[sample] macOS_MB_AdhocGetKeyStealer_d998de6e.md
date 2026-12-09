# [sample] macOS_MB_AdhocGetKeyStealer_d998de6e（36 KB 临时签名 macOS 键盘监听与凭据提取组件 `getkey` 实样）

* **攻击类型**：高危权限诱导 · 轻量化临时签名独立窃密模块（IOKit `IOHIDManager` 全局键盘输入监听 + 特定权限越权读取 + Shell 执行通道）
* **活跃时间与地区**：MalwareBazaar 公开收录样本（档案核验日期 2026-12-07） · macOS 平台 · 原文未披露具体受害人数量、地区分布与涉案金额
* **涉事软件与样本**：独立 64 位 Mach-O 可执行文件（`36,080` 字节，魔数 `cffaedfe07000001`，`x86_64` 架构，19 条 load command，110 个符号，无独立 `.app` 捆绑包与 `Info.plist`）；Ad-Hoc 临时签名标识 `CodeDirectory signing_id = getkey-5555494427632fc7d5433f05a064202a607edcbd`（`adhoc=true`，无开发者证书链 `certs=[]`）；高敏 Entitlements 声明包含 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only` 与 `com.apple.security.temporary-exception.mach-lookup.global-name`；归类家族 `macOS-GetKeyTool`；主载荷 SHA-256 `d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936`；原始归档 SHA-256 `35bfe4033be5eecf975467fa59f8bb0bd3a760b065d39d8c248f358e599e5294`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-GetKeyTool_d998de6e4063_d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-GetKeyTool_d998de6e40637188.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被感染宿主或分阶段链路投递独立 `getkey` 模块

* **行为序列与强迫交互**：
  1. `getkey` 并非独立的完整图形界面安装器，而是一个体积仅 `36,080` 字节的裸 Mach-O 子模块，无 `.app` 外壳、无 `Info.plist`、无 Objective-C 窗口类。
  2. 按照 macOS 同族窃密套件（如 TrendMicro 披露的 `KeySteal` 等被感染免费应用载荷投递模式），攻击者通常将被感染的免费实用工具、开发辅助工具或命令行下载步骤作为外层宿主，在用户双击打开宿主应用或执行终端命令后释放并拉起该子二进制。
* **真实诱骗原话 / 界面文案**：静态二进制本身不含任何弹窗或页面文本，外层宿主具体诱骗文案随投递载体而异。

![阶段 1 实景（同行为序列参照截图）：攻击者利用伪装终端安装命令或研发工具引导步骤诱导受害者运行底层可执行载荷的界面参考](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：Ad-Hoc 临时签名与异常 Entitlements 权限配置

* **行为序列与强迫交互**：
  1. 该二进制携有 `CodeDirectory` 临时签名 `getkey-5555494427632fc7d5433f05a064202a607edcbd`（UUID 后缀符合 Xcode 命令行快速临时编译签名特征，`adhoc=true`、`certs=[]`），不暴露任何真实开发者证书信息。
  2. 二进制同时嵌入三项高敏沙箱例外/调试权限声明：`com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`（绝对路径只读例外）与 `com.apple.security.temporary-exception.mach-lookup.global-name`（全局 Mach 服务查找例外），用于降低跨进程与文件读取阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导或借宿主放行「输入监听（Input Monitoring）」权限

* **行为序列与强迫交互**：
  1. 二进制导入 `IOKit`、`Carbon` 与 `CoreFoundation` 框架，调用 `_IOHIDManagerCreate` 初始化 HID 设备管理器，通过 `_IOHIDManagerSetDeviceMatching` 精准匹配键盘输入设备。
  2. 在现代 macOS TCC 机制下，跨进程全局捕获其他应用键盘输入需要用户授予「隐私与安全性 → 输入监听（Input Monitoring）」权限；恶意套件依赖外层宿主功能掩护或诱导用户在系统设置中开启输入监听开关。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为机制）】**
> * 静默二进制内部不含弹窗文本（`high_value_strings` 为空）；按 `KeySteal` 同族机制，外层免费应用以正常工具功能为掩护，诱导用户放行「输入监听」权限或在无感知状态下运行，避免触发明显的假密码弹窗痕迹。

![阶段 3 实景（同行为序列参照截图）：macOS「隐私与安全性 → 输入监听（Input Monitoring）」系统设置页面示例，引导用户开启开关以允许应用在后台监听其他应用的键盘输入](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：全局击键采集与 Shell 命令通道执行

* **行为序列与强迫交互**：
  1. 一旦启动监控，`getkey` 通过 `_IOHIDManagerRegisterInputValueCallback` 注册全局输入值回调函数，并调用 `_IOHIDManagerScheduleWithRunLoop` 将监听调度进系统 RunLoop，从而在后台持续捕获所有前台窗口的键盘击键与口令输入。
  2. 二进制同时导入 `_popen` 函数，为父进程或自身提供底层 shell 命令执行通道，配合同族窃密组件进一步采集本地钥匙串/凭据数据并向外回传（注：具体 shell 命令与外传 C2 URL 未在 `getkey` 静态字节明文中出现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 实体与签名特征**：
  * 文件格式：64 位 Mach-O（魔数 `cffaedfe07000001`，`x86_64` 架构，19 条 load command，110 个符号），体积 `36,080` 字节，无 `.app` Bundle 结构。
  * CodeDirectory 签名：`signing_id = getkey-5555494427632fc7d5433f05a064202a607edcbd`，`adhoc = true`，`certs = []`。
  * 嵌入 Entitlements：
    ```xml
    <key>com.apple.security.get-task-allow</key><true/>
    <key>com.apple.security.temporary-exception.files.absolute-path.read-only</key>
    <key>com.apple.security.temporary-exception.mach-lookup.global-name</key>
    ```
* **核心导入 API 与链接框架**：
  ```text
  链接框架：IOKit / Carbon / CoreFoundation

  IOKit 全局 HID 键盘监听调用链：
  - _IOHIDManagerCreate
  - _IOHIDManagerSetDeviceMatching
  - _IOHIDManagerRegisterInputValueCallback
  - _IOHIDManagerScheduleWithRunLoop

  命令执行通道：
  - _popen
  ```
* **静态与动态分析边界**：本 36,080 字节裸 Mach-O 仅含一条 Apple plist DTD 样板串（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`），无 ObjC 界面类、无 `osascript`/`NSAlert` 字符串，且 `urls` 与可读行为提示串均为空。`IOHIDManager` 全局键盘监听符号链、`_popen` 导入、Ad-Hoc `getkey-*` 签名 ID 及三项 Entitlements 均由二进制符号表与加载命令实测证实；具体外层宿主伪装形态、弹窗与凭据外传链路系结合 `KeySteal` 同族公开研究报告说明，须由父进程或动态沙箱执行进一步还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pilfered Keys: Free App Infected by Malware Steals Keychain Data（TrendMicro 同族参考分析）](https://www.trendmicro.com/en_us/research/22/k/pilfered-keys-free-app-infected-by-malware-steals-keychain-data.html)
* **真实下载样本**：
  * 样本池：MalwareBazaar 公开恶意软件样本归档（`d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936.zip`）
  * 完整 SHA-256（`.macho` 主载荷）：`d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936`
  * 原始归档 SHA-256：`35bfe4033be5eecf975467fa59f8bb0bd3a760b065d39d8c248f358e599e5294`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-GetKeyTool_d998de6e4063_d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-GetKeyTool_d998de6e40637188.macho`
    * 本地解包实体路径：[d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d998de6e40637188/d998de6e40637188ccbb8ab4a27a1e76f392cb23df5a6a242ab9df8ee4ab3936.macho)
