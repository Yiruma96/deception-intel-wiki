# [事件] MetaStealer 伪装客户资料与商业软件的 macOS 定向窃密事件

* **攻击类型**：定向商务社会工程投递 / 伪装文档与应用图标的恶意 `.dmg` 镜像诱导执行（macOS 端窃密木马；注：SentinelOne 报告明确注记另有同名但无关联的 Windows MetaStealer 家族，原文未涉及 Windows ClickFix 链路）
* **活跃时间与地区**：2023 年 3 月起早期样本现身 VirusTotal，2023 年夏季样本数量攀升，截至 2023 年 8 月 27 日仍有新样本上传；Apple 于 2023 年 9 月 4 日所在周发布 XProtect v2170 更新，SentinelOne 于 2024 年 1 月 11 日公开完整分析 · 面向 macOS 企业与创意设计等商务用户定向投放 · 原文披露 14 个投放器（Dropper）样本与 55 个 Intel x86_64 Mach-O 二进制样本，部分 2023 年 6–7 月样本在 XProtect v2170 更新后仍未检出
* **涉事软件与样本**：
  * **恶意家族**：`MetaStealer`（采用 Go 语言编写并经高度混淆的 macOS 窃密木马）
  * **伪装载体与诱饵文件名**：
    * 商务合同/项目需求简报类：`AdobeOfficialBriefDescription.dmg`（SHA-1：`00b92534af61a61923210bfc688c1b2a4fecb1bb`）、`Advertising terms of reference (MacOS presentation).dmg`（SHA-1：`14da5241119bf64d9a7ffc2710b3607817c8df2f`）、`AnimatedPoster.dmg`（SHA-1：`c2cd344fbcd2d356ab8231d4c0a994df20760e3e`）、`Brief_Presentation-Task_Overview-(SOW)-PlayersClub.dmg`、`Conract for paymen & confidentiality agreement Lucasprod.dmg`（SHA-1：`dec16514cd256613128b93d340467117faca1534`，VirusTotal 关联 SHA-256：`38c907b0d7866bd73308535847f84b491a1adc39ab7cf0e06f3d535f0388560c`）、`OfficialBriefDescription.app.zip`（SHA-1：`345d6077bfb9c55e3d89b32c16e409c508626986`）、`P7yersOfficialBriefDescription 1.0.dmg`（SHA-1：`35bfdb4ad20908ac85d00dcd7389a820f460db51`）、`PDF.app.zip`（SHA-1：`aa40f3f71039096830f2931ac5df2724b2c628ab`）、`YoungClass brief presentation Mac 20OS.zip`（SHA-1：`3161e6c88a4da5e09193b7aac9aa211a032526b9`）、`YoungSUG(Cover references,tasks,logos,brief)\YoungSUG_Official_Brief_Description_LucasProd.dmg`（SHA-1：`61c3f2f3a7521920ce2db9c9de31d7ce1df9dd44`）、`CONCEPT A3 full menu with dishes and translations to English.dmg`
    * 商业软件/行情工具伪装类：`Adobe Photoshop 2023 (with AI) installer.dmg`（SHA-1：`51e8eaf98b77105b448f4a0649d8f7c98ac8fc66`）、`TradingView.dmg`（SHA-1：`e49c078b3c3f696d004f1a85d731cb9ef8c662f1`）、`FreyaVR 1.6.102.dmg`（SHA-1：`d3fd59bd92ac03bccc11919d25d6bbfc85b440d3`）、`Matrix.dmg`（SHA-1：`3033c05eec7c7b98d175df2badd3378e5233b5a2`）、`CardGame.dmg`（SHA-1：`5ba3181df053e35011e9ebcc5330034e9e895bfe`）
  * **开发者标识（内嵌未签名）**：部分样本二进制内嵌 Apple Developer ID 字符串 `Bourigaultn Nathan (U5F3ZXR58U)`，但所有观测样本均未附加有效代码签名或临时（ad hoc）签名
  * **C2 与网络基础设施**：域名 `api.osx-mac[.]com`、`builder.osx-mac[.]com`、`db.osx-mac[.]com`；IP `13[.]125.88[.]10`、`13[.]114.196[.]60`（TCP 3000 端口）；接口路径 `https[:]//api.osx-mac[.]com/api/collections/victims/records`、`http[:]//api.osx-mac[.]com/chainbreaker`
  * **核心 Mach-O 样本（SHA-1 摘录，共 55 个）**：`0edd4b81fa931604040d4c13f9571e01618a4c9c`、`1df8ff1fe464a0d9baaeead3c7158563a60199d4`、`1e5319969d6a53efc0ec1345414c62c810f95fce`、`2c567a37c49af5bce4a236be5e060c33835132cf`、`57c2302c30955527293ed90bfaf627a4132386fb`、`b51d7482d38dd19b2cb1cd303e39f8bddf5452ac`、`c37751372bb6c970ab5c447a1043c58ce49e10a5`、`c5429b9b4d1a8e147f5918667732049f3bd55676`、`fce7a0c00bfed23d6d70b57395e2ec072c456cba` 等（完整 55 项见 SentinelOne IoC 列表）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装设计客户与合作方定向社工接触

* **行为序列与强迫交互**：
  1. 区别于通常通过 BT 种子站或第三方破解软件站点传播的 macOS 恶意软件，MetaStealer 运营方主动针对使用 Mac 设备的企业与商务人士（如设计、广告、创意行业从业者）开展定向社交工程接触。
  2. 一起披露于 VirusTotal 社区评论的真实受害经历显示，攻击者冒充设计客户（“design client”）与目标持续洽谈项目合作约一周，建立初步商务信任后，向目标发送一个加密压缩包（password-protected zip file），内含伪装为付款与保密协议的磁盘镜像 `Conract for paymen & confidentiality agreement Lucasprod.dmg`。
  3. 其余批次攻击中，攻击者还将载荷伪装为项目简报（如 `Official Brief Description` 系列）、菜单翻译稿、广告任务书，或通过仿冒 TradingView、Adobe Photoshop 安装包吸引目标获取文件。
* **真实诱骗原话 / 界面文案**：原文未披露攻击者聊天对话的逐字原话，仅由受害者在 VirusTotal 留言披露其经历：假冒设计客户的男性在洽谈工作约一周后，发来加密 ZIP 压缩包并附上伪装为项目合同或官方简报的 `.dmg` 文件名（如 `"Conract for paymen & confidentiality agreement Lucasprod.dmg"`、`"OfficialBriefDescription"`、`"Brief_Presentation-Task_Overview-(SOW)-PlayersClub.dmg"`）。

#### 阶段 2：诱导挂载镜像并利用 PDF 假图标绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者解压加密压缩包并挂载 `.dmg` 磁盘镜像后，镜像窗口内呈现为应用拖放安装界面或文档入口，其中应用包（如 `OfficialBriefDescription.app`）使用标准红色 PDF 文档图标进行视觉伪装，并配有指向 `Applications` 文件夹的箭头指示。
  2. 在前述 VirusTotal 真实案例中，受害者挂载镜像后发现其中所谓合同文件实际是一个伪装成 PDF 图标的 `.app` 应用程序，遂识破骗局未予打开；而在成功感染场景下，由于 MetaStealer 所有观测样本均未经过苹果代码签名或临时签名，攻击者必须诱导或说服受害者手动绕过 macOS Gatekeeper 与 OCSP 校验机制执行该应用（此外，全部样本为单架构 Intel x86_64 二进制，在 Apple Silicon M1/M2 机型上需依赖 Rosetta 2 转译运行）。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载窗口与应用包视觉伪装文案】**
> * 镜像卷标及应用包命名：`"OfficialBriefDescription"` / `"OfficialBriefDescription.app"` → 指向 `"Applications"`（应用图标伪装为 PDF 文档图标）
> * 其余同类诱饵文件名：`"Advertising terms of reference (MacOS presentation).dmg"`、`"AdobeOfficialBriefDescription.dmg"`、`"Adobe Photoshop 2023 (with AI) installer.dmg"`、`"TradingView.dmg"`

![阶段 2 实景（报告原图）：MetaStealer DMG 镜像挂载窗口展示伪装为 PDF 图标的 OfficialBriefDescription.app 及拖入 Applications 引导](../assets/report_screenshots/p4_cf/www-sentinelone-com-f50cd51be7_cd499e3a.png)

#### 阶段 3：应用包执行与基于 `osascript` 的伪装报错掩护

* **行为序列与强迫交互**：
  1. 受害者手动绕过系统拦截启动伪装 `.app` 后，macOS 加载其内部最小化应用包结构（仅包含 `Info.plist`、`Resources` 图标目录与 `MacOS` 可执行文件目录）。
  2. 报告指出，MetaStealer 与 Atomic Stealer 类似，均在执行阶段调用系统工具 `osascript` 向用户弹出错误提示对话框以掩盖后台恶意执行并降低受害者警觉（报告未给出 MetaStealer 弹窗的具体报错文本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `osascript` 报错弹窗的具体提示文字。

#### 阶段 4：钥匙串、凭据、特定应用数据及敏感文件窃密外传

* **行为序列与强迫交互**：
  1. 经混淆的 Go 语言 Mach-O 载荷在后台运行，调用包含钥匙串外传（exfiltrating the keychain）、提取已保存密码（extracting saved passwords）以及抓取本地文件（grabbing files）在内的窃密模块；部分变种还包含专门针对 Telegram 与 Meta 服务的数据采集方法。
  2. 窃取数据随后通过 C2 域名（`api.osx-mac[.]com`、`builder.osx-mac[.]com`、`db.osx-mac[.]com`）或直接向 `13[.]125.88[.]10`、`13[.]114.196[.]60` 的 TCP 3000 端口发起外连，并将受害者记录提交至类似 `https[:]//api.osx-mac[.]com/api/collections/victims/records` 的服务端接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **最小化 macOS 应用包结构**：`.dmg` 内部应用包仅包含构成有效 macOS Bundle 的最基本组件：`Info.plist`、存放伪装 PDF 或软件图标的 `Resources` 文件夹，以及存放恶意 Mach-O 主程序的 `MacOS` 文件夹。
* **签名伪装与架构特征**：部分样本在二进制内部嵌入 Apple Developer ID 字符串 `Bourigaultn Nathan (U5F3ZXR58U)`，但实际未附加任何代码签名或 ad hoc 签名；所有观测样本均为单架构 Intel `x86_64` Mach-O 文件，在 Apple Silicon 设备上需经 Rosetta 2 运行。
* **Go 二进制混淆与功能残留**：主程序为经过高度混淆编译的 Go 二进制文件，已剥离 Go Build ID 并对函数符号名进行混淆（方式接近 `garble` 混淆器及 Sliver、Poseidon 恶意软件所用技术）。尽管符号混淆严重，静态逆向仍可在 `main.main` 及相关任务函数结构中辨识出钥匙串提取、已保存密码提取、文件抓取，以及部分变种针对 Telegram 与 Meta 服务的功能模块；同时样本通过调用 `osascript` 实现用户侧伪装错误提示。
* **免杀与检出情况**：Apple 在 2023 年 9 月 4 日当周将 XProtect 更新至 v2170 后可检出部分 MetaStealer 变种，但 SentinelOne 披露的 8 个 2023 年 6–7 月 Mach-O 样本（如 `1df8ff1fe464a0d9baaeead3c7158563a60199d4` 等）在该次签名更新后仍未被 XProtect 覆盖。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS MetaStealer: New Family of Obfuscated Go Infostealers Spread in Targeted Attacks - SentinelOne](https://www.sentinelone.com/blog/macos-metastealer-new-family-of-obfuscated-go-infostealers-spread-in-targeted-attacks)
