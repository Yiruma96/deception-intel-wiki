# [sample] Windows DarkGate 127KB 畸形双扩展快捷方式 3333.png.lnk（PDF Viewer 伪装与多阶段加载实样）

* **攻击类型**：其他用户行为诱骗 · 伪装图像/文档快捷方式诱导与隐藏脚本分阶段加载（初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2024-12-15 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面终端及企业协作/邮件用户；具体受害地区、发案数与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：原档案记录交付文件名 `3333.png.lnk`（归档名 `3333.png.lnk.d`），实测体积 `127,644` 字节；LNK 内部描述字段伪装为 `PDF Viewer`，相对路径字段包含 `.\Document.pdf`
  * **恶意家族与网络指标**：情报归属 `DarkGate`；LNK 内嵌解码脚本指向 `hxxp://2[.]58[.]56[.]243/FinaFlow[.]pdf` 与 `hxxp://2[.]58[.]56[.]243/APtCHs[.]zip`（注：原档案另提及 `154[.]216[.]16[.]83`，但该地址未在本地实样解码字节中出现）
  * **SHA-256**：`b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c`（MD5：`fdd561c8fe1b41734ca405052b4a57db`；原始归档 ZIP SHA-256：`726b8d27d4837424f8ddda97171fa218808867034d9617cee38371db058764b7`，MD5：`3b88f4dc5230c2ef2ccf5855415735cc`，`1,891` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_b8a1bbd67a97_b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_b8a1bbd67a97c7be.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双扩展名图像伪装与文档注释欺骗

* **行为序列与强迫交互**：
  1. 攻击者经钓鱼邮件或协作聊天投递体积膨胀至 `127,644` 字节的快捷方式 `3333.png.lnk`，利用默认隐藏已知扩展名机制将其伪装为图像文件，并在 LNK 元数据中填入 `PDF Viewer` 与 `.\Document.pdf` 混淆真实用途。
* **真实诱骗原话 / 界面文案**：

> **【LNK 伪装交付文件名与元数据字段（核验自原档案及本地实样 UTF-16LE 字段）】**
> * `"3333.png.lnk"`（伪装图像双扩展文件名）
> * `"PDF Viewer"`（LNK 描述字段伪装文本）
> * `".\Document.pdf"` / `"FinaFlow.pdf"`（LNK 相对路径及远端诱饵 PDF 文件名）

#### 阶段 2：隐藏命令行解码与诱饵文档同步展示

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，系统调用 `C:\Windows\System32\cmd.exe` 启动隐藏窗口 PowerShell 解释器，在内存中解码内嵌 Base64 指令流。
  2. 解码逻辑同步下载诱饵文件 `FinaFlow.pdf` 并在前台打开以降低戒心，同时拉取远端压缩包 `APtCHs.zip` 至用户应用数据目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：AutoIt3 解释器加载与远控窃密边界

* **行为序列与强迫交互**：
  1. 载荷解压后调用 `AutoIt3` 运行时加载编译脚本 `script.a3x`，进入 `DarkGate` 远控与浏览器凭据窃密阶段；本实样本身属无独立登录弹窗界面的后台加载器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `b8a1bbd6...lnk`，`127,644` 字节）**：
  * **双层伪装与体积膨胀（执行 / 防御规避）**：文件头魔数 `4c00000001140200` 为标准 Windows Shell Link，体量约为常规 `.lnk` 的数十倍；通过 `.png.lnk` 文件名、描述字段 `PDF Viewer` 与尾部填充干扰人工及基于体积阈值的浅层规则。
  * **间接解码执行链**：目标指针指向系统命令解释器，参数采用隐藏窗口模式并对 Base64 编码脚本执行内存解码与远端归档落地，将实际 `AutoIt3` 载荷剥离至二阶段。
* **防御缓解措施**：对体积异常膨胀、携带 `.png.lnk`/`.pdf.lnk` 双扩展名或描述与 `cmd.exe` 目标冲突的快捷方式实施静态阻断；在终端行为侧拦截资源管理器经快捷方式派生隐藏窗口 PowerShell 外联裸 IP 拉取压缩包与 `AutoIt3` 脚本的进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c/](https://bazaar.abuse.ch/sample/b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c`（MD5：`fdd561c8fe1b41734ca405052b4a57db`；原始归档 ZIP SHA-256：`726b8d27d4837424f8ddda97171fa218808867034d9617cee38371db058764b7`，MD5：`3b88f4dc5230c2ef2ccf5855415735cc`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_b8a1bbd67a97_b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_b8a1bbd67a97c7be.lnk`
