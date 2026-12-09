# [事件] Unit 42揭秘三大类macOS工具丢失com.apple.quarantine隔离属性继承导致诱导解压或跨虚拟机拷贝直穿Gatekeeper案

* **攻击类型**：macOS Gatekeeper 隔离机制绕过 · 扩展属性继承断裂与侧载执行（防御规避 / 执行）
* **活跃时间与地区**：2024 年 10 月 17 日由 Palo Alto Networks Unit 42 公开披露 · 全球 macOS 终端与桌面虚拟化开发/分析环境 · 系统性实测确认 3 大类常用软件（5 款第三方归档解压软件、主流桌面虚拟机工具及多款 macOS 原生命令行工具）均存在隔离标记丢失缺口
* **涉事软件与样本**：绕过目标为 macOS `Gatekeeper` 与应用公证（Notarization）机制所依赖的 `com.apple.quarantine` 扩展属性；实测受影响工具包括：（1）第三方归档软件 `iZip`（ZIP/TAR/7Z）、`Archiver`（ARCHIVER/ZIP/TAR/7Z）、`BetterZip`（ZIP/TAR/7Z）、`WinRAR`（ZIP/TAR/7Z）、`7z Utility`（DMG/ZIP/7Z）；（2）虚拟化软件 `VMware Fusion`（VMware Tools 跨机拷贝）；（3）macOS 原生命令行工具 `curl`、`scp`、`unzip`、`tar`、`gzip`；报告同时援引历史上利用无隔离属性路径绕过 Gatekeeper 的在野家族 `CoinTicker`、`Shlayer`、`Bundlore` 及此前已修复的归档隔离继承漏洞 `CVE-2022-32910`、`CVE-2022-22616`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意应用归档封装与互联网下载落盘

* **行为序列与强迫交互**：
  1. 攻击者将未经公证或未签名的恶意 macOS 应用封装进常见压缩归档（如 `.archiver`、`.zip`、`.tar`、`.7z`、`.dmg`），或依托脚本命令行方式投递载荷。
  2. 当受害者经浏览器从 App Store 之外下载压缩包时，macOS 会自动为外层归档文件附加 `com.apple.quarantine` 扩展元数据属性，用于标记互联网来源并触发首次运行校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：经由三大类工具解包或跨机流转导致隔离属性脱落

* **行为序列与强迫交互**：
  1. **第三方归档解压路径**：若用户未使用系统内置归档实用工具，而是使用 `iZip`、`Archiver`、`BetterZip`、`WinRAR` 或 `7z Utility` 解压下载的压缩包，解压释放出的内部应用未能继承外层归档的 `com.apple.quarantine` 属性。
  2. **跨虚拟机拷贝路径**：若用户借助 `VMware Fusion` 的 VMware Tools 将宿主机中带有隔离标记的文件复制至 macOS 客户机，隔离属性会在拷贝过程中直接脱落。
  3. **原生命令行工具路径**：若攻击链通过 macOS 自带 Unix 网络工具（`curl`、`scp`）直接拉取文件，或通过命令行解包工具（`unzip`、`tar`、`gzip`）解压带隔离标记的归档，产出文件同样不会写入或继承隔离属性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：系统内置归档工具与未遵循隔离继承规范的第三方工具在首次应用执行路径上的 Gatekeeper 校验差异流程图](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--606e361306_bed47db6.png)

#### 阶段 3：跳过 Gatekeeper 签名校验与首次运行弹窗静默启动

* **行为序列与强迫交互**：
  1. macOS 仅在检测到目标文件携带 `com.apple.quarantine` 属性时才会激活 Gatekeeper 校验开发者签名、公证状态并弹出互联网来源确认提示。
  2. 经上述任一路径流失隔离属性后，提取或拷入的恶意应用被系统直接排除在 Gatekeeper 审查范围之外，用户双击打开时不再出现来源拦截告警，从而导致非受信软件直接执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：正常存在 com.apple.quarantine 属性时 macOS 弹出的 Gatekeeper 互联网来源确认对话框，隔离属性丢失后该防线被直接绕过](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--606e361306_19647e4c.png)

#### 阶段 4：在野威胁利用与厂商修补响应

* **行为序列与强迫交互**：
  1. 历史上 `CoinTicker`、`Shlayer`、`Bundlore` 等 macOS 恶意软件与广告软件已长期借助 `curl` 等不附加隔离标记的工具规避 Gatekeeper 拦截，完成木马与后门落地。
  2. Unit 42 披露上述三大类缺口后，苹果表示第三方应用的隔离属性传递由各开发者自行负责；随后 `Archiver`、`iZip`（v4.6 起）及 `BetterZip`（含嵌套归档修复更新）陆续响应修复，VMware 则建议高安全场景限制仅允许运行 App Store 应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **架构缺陷根因**：macOS 扩展属性（Extended Attributes）本身缺乏系统级权限保护机制，任意用户或进程均可无特权增删或忽略 `com.apple.quarantine`；同时 Gatekeeper 将隔离属性的传递强依赖于第三方应用开发者的自觉遵循，且苹果自身对原生命令行工具亦未强制实施隔离标记传播。
* **三类失效边界汇总**：覆盖主流第三方图形化归档解压工具（含嵌套归档与多种压缩格式）、虚拟机共享工具文件传输通道以及系统内置 Unix 网络/解压命令行组件。
* **防御与缓解要点**：及时升级第三方解压软件至已支持 `com.apple.quarantine` 继承的版本（如 `iZip` v4.6+、新版 `Archiver` 与 `BetterZip`）；在高安全要求终端配置仅允许执行 App Store 来源软件；切勿单点依赖 Gatekeeper，应叠加端侧行为威胁防护与本地恶意分析模型以拦截绕过隔离属性执行的未知威胁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gatekeeper Bypass: How Archive Apps, VMware Fusion & Native CLI Tools Drop com.apple.quarantine Inheritance on macOS - Unit 42](https://unit42.paloaltonetworks.com/gatekeeper-bypass-macos)
