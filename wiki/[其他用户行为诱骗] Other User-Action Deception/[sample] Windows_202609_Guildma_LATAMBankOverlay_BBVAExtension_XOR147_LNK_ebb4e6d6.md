# [sample] Guildma 关联银行插件伪装快捷方式样本（BBVA-EXTENSION_UGTLKN.lnk · XOR-147 混淆加载器 · ebb4e6d6）

* **攻击类型**：其他用户行为诱骗（银行安全扩展插件伪装快捷方式与编码脚本投递 · 初始访问 / 执行 / 防御规避） · 以银行网银安全插件命名诱导双击 `.lnk` 快捷方式，借最小化隐藏参数启动 PowerShell 对十进制字节数组执行单字节 XOR-147 解码，继而部署便携式 Python 运行环境并拉取远端脚本载荷
* **活跃时间与地区**：2026-09-24 首次捕获（MalwareBazaar 归档，标签 `guildma, lnk`） · 面向西班牙及拉美地区 BBVA 商业银行主题目标；原始档案未披露具体受害规模、感染数量或涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原档案记录交付文件名 `BBVA-EXTENSION_UGTLKN.lnk`（Windows ShellLink 二进制快捷方式，体积 `11,622` 字节，头部魔数 `0x4c000000`）；样本内部不含浏览器扩展界面或假密码输入窗口
  * **恶意家族与归类**：`Guildma-BBVA-Banker-LNK`（MalwareBazaar 与原档案归类为拉美银行木马 `Guildma` / `Astaroth`；本地 `.lnk` 为首阶段投递器，桌面网银覆盖层由远端后续载荷承担）
  * **外联与环境依赖地址（恶意端已去活）**：便携式 Python 下载源 `hxxps://www[.]python[.]org/ftp/python/3[.]12[.]3/python-3[.]12[.]3-embed-amd64[.]zip`、`hxxps://bootstrap[.]pypa[.]io/get-pip[.]py`；二阶段载荷端点 `hxxps://wiginal[.]lopnotas[.]sbs/images/setupreport[.]py`
  * **SHA-256**：`ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Guildma-BBVA-Banker-LNK_ebb4e6d6e106_ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Guildma-BBVA-Banker-LNK_ebb4e6d6e10600b6.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全扩展命名快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者面向企业或个人网银用户投递名为 `BBVA-EXTENSION_UGTLKN.lnk` 的快捷方式文件，在命名层面冒充西班牙对外银行（BBVA）网银安全扩展插件以诱导用户双击触发。
  2. 该 `.lnk` 文件设置 `ShowCommand=7`（最小化且不激活窗口），在双击后不展示正常安装界面，避免引起受害者警觉。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名】**
> * 原档案记录交付文件名：`"BBVA-EXTENSION_UGTLKN.lnk"`（冒充 BBVA 银行网银安全扩展插件；本地 `.lnk` 二进制内未携带弹窗提示文案或伪装登录界面）

#### 阶段 2：隐藏窗口调用 PowerShell 并解码内嵌字节载荷

* **行为序列与强迫交互**：
  1. 双击快捷方式后，系统启动 `C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe`，并通过隐藏窗口与绕过策略参数静默执行内联指令。
  2. 命令行内部携带密钥为 `147` 的十进制字节序列，在内存中完成逐字节异或还原并落地临时脚本文件 `%TEMP%\zok.ps1`，随后再次以隐藏窗口方式拉起二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉取便携 Python 运行时并接入远端载荷

* **行为序列与强迫交互**：
  1. 经静态解码可见，二阶段 PowerShell 逻辑在用户目录下建立便携运行环境 `%USERPROFILE%\PythonPortable`，并从官方源下载 Python 3.12.3 嵌入式包及引导脚本以构建独立脚本解释器。
  2. 完成环境准备后，脚本转向恶意端点 `hxxps://wiginal[.]lopnotas[.]sbs/images/setupreport[.]py` 获取下游 Python 载荷；依据原档案与 MalwareBazaar 情报归类，该通道用于进一步部署 `Guildma` 桌面网银劫持木马（本地 `.lnk` 静态范围内未包含下游 `.py` 与网银覆盖层代码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 头部结构与载荷脱敏摘要（核验自实样 `ebb4e6d6...lnk`，11,622 字节）**：

```text
File Magic   : 4c000000 | LinkFlags: 0x131 | ShowCommand: 7 (SW_SHOWMINNOACTIVE)
Target Binary: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
Arguments    : -w h -nop -c "$k=147;$p='183,214,225,225,252,225,...'"
Decoded Head : $ErrorActionPreference='Stop' ... -> %USERPROFILE%\PythonPortable
Remote Stage : hxxps://wiginal[.]lopnotas[.]sbs/images/setupreport[.]py
```

* **静态对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过银行插件命名伪装诱导首次点击，结合 `ShowCommand=7` 与单字节 XOR-147 十进制编码规避明文关键字扫描，并借合法 Python 嵌入式运行时掩护后续恶意脚本执行。
  * **防御缓解措施**：网关侧拦截外源 `.lnk` 附件投递；终端策略对调用隐藏参数 PowerShell 并含大段数值异或解码阵列的快捷方式实施静态阻断，同时监控向非标准用户目录静默下载嵌入式脚本运行时的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `Guildma-BBVA-Banker-LNK_ebb4e6d6e10600b6.lnk` 静态解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727/](https://bazaar.abuse.ch/sample/ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727/)
  * **SHA-256**：`ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Guildma-BBVA-Banker-LNK_ebb4e6d6e106_ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Guildma-BBVA-Banker-LNK_ebb4e6d6e10600b6.lnk`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ebb4e6d6e10600b6\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.lnk`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip`
