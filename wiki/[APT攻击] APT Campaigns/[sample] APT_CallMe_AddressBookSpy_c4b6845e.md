# [sample] APT_CallMe_AddressBookSpy_c4b6845e（OSX.CallMe 定向 macOS 间谍载荷与双路径持久化分析）

* **攻击类型**：APT 定向鱼叉式间谍攻击 · 无签名原生 Mach-O 后台驻留、Shell 命令通道与双路径 `launchd` 持久化
* **活跃时间与地区**：收录于 Objective-See 恶意样本归档（归档内 `readme.txt` 指向 Intego 公开披露的针对西藏活动人士的定向 OS X 攻击行动；原文未披露具体发案数、感染量或涉案金额）。
* **涉事软件与样本**：
  * **恶意家族与平台**：`OSX.CallMe` / macOS（`i386` 原生 Mach-O 二进制，无代码签名、无证书与 Entitlements）。
  * **归档内成员**（`CallMe.zip`，共 2 项，归档体积 44,382 字节，密码 `infect3d`）：
    * 核心载荷 `CallMe/CallMe`：104,140 字节 Mach-O（magic `cefaedfe`，234 个符号），SHA-256 `c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7`。
    * 说明文件 `CallMe/readme.txt`（244 字节）。
  * **伪装持久化项与系统路径**：`/Library/LaunchDaemons/systm`、`/Users/%s/Library/LaunchAgents/systm`（将服务名称伪装为系统组件 `systm`）。
  * **链接框架与高危能力**：`Security.framework`（`/System/Library/Frameworks/Security.framework/Versions/A/Security`）、`AddressBook.framework`（逆向框架列表记载；注：本地明文串核验主要呈现 `Security.framework` 与 `/bin/bash` 等路径）、`/bin/bash` 命令执行（`_popen`、`_system$UNIX2003`）、`sudo` 提权复制。
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CallMe_c4b6845e50fd_CallMe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CallMe_c4b6845e50fd4dce.bin`（归档包标注 SHA-256 `0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向鱼叉投递与紧凑载荷落地

* **行为序列与强迫交互**：
  1. 据 Intego 公开报道，攻击者面向特定社会活动人士群体实施定向 OS X 鱼叉渗透，向目标设备投递紧凑型原生 `Mach-O` 植入体 `CallMe`。
  2. 该可执行文件无苹果开发者签名、无公证且无 Entitlements，依赖外层鱼叉载体诱导目标触发执行后进入静默驻留流程。
* **真实诱骗原话 / 界面文案**：原文及样本静态字节未披露投递邮件或诱饵文档的具体诱骗原话。

#### 阶段 2：无 UI 静默驻留与双路径 `launchd` 伪装持久化

* **行为序列与强迫交互**：
  1. 样本执行后完全不向用户展示任何自绘弹窗或交互界面（静态 234 个符号及字符串中均无 `NSAlert`、`osascript`、`SecureTextField` 或 `LSUIElement` 相关明文）。
  2. 持久化名称统一伪装为近似系统组件的 `systm`，并通过 `writeToFile:atomically:`、`sudo cp -f %s /Library/LaunchDaemons/systm`、`/Users/%s/Library/LaunchAgents/systm` 以及 `launchctl load %s` 建立用户级（`LaunchAgents`）与需 `sudo` 提权的系统级（`LaunchDaemons`）双路径开机自启驻留。
* **真实诱骗原话 / 界面文案**：本阶段采用无界面后台静默执行方式，未向用户展示伪装对话框或诱导文案。

#### 阶段 3：系统安全框架访问与 Shell 命令通道执行

* **行为序列与强迫交互**：
  1. 植入体通过动态链接路径 `/System/Library/Frameworks/Security.framework/Versions/A/Security`（及静态框架列表中的 `AddressBook`、`Security`）接入系统凭据与通讯录相关接口。
  2. 借助导入符号 `_popen` 与 `_system$UNIX2003` 拉起 `/bin/bash`，打通本地 shell 命令执行与文件操作通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：定向情报收割与外传边界

* **行为序列与强迫交互**：
  1. 结合静态框架引用与 Intego 公开披露，载荷用于在受控 macOS 终端上长期驻留并执行定向信息窃取与指令执行。
  2. 注：本地解包后的 `CallMe` 二进制中未出现硬编码外联 URL（`urls` 为空），也未出现浏览器/加密钱包路径或 `AddressBook` 明文字符串，具体外传 C2 地址及真实窃密字段需结合动态运行或上游情报确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 基本特征与体积口径**：
  * `CallMe/CallMe` 实测为 `i386` 架构 Mach-O（magic `cefaedfe`），大小 `104,140` 字节，包含 `234` 个符号，无代码签名（`signed=false`）且无 Entitlements（注：`44,382` 字节为原始压缩包 `CallMe.zip` 体积）。
* **框架链接与持久化字符串锚点**：
  * 安全框架路径：`/System/Library/Frameworks/Security.framework/Versions/A/Security`
  * Shell 执行路径：`/bin/bash`
  * 持久化与文件写入明文：`writeToFile:atomically:`、`sudo cp -f %s /Library/LaunchDaemons/systm`、`/Users/%s/Library/LaunchAgents/systm`、`launchctl load %s`
* **关键导入符号与框架清单**：
  * 导入符号：`_popen`、`_system$UNIX2003`
  * 链接框架列表：`AddressBook`、`Security`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Intego Mac Security Blog: New Targeted Attack on Tibetan Activists Using OS X Discovered（来自归档内 `readme.txt`）](https://www.intego.com/mac-security-blog/new-targeted-attack-on-tibetan-activists-using-os-x-discovered/)
  * [VirusTotal File Record: `c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7`（来自归档内 `readme.txt`）](https://www.virustotal.com/#/file/c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7/)
  * 关联事件档案：`wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md`
* **真实下载样本**：
  * `OSX.CallMe` `CallMe/CallMe`（来源池：`ObjectiveSee_Archive`）
    * 完整 SHA-256：`c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7`（归档包标注 SHA-256：`0fcb4a0ba5893a4ed65a3167dec3d3a830767dbf55dd27426bd65d3a58b9a2e7`）
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CallMe_c4b6845e50fd_CallMe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CallMe_c4b6845e50fd4dce.bin`
    * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/c4b6845e50fd4dce/inner_extracted/c4b6845e_CallMe`
