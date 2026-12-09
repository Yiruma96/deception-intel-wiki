# [sample] APT_HiddenLotus_UnicodePDF_49cef22b（APT32 越南定向鱼叉：Unicode 同形字符 .pℾf 伪装 PDF 扩展名与冒充苹果系统组件）

* **攻击类型**：国家级 APT 定向鱼叉投递与文件系统视觉欺骗（Unicode `U+213E` 同形字符伪造 `.pdf` 扩展名 + 第三方 Apple Developer ID 签名信任滥用 + 冒用 `com.apple.files` 系统包标识与 `LSUIElement` 后台隐身）
* **活跃时间与地区**：历史在野样本（Objective-See 样本库归档） · 面向越南目标的定向渗透行动（关联主事件档案：`[[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]]`） · 样本指标：内层 Mach-O 实体体积 162,688 字节（原始归档 `HiddenLotus.zip` 体积 605,863 字节，内含 8 项成员）
* **涉事软件与样本**：
  * **归因组织与恶意家族**：**OceanLotus（APT32）** / `HiddenLotus`
  * **伪装文件名与伪冒包标识**：
    * 伪装人事文档名：`Lê Thu Hà (HAEDC).pℾf`（其中 `ℾ` 为 Unicode `U+213E` 双线 Gamma，UTF-8 编码字节 `E2 84 BE`，视觉冒充 `.pdf` 扩展名）
    * 伪冒系统标识：`Contents/Info.plist` 将 `CFBundleIdentifier` 与 `CFBundleName` 均伪设为 `com.apple.files`，且 `CodeDirectory signing_id` 设为 `com.apple.files`
  * **代码签名证书**：第三方签名 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`（静态提取明文含证书校验端点 `hxxps://www[.]apple[.]com/appleca/0`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`）
  * **载荷形态与关键导入符号**：64 位 `x86_64` Mach-O 可执行体（魔数 `cffaedfe`，`162,688` 字节）；导入 `_CFURLGetFileSystemRepresentation`、`_dlopen`、`_popen`、`_system`；静态标识 `has_lsuielement=true`（`MASQ_HIDDEN` 后台隐身）；同包成员含 `readme.txt` 与 `Contents/Resources/configureDefault.sys`
  * **样本哈希与本地样本总库路径**：
    * 内层核心载荷 SHA-256：`49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24`
    * 原始归档包 `HiddenLotus.zip` SHA-256：`7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4`（Objective-See 样本池，密码 `infect3d` / `infected`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenLotus_49cef22b042a_HiddenLotus.zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenLotus_49cef22b042acce0.bin`
    * 本地解包实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\49cef22b042acce0\inner_extracted\49cef22b_Le╠é Thu Ha╠Ç (HAEDC)`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向鱼叉投递与 Unicode 同形扩展名视觉伪装

* **行为序列与强迫交互**：
  1. OceanLotus（APT32）针对越南语目标，通过定向邮件或即时消息投递伪装为人事文档的 macOS 应用程序包（同族参考投递链路）。
  2. 攻击者将应用包目录命名为 `Lê Thu Hà (HAEDC).pℾf`，利用非 ASCII 同形字符 `ℾ`（Unicode `U+213E`，UTF-8 字节 `E2 84 BE`，在部分编码环境下误码显示为 `Γà╛`）替代标准 ASCII 字母 `d` 构造 `.pℾf` 伪扩展名；由于非法扩展名在 Finder 中常以文档/空白图标呈现，诱导受害者误以为是普通 PDF 人事文档而双击打开。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名文案（本地样本实测文件名）】**
> * `Lê Thu Hà (HAEDC).pℾf`（越南语人名与机构缩写 + Unicode `U+213E` 同形字符伪造 `.pdf` 扩展名）

#### 阶段 2：第三方开发者签名滥用与系统组件包标识冒充

* **行为序列与强迫交互**：
  1. 与无签名木马不同，载荷使用第三方苹果开发者证书 `Developer ID Application: Daniele Wong (J6DX2J9UCA)` 签名（静态层面可检出证书主体及 Apple CA/OCSP 校验端点；证书实时吊销状态需依赖联机校验确认）。
  2. 攻击者同时在 `Contents/Info.plist` 中将 `CFBundleIdentifier` 与 `CFBundleName` 伪造为 `com.apple.files`，并将 `CodeDirectory signing_id` 设为 `com.apple.files`，借此冒充 Apple 文件系统组件身份以降低系统与用户审查警觉。
* **真实诱骗原话 / 界面文案**：

> **【伪冒系统组件标识（`Info.plist` 与代码签名实测）】**
> * `CFBundleIdentifier=com.apple.files`、`CFBundleName=com.apple.files`、`CodeDirectory signing_id=com.apple.files`

#### 阶段 3：无窗口后台隐身启动（`LSUIElement`）

* **行为序列与强迫交互**：
  1. 受害者双击伪装文档后，程序以 `LSUIElement` 属性（`has_lsuielement=true`，静态信号 `MASQ_HIDDEN`）在后台静默启动，既不显示 Dock 图标也不弹出主程序窗口，降低自身暴露面。
  2. （注：同族 OceanLotus 样本常在启动后展示掩护 PDF 文档或提示窗口，但本地解包 Mach-O 实体字节中未检出内置 PDF 文件头。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗文案（程序主体保持无 Dock 图标、无窗口的后台隐身状态）。

#### 阶段 4：路径解析、动态加载与 Shell 命令拉取二阶段载荷

* **行为序列与强迫交互**：
  1. 主可执行体调用 `_CFURLGetFileSystemRepresentation` 解析自身及同包附件（包内包含 `readme.txt` 与 `Contents/Resources/configureDefault.sys`）的真实磁盘路径。
  2. 随后调用 `_dlopen` 动态加载依赖模块，并通过 `_popen` 与 `_system` 执行系统 Shell 命令拉取下一阶段载荷并常驻后台；依据 OceanLotus/APT32 同族公开分析，后续阶段实施用户文档与凭据窃密并回传 C2。（注：本地载荷二进制内未直接保留明文 C2 域名或完整下载命令行，相关指令推测经编译期遮蔽或运行时拼接生成。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Unicode 同形字符编码与文件结构实测**：
  ```text
  内层 Mach-O SHA-256: 49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24
  文件大小与魔数:      162,688 bytes / cffaedfe (64-bit x86_64 Mach-O)
  包内诱饵名字节:      UTF-8 E2 84 BE (U+213E 'ℾ', 双线 Gamma，构成 .pℾf 伪 PDF 后缀)
  同包附带成员:        readme.txt, Contents/Resources/configureDefault.sys
  ```
* **签名滥用、系统马甲标识与核心导入符号**：
  * **证书主体与包标识冲突**：签名证书为第三方 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`，但 `Contents/Info.plist` 将 `CFBundleIdentifier`、`CFBundleName` 及 `CodeDirectory signing_id` 伪造为 `com.apple.files`。
  * **高敏导入符号**：`_CFURLGetFileSystemRepresentation`、`_dlopen`、`_popen`、`_system`。
  * **静态特征与 URL 边界**：`has_lsuielement=true`、`MASQ_HIDDEN`；静态可见明文 URL 仅限苹果证书校验/CRL/OCSP 地址（`hxxps://www[.]apple[.]com/appleca/0`、`hxxp://ocsp[.]apple[.]com/ocsp-devid01`），其余恶意逻辑在编译期被遮蔽。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；关联主事件档案见 `wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md`）。
* **真实下载样本**：
  * `HiddenLotus`（`Lê Thu Hà (HAEDC).pℾf` 内层 Mach-O）| SHA-256：`49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24` | 归档 `HiddenLotus.zip` SHA-256：`7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4` | 来源：`Objective-See 本地样本库` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenLotus_49cef22b042a_HiddenLotus.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenLotus_49cef22b042acce0.bin`
