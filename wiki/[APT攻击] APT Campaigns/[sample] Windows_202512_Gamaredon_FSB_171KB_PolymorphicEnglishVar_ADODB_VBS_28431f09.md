# [sample] Windows 2025-12 俄罗斯 FSB Gamaredon（Aqua Blizzard）171 KB 高度多态英文词变量 VBS 载荷（碎片化拼装 adodb + 直连 107[.]189[.]19[.]48 实样）

* **攻击类型**：Windows 定向渗透 · 多态 VBScript 脚本加载器、COM 字符串碎片化拼装与多阶段远控投递
* **活跃时间与地区**：2025-12-02 捕获 · 俄罗斯联邦安全局（FSB）克里米亚分支 `Gamaredon`（又名 `Aqua Blizzard` / `Primitive Bear`）· 单包实样体积 `180,667` 字节（约 176 KiB，原档案摘要标注为 171 KB / `171,787` 字节）
* **涉事软件与样本**：恶意组织 `Gamaredon`（`Aqua Blizzard` / `Primitive Bear`，家族标签 `Gamaredon-Polymorphic-VBS`）；载荷文件名 `payload.vbs`；脚本解释器 `wscript.exe`；后续关联载荷 `PteroLNK` / `PteroStew` 与 Office `Normal.dotm` 感染；硬编码 C2 与回连地址 `hxxp://107[.]189[.]19[.]48`、`hxxps://livelyfeather[.]ydqbg11598[.]workers[.]dev`；SHA-256：`28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Polymorphic-VBS_28431f09c871_28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Polymorphic-VBS_28431f09c87116ad.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：军政主题鱼叉走私与 VBS 载荷落地

* **行为序列与强迫交互**：
  1. `Gamaredon`（`Aqua Blizzard`）通过面向军政目标的 HTML 走私页面或恶意 `.lnk` 快捷方式投递并落地多态 `payload.vbs` 脚本。
  2. 脚本随即由系统脚本宿主 `wscript.exe` 启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：服务端即时多态膨胀绕过静态检测

* **行为序列与强迫交互**：
  1. 载荷采用 `Gamaredon` 服务端逐受害者即时多态引擎生成，整体体积膨胀至 `180,667` 字节。
  2. 脚本通篇使用随机英文单词搭配 3 位字母数字后缀命名变量，并大量填充无意义随机算术表达式与伪条件分支，以此破坏文件哈希特征并干扰静态关键字扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：碎片化拼装 COM 组件与 C2 回连通信

* **行为序列与强迫交互**：
  1. 脚本在运行时将敏感组件字符串按 1–2 个字符逐段累加还原（如拼接生成 `adodb`），同时调用 `createobject().createelement()` 与 `XMLHTTP` / `setRequestHeader` 构造网络请求。
  2. 完成组件初始化后直连硬编码 C2 地址 `hxxp://107[.]189[.]19[.]48` 及 `hxxps://livelyfeather[.]ydqbg11598[.]workers[.]dev`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉取 PteroLNK / PteroStew 远控并感染 U 盘与 Word 模板

* **行为序列与强迫交互**：
  1. 从 C2 下载下一阶段 `PteroLNK` / `PteroStew` 后门载荷并在受害主机落地执行。
  2. 持续驻留并自动感染接入目标主机的移动 U 盘以及本地 Microsoft Word 全局模板 `Normal.dotm`，扩大横向与持久化感染范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **全明文高多态脚本形态**：
  * 文件为全明文 VBScript，磁盘大小 `180,667` 字节（`printable_ratio=1.0`，原档案摘要亦记 `171,787` 字节）。
* **变量命名、垃圾填充与混淆取证片段**：
  * **词典变量多态**：所有变量均采用 `<随机英文词><3位字母数字>` 格式，实样中可见 `indifferentXZ3`、`miserableA2j`、`continentalGDW`、`coilG6C` 等命名。
  * **算术垃圾指令填充**：大量插入 `Int((4708 * Rnd) + 2878)` 等随机算术表达式与伪条件判断。
  * **字符串碎片化拼接**：`miserableA2j = miserableA2j + 'a' ... + 'do' ... + 'db'`（逐段拼接还原 `adodb`）。
  * **网络与对象调用特征**：脚本中可见 `coilG6C.setRequestHeader`、`createobject().createelement()` 调用，以及硬编码地址 `hxxp://107[.]189[.]19[.]48` 和 `hxxps://livelyfeather[.]ydqbg11598[.]workers[.]dev`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （原文未附外部网页报告链接，本档案依据关联事件主线及本地样本静态分析整理）
* **真实下载样本**：
  * MalwareBazaar（`SHA-256`）：[`28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c`](https://bazaar.abuse.ch/sample/28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c/)
  * 本地样本总库（原始归档）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-Polymorphic-VBS_28431f09c871_28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.zip`
  * 本地样本总库（解压载荷）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-Polymorphic-VBS_28431f09c87116ad.vbs`
