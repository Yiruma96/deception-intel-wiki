# [APT] APT32借伪装文档图标与加密诱饵在Windows及macOS植入木马

* **攻击类型**：跨平台 APT 鱼叉钓鱼与水坑攻击（Windows / macOS）· 伪装文档/电子表格图标可执行文件、Unicode 变体选择符（`U+FE00`）假 `.doc` 应用包欺骗、密码保护诱饵文档掩护、合法签名白程序 DLL 侧加载及 LaunchAgent 持久化后门
* **活跃时间与地区**：2018 年 3 月（ESET 披露 Windows 新型后门波次）至 2021 年 1 月（Trend Micro 披露 macOS 新变种波次） · 东南亚地区（重点锁定越南、菲律宾、老挝、柬埔寨的高价值企业、政府机构、媒体、研究所及建筑公司；2021 年 macOS 样本以越南语用户为主要目标） · 公开报告未披露具体受害人数与损失金额，Trend Micro 指出 `Backdoor.MacOS.OCEANLOTUS.F` 在报告发布时几乎未被其他主流杀毒软件检出
* **涉事软件与样本**：
  * **威胁行为体**：`OceanLotus`（又名 `APT32`、`APT-C-00`）
  * **Windows 端恶意家族与白程序载体**：释放器 `Win32/TrojanDropper.Agent.RUI`、伪装字体更新器 `RobototFontUpdate.exe`（Roboto Slab 常规字体假更新包）；滥用 Symantec 数字签名程序 `RasTlsc.exe` 侧加载恶意 `rastls.dll`（`Win32/Salgorea.BD`），以及滥用 McAfee 数字签名程序 `mcoemcpy.exe` 侧加载恶意 `McUtil.dll`（`Win32/Korplug.MK`）
  * **macOS 端恶意家族与伪装应用包**：`Backdoor.MacOS.OCEANLOTUS.F` · 伪装 Word 图标的 `.app` 应用包（显示名为 `"ALL tim nha Chi Ngoc Canada.doc"`，实则在 `.` 与 `doc` 之间嵌入 UTF-8 字节 `ef b8 80` / Unicode `U+FE00`）、内嵌主 Shell 脚本 `ALLtim nha Chi Ngoc Canada`、诱饵与载荷复用文件名 `configureDefault.def`、三阶段持久化落地路径 `~/Library/User Photos/mount_devfs` 及 LaunchAgent `~/Library/LaunchAgents/com.apple.marcoagent.voiceinstallerd.plist`
  * **C2 基础设施（macOS 变种）**：`mihannevis[.]com`、`mykessef[.]com`、`idtpl[.]org`（2020 年 7 月中旬起解析至 `185[.]117[.]88[.]91`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：东南亚行业鱼叉邮件、水坑软件假更新与越南语压缩包分发

* **行为序列与强迫交互**：
  1. **Windows 鱼叉与水坑双通道（2018 年 3 月）**：OceanLotus 向东南亚政府及高价值企业（媒体、研究所、建筑企业等）发送鱼叉邮件，附件携带精心拟定英文文件名的恶意释放器，并将其图标直接伪装为 Microsoft Word 文档或 Excel 电子表格；同时在目标常访网站实施水坑挂马，诱骗访客下载执行伪装为 Roboto Slab 常规字体更新程序的 `RobototFontUpdate.exe`。
  2. **macOS 越南语 ZIP 压缩包投递（2021 年 1 月）**：针对越南语目标群体分发包含 `.app` 应用包的 ZIP 归档，包体图标完全仿冒 Word 文档，在 Finder 与命令行界面中呈现为一段关于“寻找 Ngọc 姐家”的越南语 `.doc` 文档名称。
* **真实诱骗原话 / 界面文案**：

> **【Windows 水坑假更新文件名与 macOS 伪装文档名】**
> * Windows 假字体更新程序名：`RobototFontUpdate.exe`（伪装 Roboto Slab 字体更新）
> * macOS Finder/终端可见伪装文件名：`"ALL tim nha Chi Ngoc Canada.doc"`（其中越南语 `"tìm nhà Chị Ngọc"` 意为“寻找 Ngọc 姐的家”；`.` 与 `doc` 之间暗藏不可见 Unicode 控制符）

#### 阶段 2：文档图标与 Unicode `U+FE00` 隐藏字符诱导双击运行

* **行为序列与强迫交互**：
  1. **Windows 端零漏洞直接欺骗执行**：受害者在邮箱附件或下载目录中看到标准 Word/电子表格图标，误以为是普通办公文档而直接双击启动，整个过程无需依赖任何软件漏洞（No software exploits）。
  2. **macOS 端绕过 `.doc` 关联机制**：由于攻击者在 ZIP 文件名中 `.` 与 `doc` 之间插入了 3 字节 UTF-8 序列 `ef b8 80`（即 Unicode 变体选择符 `U+FE00`），该字符紧跟 ASCII 点号后不改变任何视觉外观，但导致 macOS 系统无法将其识别为标准 `.doc` 文件交给 Microsoft Word 打开，反而将其当作目录型 `.app` 应用包默认通过 `open` 命令直接执行。
* **真实诱骗原话 / 界面文案**：本阶段依赖系统文件图标替换与 Unicode 不可见控制字符实现界面欺骗，无额外弹窗对话文案。

#### 阶段 3：展示受密码保护诱饵或自删还原假象转移注意力

* **行为序列与强迫交互**：
  1. **Windows 端弹出加密文档“红鲱鱼”**：双击释放器后，木马立即在前台打开一份**受密码保护的诱饵文档**（password-protected document），用密码输入框和看似正常的英文公文/表格拖延并分散受害者注意力；后台完成释放后，还会另行落盘一个专职删除该诱饵文档的清理程序以消除痕迹。
  2. **macOS 端清除隔离标记并偷天换日还原真实 `.doc`**：应用包内的主脚本 `ALLtim nha Chi Ngoc Canada` 一经运行，立刻移除应用包及系统文件的 Gatekeeper 文件隔离属性（File Quarantine）；随后把包内 `Contents/Resources/configureDefault.def` 中的真诱饵文档复制到 `/tmp/ALL tim nha Chi Ngoc Canada.doc` 并弹出打开，同时展开 Base64 编码的 Fat Binary（同名为 `configureDefault.def`）赋予可执行权限并拉起第二阶段载荷；紧接着直接**删除恶意 `.app` 应用包**，并将干净的 `.doc` 文档从 `/tmp` 复制回原执行目录后清理 `/tmp` 副本，让受害者事后检查目录时只看到一份货真价实的 Word 文档。
* **真实诱骗原话 / 界面文案**：原文披露 Windows 端展示受密码保护的英文诱饵文档、macOS 端展示越南语相关真实文档作为掩护，未给出文档内文逐字摘录。

#### 阶段 4：DLL 侧加载 / LaunchAgent 持久化与远控侦察窃密

* **行为序列与强迫交互**：
  1. **Windows 端服务/注册表驻留与签名程序侧加载**：若当前具备管理员权限，释放器创建 Windows 服务实现重启自启，否则篡改注册表键值实现持久化；随后释放具有合法数字签名的 Symantec `RasTlsc.exe` 或 McAfee `mcoemcpy.exe`，借助同名恶意 DLL（`rastls.dll` / `McUtil.dll`）实施 DLL 侧加载，解密运行后门采集计算机名、用户名及系统版本并连接多组 C2 加密通信。
  2. **macOS 端三阶段载荷落地与硬件指纹回传**：第二阶段二进制将第三阶段 Mach-O 后门释放至 `~/Library/User Photos/mount_devfs`，写入持久化配置 `~/Library/LaunchAgents/com.apple.marcoagent.voiceinstallerd.plist`，利用 `touch` 命令修改时间戳伪装后自删除。第三阶段后门解密内嵌配置并执行 `system_profiler`、`ioreg`、`ifconfig` 收集处理器、内存、硬件序列号与 MAC 地址，回传至 `mihannevis[.]com`、`mykessef[.]com`、`idtpl[.]org` 接收 `0xac` 终端执行、`0xa2` 下载运行及文件上传下载指令。
* **真实诱骗原话 / 界面文案**：本阶段为后台持久化驻留与远控指令执行，无前端界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **macOS `U+FE00` 字节注入欺骗与多阶段自清理脚本逻辑**：
  * ZIP 文件名在 `.` 与 `doc` 间插入 UTF-8 字节 `0xEF 0xB8 0x80`（`U+FE00` Variation Selector-1），视觉显示与 `.doc` 完全一致，但操作系统将其按应用包执行。
  * 一阶段 Shell 脚本核心步骤顺序：移除 `*ALLtim nha Chi NgocCanada.?doc*` 文件隔离属性 → 拷贝 `Contents/Resources/configureDefault.def` 至 `/tmp/ALL tim nha Chi Ngoc Canada.doc` 并打开展示 → 将 Base64 编码 Fat Binary 展开至 `configureDefault.def` 并 `chmod` 执行 → 删除恶意 `.app` 应用包并将干净诱饵拷贝至 `{执行目录}/ALL tim nha Chi Ngoc Canada.doc` → 删除 `/tmp` 临时文件。
* **macOS 持久化、反取证与系统信息采集命令**：
  * 持久化 Plist：`~/Library/LaunchAgents/com.apple.marcoagent.voiceinstallerd.plist`（指向 `~/Library/User Photos/mount_devfs`），落盘后调用 `touch` 修改文件时间戳以对抗时间线取证，三阶段字符串使用自定义 Base64 + 字节运算加密。
  * 系统侦察原生命令与 C2 指令集：
    ```bash
    system_profiler SPHardwareDataType 2>/dev/null | awk '/Processor / {split($0,line,":"); printf("%s",line[2]);}'
    system_profiler SPHardwareDataType 2>/dev/null | awk '/Memory/ {split($0,line, ":"); printf("%s", line[2]);}'
    ioreg -rd1 -c IOPlatformExpertDevice | awk '/IOPlatformSerialNumber/ { split($0, line, "\""); printf("%s", line[4]); }'
    ifconfig <device> | awk '/ether /{print $2}' 2>&1
    ```
  * 远控指令码映射：`0x33`（获取文件大小）、`0xe8`（退出）、`0xa2`（下载并执行文件）、`0xac`（在终端执行命令）、`0x48`（删除文件）、`0x72`（上传文件）、`0x23`/`0x3c`（下载文件）、`0x07`（获取配置文件信息）、`0x55`（心跳空响应）。
* **Windows 端混淆与侧加载特征**：
  * 释放器在各执行阶段混入大量垃圾代码与高强度混淆，并在 C2 加密流量数据包头部直接前置解密密钥；侧加载白黑组合分别为 Symantec `RasTlsc.exe` + `rastls.dll`（`Win32/Salgorea.BD`）与 McAfee `mcoemcpy.exe` + `McUtil.dll`（`Win32/Korplug.MK`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: OceanLotus ships new backdoor using old tricks](https://www.welivesecurity.com/2018/03/13/oceanlotus-ships-new-backdoor)
  * [Trend Micro: Backdoor Malware for macOS Found to Connect with OceanLotus](https://www.trendmicro.com/ja_jp/research/21/a/backdoor-malware-for-macos-found-to-connect-with-the-cyber-criminal-group-oceanlotus.html)
