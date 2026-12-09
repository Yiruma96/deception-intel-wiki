# [sample] macOS 盗版 Adobe Illustrator 2022 超轻 141 KB 伪装 DMG 投毒实样分析（60792845）

* **攻击类型**：高危权限诱导 · macOS 盗版创意设计软件伪装 DMG 侧载与 Gatekeeper 绕过诱导（`PiratedAdobe-Adware` 家族）
* **活跃时间与地区**：首次捕获于 `2023-11-14`（MalwareBazaar 收录）；具体活跃地区与感染规模未在原始情报中披露；样本原始体积仅 `141,093` 字节（约 `141.1 KB`，zlib 压缩 DMG，解压后 `1,248,256` 字节），不足正版 Adobe Illustrator 安装包（超过 `2 GB`）体积的万分之一
* **涉事软件与样本**：
  * **伪装应用与交付文件名**：`Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg`（无代码签名、未公证 DMG 镜像，`code_sig.signed=false`、`adhoc=false`，无签名证书与 Entitlements）
  * **恶意家族与分类标签**：`PiratedAdobe-Adware`（MalwareBazaar 标签：`Adware, dmg, macOS`）
  * **内嵌载荷与静态外联字符串**：DMG 含背景图引导页（`has_bg_image=true`），内层含 1 个 `x86_64` Mach-O 可执行体（导入 `_system`）；静态唯一 URL 字符串为 `hxxp://ns[.]adobe[.]com/exif/1[.]0/`（Adobe XMP 命名空间，非外联 C2）
  * **样本 SHA-256**：`60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779`
  * **归档包 SHA-256**：`e02823d156156011a69c57c8199980eb8bf652bdd74e2162c9415fa9961fe8ae`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PiratedAdobe-Adware_60792845a108_60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PiratedAdobe-Adware_60792845a1086b5c.dmg`
  * **本地解包实样路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\60792845a1086b5c\60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版商业软件伪装与投递引流

* **行为序列与强迫交互**：
  1. 攻击者面向寻求破解版设计软件的 macOS 用户，以精细版本号命名交付文件 `Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg`，利用符合破解站习惯的版本格式降低受害者对异常文件来源的戒心。
  2. 该 DMG 压缩体积仅 `141,093` 字节（解压后 `1,248,256` 字节），与超过 `2 GB` 的正版 Adobe Illustrator 安装包形成超过万倍的体积差，本质上为一个极轻量的加载器壳容器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载页具体话术（仅见伪装交付文件名 `Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg`）。

#### 阶段 2：DMG 挂载图文引导与 Gatekeeper 防线手动拆解

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载 `DMG` 镜像后，窗口内嵌背景引导图（`has_bg_image=true`），分两步指示用户右键点击应用图标并选择「Open」，随后在系统弹出的“未识别开发者”安全警告框中点击「Open」，以此引导受害者主动绕过 macOS Gatekeeper 对未签名、未公证镜像的拦截。
  2. 在较新版本的 macOS Gatekeeper 阻断流程中，该类未公证载荷进一步诱导用户前往「系统设置 → 隐私与安全性」面板，点击被阻止应用旁的「Open Anyway（仍要打开）」按钮完成人工放行。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 内嵌背景引导图图文原话】**
> * `"1 Right-click this icon and choose Open"`（1 右键点击此图标并选择“打开”）
> * `"2 Click Open"`（2 点击“打开”）
>
> **【本样本 DMG 背景图中复刻的 macOS 未识别开发者弹窗示范文案】**
> * `"“AdobeFlashPlayer.app” is from an unidentified developer. Are you sure you want to open it?"`（“AdobeFlashPlayer.app”来自身份不明的开发者。您确定要打开它吗？）
> * `"Opening “AdobeFlashPlayer.app” will always allow it to run on this Mac."`（打开“AdobeFlashPlayer.app”将始终允许它在此 Mac 上运行。）

![阶段 2 实景（本样本实提载荷内嵌诱导界面，SHA-256 前缀 60792845a108）：白色背景画布展示两步图文引导（1 Right-click this icon and choose Open；2 Click Open），下方附 macOS 未识别开发者警告框示范（含 Open 与 Cancel 按钮）](../../assets/samples/macos/60792845a108_dmg_background.png)

![阶段 2 实景（同行为序列官方系统界面参照）：macOS「系统设置 → 隐私与安全性」面板，显示应用来源选项、被阻止应用提示及“Open Anyway（仍要打开）”放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：人工放行执行与系统命令调用准备

* **行为序列与强迫交互**：
  1. 受害者人工放行 DMG 内载荷后，内层未签名的 `x86_64` Mach-O 可执行文件启动运行。
  2. 静态符号分析确认该 Mach-O 导入了 `_system` 符号，具备直接调起 shell 执行系统命令的能力；同家族盗版设计软件加载器在获得初步执行后，通常会进一步触发系统变更授权弹窗诱导输入管理员密码，但本样本静态解包字节中未检出弹窗明文字符串。
* **真实诱骗原话 / 界面文案**：本样本静态解包字节未提取到本阶段弹窗或脚本诱骗原话。

![阶段 3 实景（同行为序列系统变更授权框参照）：macOS 系统授权弹窗示例（锁图标旁提示程序请求进行更改，要求输入用户名密码并点击 OK 按钮以完成提权放行）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：二阶段广告与窃密载荷拉取边界（静态分析边界）

* **行为序列与强迫交互**：
  1. 根据 MalwareBazaar 情报标签（`Adware, dmg, macOS`）及同家族盗版 Adobe 样本行为模式，此类超轻加载器壳在获得执行权限与管理员授权后，通常从远端拉取二阶段脚本或广告木马载荷并配置 `LaunchAgents` 持久化、篡改浏览器配置。
  2. 需要如实界定的是：对本样本磁盘实样解包字节的静态复核显示，其 `plists`、`scripts`、`certs`、`high_value_strings` 与 `dmg_strings` 均为空，且未提取到真实外联 C2 地址（仅含一条 Adobe XMP 命名空间 URI），具体二阶段下载源与持久化载荷需通过动态沙箱运行观测补充。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与压缩特征**：
  * 磁盘实样压缩体积 `141,093` 字节，文件头 magic 为 `78da`（zlib 压缩 DMG），解包后体积为 `1,248,256` 字节，包含背景图引导页（`has_bg_image=true`），解包块类型包含 `0x0`、`0x2`、`0x80000005`、`0xffffffff`。
  * 容器内部 `plists`、`scripts`、`certs` 均为空。
* **内层 Mach-O 结构与导入符号**：
  * 架构为单成员 `x86_64` Mach-O，加载命令数 `ncmds=16`，符号表计数 `sym_count=5`。
  * 导入 API 符号（`api_symbols`）仅包含 `["_system"]`；`objc_classes` 与 `objc_methods` 为空。
* **签名状态与静态反分析对抗**：
  * `code_sig.signed=false`、`signing_id=""`、`adhoc=false`、`entitlements=[]`、`certs=[]`（完全未签名、未公证、无开发者证书链）。
  * `high_value_strings=[]`、`dmg_strings=[]`（无明文行为字符串暴露，呈现高度精简的加载器壳形态）；二进制内唯一 URL 字符串为 `hxxp://ns[.]adobe[.]com/exif/1[.]0/`（Adobe XMP EXIF 命名空间标识）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告链接（本篇为本地落盘恶意样本静态逆向分析档案；原始情报来源池为 `MalwareBazaar_MacLocal`，原关联主事件档案：`[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]`）。
* **真实下载样本**：
  * **主样本 SHA-256**：`60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779`
  * **原始归档包 SHA-256**：`e02823d156156011a69c57c8199980eb8bf652bdd74e2162c9415fa9961fe8ae`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PiratedAdobe-Adware_60792845a108_60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PiratedAdobe-Adware_60792845a1086b5c.dmg`
  * **本地归档与解包路径**：
    * 解包 DMG：[60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60792845a1086b5c/60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg)
    * 加密归档包（密码 `infected`）：[60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip)
