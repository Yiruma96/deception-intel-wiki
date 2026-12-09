# [sample] Windows 2023-11 IcedID 光盘映像 188_JDHSY373DE34DE.iso（打包快捷方式调用 rundll32 与伪装 wxWidgets 3.1.3 定制 DLL 实样）

* **攻击类型**：其他用户行为诱骗（ISO 光盘映像容器绕过 MotW 与伪装开源库 DLL 侧载加载 · Initial Access / Defense Evasion） · 借 `.iso` 容器挂载机制弱化下载来源标记（Mark-of-the-Web）传递，通过写字板图标伪装的 `.lnk` 驱动系统 `rundll32.exe` 加载伪装成开源 GUI 库 `wxWidgets 3.1.3` 的恶意动态库
* **活跃时间与地区**：2023-11-28（MalwareBazaar 首次捕获时间） · 面向 Windows 企业与金融终端；具体受害国家、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **外层容器与工具痕迹**：`188_JDHSY373DE34DE.iso`（ISO-9660 光盘映像，体积 `1,646,592` 字节，保留 `PyCdlib (C) 2015-2020 Chris Lalancette` 打包标识）
  * **映像内嵌组件**：快捷方式 `JDHSY373DE34DE.lnk`（`LinkFlags=0xe9`、`ShowCommand=7`，图标指向 `%ProgramFiles%\Windows NT\Accessories\wordpad.exe`，内含构建机 SID `S-1-5-21-2880601714-1928571015-1138619364-1001`）及恶意动态链接库 `version1.dll`
  * **开源库伪装细节**：`version1.dll` 嵌入大量跨平台 C++ 开源 GUI 库 `wxWidgets 3.1.3` 真实类符号与调试路径 `D:\pgBuild64\wxWidgets-3.1.3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom.pdb`（对应原库名 `wxmsw313ud_html_vc_x64_custom.dll`）
  * **恶意家族**：`IcedID-WxWidgetsDLL-ISO`（MalwareBazaar 标签：`IcedID`）
  * **SHA-256**：`a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94`（加密归档包 ZIP SHA-256：`714219e35c5e18d837bea9ae3edeb8712b7e1089f0201f6333f51da92b6cc05c`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID-WxWidgetsDLL-ISO_a5124f400e74_a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID-WxWidgetsDLL-ISO_a5124f400e74fcbc.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：光盘映像投递与双击虚拟挂载

* **行为序列与强迫交互**：
  1. 攻击者以编号文档风格命名投递光盘映像 `188_JDHSY373DE34DE.iso`（约 `1.65 MB`），引导受众在 Windows 资源管理器中双击打开。
  2. Windows 自动将 `.iso` 挂载为独立虚拟光驱盘符，利用早期光盘镜像内文件不继承外层 Mark-of-the-Web（MotW）标记的特性，削弱后续文件执行时的 SmartScreen 拦截力度。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之交付文件名与内置对象名】**
> * 外层映像名：`"188_JDHSY373DE34DE.iso"`
> * 映像内主入口快捷方式名：`"JDHSY373DE34DE.lnk"`（原档案未披露配套邮件诱骗正文）

#### 阶段 2：写字板图标伪装的快捷方式诱点击

* **行为序列与强迫交互**：
  1. 虚拟光驱根目录向受害者呈现 `JDHSY373DE34DE.lnk` 快捷方式，并隐藏同级恶意动态库或依赖相对路径调度。
  2. 该 `.lnk` 将图标路径刻意指定为 `%ProgramFiles%\Windows NT\Accessories\wordpad.exe`，在默认隐藏 `.lnk` 后缀的界面中伪装成普通文本文档，诱导受害者双击打开阅读。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步文字提示。

#### 阶段 3：最小化调用 `rundll32.exe` 加载伪装 `wxWidgets` DLL

* **行为序列与强迫交互**：
  1. 双击快捷方式后，ShellLink 以 `ShowCommand=7`（最小化且不抢占焦点）通过多级向上回溯路径 `/../../../../../../Windows/system32/rundll32.exe` 定位系统二进制工具。
  2. `rundll32.exe` 按命令行参数直接加载光驱同级目录下的 `version1.dll` 导出入口 `nail1`。
  3. 恶意 DLL 内部伪装了完整的 `wxWidgets 3.1.3` C++ GUI 运行时符号与 PDB 调试路径，以混充合法桌面软件依赖库。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默加载）。

#### 阶段 4：`IcedID` 载荷运行与静态分析边界

* **行为序列与强迫交互**：
  1. 导出函数接管执行流后部署 `IcedID`（BokBot）载荷，用于后续浏览器凭据窃密、主机环境探测及为勒索团伙提供初始接入通道（依据原档案及样本库情报归属）。
  2. 静态边界说明：本地 `.iso` 实样已直接核验 `PyCdlib` 映像结构、`.lnk` 参数及 `wxWidgets 3.1.3` 伪装 DLL，映像内不含任何登录表单或明文 C2 URL，后续外联与银行窃密行为属于运行时态边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ISO 映像封装、ShellLink 调度与开源库符号伪装锚点**：
  * 实样在光盘映像内部捆绑快捷方式与伪装开源动态库，仅列出静态解析核验的关键结构指纹（非可运行载荷）：
```text
映像构建特征 : ISO-9660 (CD001) | PyCdlib (C) 2015-2020 Chris Lalancette
内部快捷方式 : JDHSY373DE34DE.lnk (LinkFlags=0xe9, ShowCommand=7)
图标欺骗指向 : %ProgramFiles%\Windows NT\Accessories\wordpad.exe
加载调度目标 : \..\..\..\..\..\..\Windows\system32\rundll32.exe (入口参数: version1.dll, nail1)
DLL 伪装指纹 : D:\pgBuild64\wxWidgets-3.1.3\lib\vc_x64_dll\wxmsw313ud_html_vc_x64_custom.pdb (含 wxHtmlHelpController 等大量 wxWidgets 导出符号)
```
* **对抗原理与防御缓解**：
  * **对抗原理**：利用 `.iso` 挂载规避早期 MotW 传递限制，借助系统写字板图标诱导点击 `.lnk`，同时将恶意 DLL 伪装为开源 GUI 库 `wxWidgets` 定制版本并附带逼真 PDB 路径以降低静态可疑度。
  * **防御缓解**：通过组策略禁止非管理员挂载来历不明的 `.iso`/`.img` 文件或强制开启容器内部 MotW 传递；重点监控虚拟光驱盘符下的 `.lnk` 触发 `rundll32.exe` 加载同卷未签名 DLL 的进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94/](https://bazaar.abuse.ch/sample/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94/)（来源池：`live_malwarebazaar`；家族标签：`IcedID`；原始文件名 `188_JDHSY373DE34DE.iso`；首次捕获 `2023-11-28`）
  * **SHA-256**：`a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94`（加密归档包 ZIP SHA-256：`714219e35c5e18d837bea9ae3edeb8712b7e1089f0201f6333f51da92b6cc05c`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID-WxWidgetsDLL-ISO_a5124f400e74_a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID-WxWidgetsDLL-ISO_a5124f400e74fcbc.iso`
  * **本地历史归档路径**：[a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a5124f400e74fcbc/a5124f400e74fcbc68fa4f6ce7af9379bdb7a3bdcc54da85f4700ac6ef499f94.iso)
