# [sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜 Lazarus 组织 OSX.Yort 伪装 Flash Player 与点号隐藏二进制窃密实样）

* **攻击类型**：高危权限诱导（APT 鱼叉式与假插件投毒） · 伪装 Adobe Flash Player 安装器诱导授予屏幕录制权限 + 点号隐藏二进制（`.Flash Player`）+ 钥匙串/剪贴板窃密
* **活跃时间与地区**：朝鲜 Lazarus 组织关联活动（Objective-See 公开恶意软件归档样本，档案核验日期 2026-12-07） · 主要针对加密货币从业者及定向 macOS 目标 · 原文未披露具体感染数量与涉案金额
* **涉事软件与样本**：伪装品牌与载体 `Adobe Flash Player` / `Album.app`（归档内完整路径 `Yort/B/Album.app/Contents/MacOS/.Flash Player`，利用前导点号 `.` 隐藏真实可执行文件名）；`CodeDirectory signing_id` 为 `com.macromedia.Flash Player.app`（`signed=true`、`adhoc=false`、`entitlements=[]`），归档记录携有有效 Apple 个人开发者证书 `Mac Developer: Oleg Krasilnikov (9272GLLGN6)`（注：解包单文件本地静态证书字段为空，需结合完整应用包签名验证）；恶意家族 `Lazarus-Yort`（`OSX.Yort`）；2 架构 Universal Fat Objective-C Mach-O（魔数 `cafebabe00000002`，体积 `33,770,784` 字节）；二进制静态引用 `hxxp://fpdownload2[.]macromedia[.]com/get/` 与 `hxxps://fpdownload[.]macromedia[.]com/get/`；主载荷 SHA-256 `e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9`；原始归档 `Yort.zip` SHA-256 `eaceab72b708a5532c70616131f5f60158123fa51168b28fa6a6d56c1ad1e3c3`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lazarus-Yort_e472ffb6fb34_Yort.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Lazarus-Yort_e472ffb6fb34a608.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒 Flash 更新/看盘应用投递与品牌签名掩护

* **行为序列与强迫交互**：
  1. 攻击者面向加密货币交易员或特定目标人群投递伪装为 **Adobe Flash Player** 更新程序或相册/看盘应用（`Album.app`）的恶意软件。
  2. 恶意主程序 `CodeDirectory` 签名标识设置为 `com.macromedia.Flash Player.app`（归档元数据记录曾使用已签发的 Apple 开发者证书 `Mac Developer: Oleg Krasilnikov (9272GLLGN6)` 签署），用以降低 Gatekeeper 与用户戒备；同时可执行文件在 `Album.app/Contents/MacOS/` 目录下命名为 `.Flash Player`，利用 macOS Finder 默认隐藏点号开头文件的特性规避人工排查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为机制）】**
> * 逐字安装界面长文案未在静态明文中解出；依据 Lazarus 假冒 Flash Player 投递模式，页面或原生安装器窗口以「缺少安全更新或视频插件无法使用」为由，提供「Install / Update Flash Player」交互引导用户下载并运行安装包。

![阶段 1 实景（同行为序列参照截图）：网页弹出伪造 Adobe Flash Player 过期安全更新提示窗与底部 REQUIRED 下载横幅的诱导样式参考](../../../../assets/samples/macos/ref_lab_objsee_flash_dmg_lure.png)

#### 阶段 2：安装器交互与底层环境指纹收集

* **行为序列与强迫交互**：
  1. 受害者运行该 33.8 MB Universal Fat 应用包后，AppKit 原生应用界面维持安装或正常功能交互掩护。
  2. 后台通过导入的 `_sysctl` 与 `_sysctlbyname` 接口采集宿主 macOS 硬件与系统环境指纹，并借助 `_OBJC_CLASS_$_NSTask`、`_system`、`_OBJC_CLASS_$_NSWorkspace`、`_LSOpenApplication` 及 `_LSOpenFromURLSpec` 执行系统命令与拉起外部流程（静态包含 Adobe 官方 Flash 下载域名 `fpdownload2.macromedia.com/get/` 与 `fpdownload.macromedia.com/get/` 引用以充当伪装跳转或诱饵）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：引导开启屏幕录制与辅助功能授权

* **行为序列与强迫交互**：
  1. 静态字符串表可检索到 `accessibility` / `Accessibility` 字样。
  2. 在应用运行过程中，恶意套件结合 `OSX.Yort` 同族窃密逻辑，通过跳转系统隐私设置或应用权限引导，诱导用户授予永久「屏幕录制（Screen Recording）」与「辅助功能（Accessibility）」权限（具体弹窗触发时机与逐字提示语未以明文存于 Mach-O 静态串中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导授权的逐字 UI 文案。

![阶段 3 实景（同行为序列参照截图）：macOS 应用引导用户前往系统设置开启 Screen Recording（屏幕录制）及 Accessibility（辅助功能）权限的界面示例](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 4：钥匙串提取、剪贴板读取与间谍外传

* **行为序列与强迫交互**：
  1. 恶意程序链接系统 `/System/Library/Frameworks/Security.framework/Versions/A/Security`，并显式导入 `_SecKeychainCopyDefault`、`_SecKeychainCopyDomainDefault` 与 `_SecKeychainSetPreferenceDomain` 接口，用于访问和提取 macOS 默认钥匙串凭据。
  2. 同时导入 `_OBJC_CLASS_$_NSPasteboard` 持续读取系统剪贴板内容（针对加密货币钱包地址、助记词或复制口令），并结合同族动态行为实施屏幕截取与加密钱包资产窃取后回传控制端（真实 C2 域名未以明文存储在解包 Mach-O 静态字符串中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与伪装属性**：
  * 文件格式：2 架构 Universal Fat Objective-C Mach-O（魔数 `cafebabe00000002`），体积 `33,770,784` 字节。
  * 签名与隐藏命名：归档内位于 `Album.app/Contents/MacOS/.Flash Player`（前导点号隐藏）；`CodeDirectory signing_id` 为 `com.macromedia.Flash Player.app`（`signed=true`、`adhoc=false`、`entitlements=[]`）；归档资料记录关联开发者身份 `Mac Developer: Oleg Krasilnikov (9272GLLGN6)`（本地解包单文件未嵌入证书数组）。
* **关键导入符号与框架引用**：
  ```text
  链接框架路径：
  /System/Library/Frameworks/Security.framework/Versions/A/Security

  钥匙串与剪贴板接口：
  - _SecKeychainCopyDefault
  - _SecKeychainCopyDomainDefault
  - _SecKeychainSetPreferenceDomain
  - _OBJC_CLASS_$_NSPasteboard

  进程执行、应用启动与环境探测：
  - _OBJC_CLASS_$_NSTask
  - _OBJC_CLASS_$_NSWorkspace
  - _system
  - _LSOpenApplication
  - _LSOpenFromURLSpec
  - _sysctl / _sysctlbyname
  ```
* **高价值静态字符串与 URL**：`"accessibility"` / `"Accessibility"`、`hxxp://fpdownload2[.]macromedia[.]com/get/`、`hxxps://fpdownload[.]macromedia[.]com/get/`。
* **静态与动态分析边界**：`33,770,784` 字节 2 架构 Universal Fat 结构、`com.macromedia.Flash Player.app` 签名标识、钥匙串/剪贴板/命令执行导入符号以及 Adobe 升级域名引用均在 Mach-O 符号表与加载命令中实测证实；`Mac Developer: Oleg Krasilnikov (9272GLLGN6)` 证书链需在完整 `.app` 捆绑包上下文中通过 `codesign` 核验（解包单文件未提取到证书字节），而屏幕录制具体触发时机、完整诱骗界面长文案及真实 C2 回传地址属于 `Lazarus-Yort` 同族动态行为范畴，未直接暴露于静态明文串中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样静态逆向分析档案，未附外部独立网页报道链接（原始样本源自 Objective-See 公开恶意软件样本归档库）。
* **真实下载样本**：
  * 样本池：Objective-See 公开恶意软件归档（`Yort.zip`）
  * 完整 SHA-256（`.Flash Player` / `Flash_Player` 主载荷）：`e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9`
  * 原始归档 SHA-256（`Yort.zip`）：`eaceab72b708a5532c70616131f5f60158123fa51168b28fa6a6d56c1ad1e3c3`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lazarus-Yort_e472ffb6fb34_Yort.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Lazarus-Yort_e472ffb6fb34a608.bin`
    * 本地解包实体路径：[Flash_Player](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e472ffb6fb34a608/Flash_Player)
