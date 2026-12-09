# [sample] LightSpy APT iOS 远程命令执行插件 ShellCommand.framework.zip（内嵌双套 Unix 工具集与苹果分发签名实样）

* **攻击类型**：APT 模块化间谍插件（后渗透阶段按需投递的 iOS 远程 Shell 执行 `.framework` 插件，内置两套编译好的 Unix 命令行工具）
* **活跃时间与地区**：2025-02-18（MalwareBazaar 捕获登记日期，与 `PushMessage.framework.zip` 同日入库） · 归属 `LightSpy` APT 模块化移动监控行动（本单包归档样本未披露具体受害地区、感染规模与目标群体）
* **涉事软件与样本**：核心插件压缩包 `ShellCommand.framework.zip`（1,297,070 字节，SHA-256：`59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa`，标注归档校验 `cd6d5cb3240111739bdfe7995863fbbc7ca6b0200920bdaaaac9f71f500ad251`）；内部共 30 个成员，含 `ShellCommand` 主 Mach-O、`Info.plist`（Bundle ID：`xxxxxx.ShellCommand`，平台 `iPhoneOS`、`arm64`、`MinimumOSVersion 11.0`）以及 `bin/12`、`bin/13` 两套 Unix 工具（`cat`、`touch`、`chgrp`、`uname`、`kill`、`ps`、`mkdir`、`mv`、`ls`、`cp`、`chown`、`chmod`、`rm`）；`bin/13/ps` 内嵌证书签名：`iPhone Distribution: jiu de (DQF6PC5T2P)`；MalwareBazaar 标签：`iOS`、`LightSpy`、`zip`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_59d1a108b96a_59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_59d1a108b96ac3f2.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置失陷后的模块化后渗透下发

* **行为序列与强迫交互**：
  1. 在 `LightSpy` 间谍框架的模块化架构下，目标 iOS 设备在经历前置漏洞利用（如 WebKit 水坑链）或主控模块（`light.framework`）植入后，按指令按需拉取功能插件包。
  2. `ShellCommand.framework.zip`（1,297,070 字节）即属于后渗透阶段用于补充远程命令行控制能力的独立 `.framework` 插件，本身不面向受害者展示 UI 界面或交互式诱导弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：苹果分发证书签名与跨 iOS 版本双套工具部署

* **行为序列与强迫交互**：
  1. 压缩包解包后共包含 30 个成员，除 `ShellCommand` 主框架二进制外，还按 `bin/12` 与 `bin/13` 两个子目录分别打包了适配不同 iOS 系统版本的完整 Unix 基础命令行工具集（涵盖进程查看、文件读写与权限变更）。
  2. 静态提取显示 `bin/13/ps`（85,648 字节 Mach-O）内嵌完整 Apple 证书链及 `iPhone Distribution: jiu de (DQF6PC5T2P)` 企业/分发签名，以合法签名绕过 iOS 沙箱或系统对未签名可执行工具的加载限制；`bin/12/kill`（93,952 字节 Mach-O）亦带有 `get-task-allow` 与 `keychain-access-groups` 权限键。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程命令执行与持久化环境操作支持

* **行为序列与强迫交互**：
  1. 依托随包下发的独立 `ls`、`ps`、`kill`、`cat`、`cp`、`mv`、`rm`、`mkdir`、`touch`、`chmod`、`chown`、`chgrp`、`uname` 二进制工具，即使在受限或缺少标准 Shell 实用程序的 iOS 越狱/漏洞利用环境中，主控模块也可直接调用对应版本目录（`bin/12` 或 `bin/13`）的工具完成系统版本探测、进程查杀、文件操作与权限修改。
  2. 注：本地静态提取显示主框架及捆绑工具内未以明文形式保留 C2 地址或交互式控制命令协议，完整远控交互逻辑需结合 `light.framework` 主调度器及运行期动态分析进一步观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Info.plist` 与内部捆绑工具静态取证（`ShellCommand.framework.zip`，1,297,070 字节）**：
  * `Info.plist` 采用占位符式 Bundle ID `xxxxxx.ShellCommand`，与同日捕获的 `PushMessage.framework.zip` 共有完全一致的编译环境字段（`iphoneos14.3`、`DTXcode 1230`、`BuildMachineOSBuild 19H15`、`MinimumOSVersion 11.0`）：

```text
CFBundleIdentifier          : xxxxxx.ShellCommand
CFBundleExecutable          : ShellCommand
CFBundlePackageType         : FMWK
CFBundleSupportedPlatforms  : ['iPhoneOS']
DTPlatformName              : iphoneos
DTSDKName                   : iphoneos14.3
DTXcode                     : 1230 (12C33)
BuildMachineOSBuild         : 19H15
MinimumOSVersion            : 11.0
UIRequiredDeviceCapabilities: ['arm64']
```

* **跨版本 Unix 工具集与签名特征**：
  * 归档内 `bin/12` 与 `bin/13` 各自包含一套独立编译的 Mach-O（magic `cffaedfe`）工具集，涵盖 `cat`、`chgrp`、`chmod`、`chown`、`cp`、`kill`、`ls`、`mkdir`、`mv`、`ps`、`rm`、`touch`、`uname` 等 13 项基础命令。
  * 其中 `bin/13/ps`（85,648 字节）实测携带 `Apple` 证书链与 `iPhone Distribution: jiu de (DQF6PC5T2P)` 签名；`bin/12/kill`（93,952 字节）保留 GNU GPL 许可文本链接（`https://gnu.org/licenses/gpl.html`、`https://translationproject.org/team/`）并带有 `get-task-allow` 与 `keychain-access-groups` 键。

* **静态对抗特征**：
  * **双军规实用工具自带（Bring-Your-Own-Utilities）**：不依赖宿主系统默认 PATH 环境变量是否完整，直接随 `.framework` 携带按 iOS 12/13 分目录适配的全套 GNU Coreutils / BSD 工具集，保障后渗透命令在异构或精简 iOS 环境下稳定执行。
  * **分发证书签名 + 通用开源许可字符串稀释**：子工具嵌入正常苹果分发证书签名（`DQF6PC5T2P`）且文本段仅见常规 GNU 开源协议 URL，缺乏传统恶意字符串特征，仅凭单文件静态字符串扫描难以将其与常规开发者测试包区分。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 情报归档与本地解包静态取证整理，关联父级事件档案：`[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md`）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa/`
  * 完整 SHA-256：`59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_59d1a108b96a_59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_59d1a108b96ac3f2.zip`
  * 语料库离线归档路径：[59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/59d1a108b96ac3f2/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip)
