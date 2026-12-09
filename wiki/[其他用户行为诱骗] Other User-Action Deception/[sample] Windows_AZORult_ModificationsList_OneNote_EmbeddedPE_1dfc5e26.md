# [sample] Windows AZORult OneNote 陷阱：项目变更清单 `.one` 笔记直嵌原生 VB6 PE 窃密实样（1dfc5e26）

* **攻击类型**：其他用户行为诱骗 · OneNote 文档社工投递、图文遮罩双击诱导与内嵌原生 PE 窃密载荷执行（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2024-09-02 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；容器内页眉时间记录 `Monday, September 2, 2024 9:14 AM`） · 面向 Windows 办公桌面环境；具体发案数、感染量与波及地区未披露
* **涉事软件与样本**：原档案记录投递文件名 `Modifications_List.one`（Microsoft OneNote 容器，实测体积 `1,115,112` 字节，文件头魔数 `0xe4525c7b8cd8a74d`） · 恶意家族情报标注 `AZORult`（注：本地静态检验显示偏移 `20,820` 处直接内嵌原生 32 位 VB6 PE 可执行体，内部元数据记录 `C:\Users\Administrator\Desktop\Notes\Notes.pif`，依赖 `MSVBVM60.DLL` / `VBA6.DLL` / `KERNEL32.DLL` 等，未含明文 `AZORult` 字符串或硬编码 C2 URL） · 样本 SHA-256：`1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd`（MD5：`1c8b5bc446ce36fadff5ee444c0d7085`；加密归档 ZIP SHA-256：`715ab2cd6c1a47067b67363cea3b8187e910c2e0012119461f8054e8b11d2232`，MD5：`8a922d7aa9b98388226d5e9d268d75d3`，体积 `929,391` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AZORult_1dfc5e26c8fc_1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AZORult_1dfc5e26c8fc4d0b.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：项目变更清单 OneNote 文档附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者向受害者投递命名为 `Modifications_List.one` 的 OneNote 笔记文件，以“项目变更清单”业务主题规避邮件网关对 `.exe`、宏文档等传统高危附件的直接拦截。
  2. OneNote 文档由微软官方程序默认关联打开，不依赖 Office VBA 宏即可加载内嵌对象。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录以项目变更清单命名投递 OneNote 附件：`"Modifications_List.one"`（英语：“修改/变更清单.one”）。

#### 阶段 2：笔记页面破损图片遮罩诱导双击嵌入文件

* **行为序列与强迫交互**：
  1. 用户打开 `.one` 文件后，笔记页面呈现日期抬头（`Monday, September 2, 2024` / `9:14 AM`），并在画布中嵌入一张 `5,050` 字节 PNG 诱饵图（偏移 `11,892`），伪装成无法正常加载的图片提示框。
  2. 诱饵图片下方叠加隐藏内嵌文件对象（引用原路径 `C:\Users\Administrator\Desktop\Notes\Notes.pif` 及文件图标 PNG），诱导受害者按图片文案双击“重新加载”，实际触发 OneNote 打开内嵌可执行体。
* **真实诱骗原话 / 界面文案**：

> **【内嵌诱饵图片提示文案（提取自本地 `.one` 实样偏移 `11,892` 处 PNG）】**
> * `"This image cannot currently be displayed. Double click icon to reload"`（英语：“当前无法显示此图片。双击图标以重新加载”）

#### 阶段 3：OneNote 释放运行内嵌 VB6 原生 PE 载荷

* **行为序列与强迫交互**：
  1. 受害者双击并忽略 OneNote 弹出的打开内嵌文件风险确认后，宿主程序释放内嵌于容器偏移 `20,820` 处的完整 32 位 Windows PE 可执行体（标准 `MZ\x90\x00` 与 `PE\x00\x00` 签名，含 `.text`/`.rdata`/`.data`/`.rsrc` 四节）。
  2. 静态导入与字符串显示该载荷基于 Visual Basic 6 运行时（`MSVBVM60.DLL`、`VBA6.DLL`、`VB5!6&VB6DE.DLL`）构建，调用 `KERNEL32.DLL`、`VirtualAlloc`、`CryptDeriveKey` 及 WMI 查询（`winmgmts:\\.\root\cimv2` / `Win32_ComputerSystem`）完成内存分配与后续载荷展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的凭据与钱包窃密归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案归因，该 OneNote 投递链最终执行 `AZORult` 窃密木马，针对目标主机浏览器保存密码、浏览历史、桌面敏感文件及加密货币钱包实施采集。
  2. 静态边界说明：`.one` 容器与内嵌 PE 静态字符串中除 Adobe XMP/W3C/IEC 图像元数据命名空间外未见明文 C2 URL，亦无网页登录框或假密码弹窗；实际外联与窃密行为封装于 VB6 编译载荷执行期解码逻辑中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OneNote 容器内嵌 PE 结构摘要（提取自 `AZORult_1dfc5e26c8fc4d0b.one`，`1,115,112` 字节）**：

```text
Offset 0x000000 : e4 52 5c 7b 8c d8 a7 4d ... (Microsoft OneNote 容器魔数)
Metadata (UTF16): PageDateTime "Monday, September 2, 2024 9:14 AM" | "Notes.pif"
Offset 0x002E74 : 89 50 4E 47 (5,050 B PNG 诱饵图: "This image cannot currently be displayed. Double click icon to reload")
Offset 0x005154 : 4D 5A 90 00 ... (e_lfanew=0x80 -> PE\x00\x00, 4 节: .text/.rdata/.data/.rsrc)
PE Imports/Refs : MSVBVM60.DLL | VBA6.DLL | KERNEL32.DLL | VirtualAlloc | CryptDeriveKey | Win32_ComputerSystem
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：利用 OneNote 原生允许嵌入任意文件对象且不受 Office VBA 宏策略限制的特性，将 PE 可执行载荷伪装在“图片加载失败需双击重载”的视觉遮罩之下，借助社工交互完成无宏代码执行。
  * **防御缓解措施**：静态网关与内容检测应对 `.one` 容器内部扫描嵌入的 `MZ` PE 签名及 `.exe`/`.pif`/`.vbs`/`.bat` 等高危文件扩展名引用；终端侧阻断 `ONENOTE.EXE` 向临时目录释放并派生运行未知可执行文件或脚本宿主进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `.one` 实样静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd/](https://bazaar.abuse.ch/sample/1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd/)（来源池：`live_malwarebazaar` · 原档案记录交付名：`Modifications_List.one`）
  * **完整 SHA-256 与校验**：解包 `.one` SHA-256 `1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd`（MD5：`1c8b5bc446ce36fadff5ee444c0d7085`，`1,115,112` 字节）；原始加密归档 ZIP SHA-256 `715ab2cd6c1a47067b67363cea3b8187e910c2e0012119461f8054e8b11d2232`（MD5：`8a922d7aa9b98388226d5e9d268d75d3`，`929,391` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AZORult_1dfc5e26c8fc_1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AZORult_1dfc5e26c8fc4d0b.one`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dfc5e26c8fc4d0b\1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.one`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1dfc5e26c8fc4d0b\1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip`
