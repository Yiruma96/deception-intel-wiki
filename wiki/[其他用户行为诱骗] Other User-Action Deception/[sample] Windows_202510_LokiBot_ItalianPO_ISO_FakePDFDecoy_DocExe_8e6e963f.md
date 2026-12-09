# [sample] LokiBot 意大利语采购单虚拟光盘镜像与双层自解压载荷样本（Ordine di acquisto_(PO_109228)_doc.iso · 双扩展名可执行伪装与真假商贸 PDF 掩护 · 8e6e963f）

* **攻击类型**：其他用户行为诱骗（Windows ISO 光盘镜像 MotW 规避 + 双扩展名可执行文件伪装与嵌套 WinRAR SFX 静默自解压执行 / ISO Container + Double-Extension Masquerade + Nested SFX Dropper） · 以意大利语采购单命名的 `.iso` 光盘镜像（`1,333,248` 字节）诱导用户挂载为虚拟光驱并双击唯一根目录可执行文件 `ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`，触发两级静音自解压同时弹出商贸图片与真实意大利语采购/发票 PDF 转移视线，后台并行拉起两枚 .NET 载荷（归档情报标记为 `LokiBot` / `AgentTesla` 凭据窃密类家族）
* **活跃时间与地区**：2025-10-02 首次捕获（MalwareBazaar 归档） · 面向意大利商贸企业及 Windows 桌面用户（MalwareBazaar 情报标签含 `Spam-ITA`、`PO109228`、`Lokibot`、`AgentTesla`、`bot6670375909`）；实际感染规模与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **外层镜像载体**：`Ordine di acquisto_(PO_109228)_doc.iso`（ISO-9660 + Joliet 光盘镜像，`1,333,248` 字节，卷标 `Ordine di acquisto_(PO_109228)_d`，无签名证书）
  * **镜像内层自解压体**：`ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`（Joliet 文件名 `Ordine di acquisto_(PO_109228)_doc.exe`，`1,270,246` 字节，WinRAR ZIP SFX `sfxzip.exe`，清单 `level="asInvoker"`）
  * **内嵌两级自解压条目（本地静态解包实测）**：
    * 一级 SFX 内含：`image002.jpg`（`172,316` 字节，意大利食品展会签名横幅图）、`image003.png`（`46,093` 字节，食品认证标识条图）、`Ordine_01.pdf`（`91,485` 字节，`mPDF 5.6` 生成于 `2025-10-01`）、`Oct1.exe`（`352,768` 字节，.NET 4.5 可执行体，PDB `Oct1.pdb`，SHA-256：`c90da9b8bc7cb2d12f3aefa424696076135febd15f3c62919861cf67cfbcf9c4`）、`PO_1072.exe`（`701,298` 字节，第二级 WinRAR ZIP SFX，SHA-256：`e8d4cd03450bee6fa32028e4e4e0e415d4c4bbfcb349e77170cd983226666820`）
    * 二级 `PO_1072.exe` 内含：`Ordine_01.pdf`（`91,485` 字节）、`Fattura_Berner_1483470414_del 30.09.2025.PDF`（`51,510` 字节，`SAP NetWeaver 750` / `Form YSDA01450_MRL_17 IT` 生成的意大利语发票 PDF，SHA-256：`081a7408eeb33f2a589edf5e74cfd0465939715d19a4e5f8a510f55434dda062`）、`Lk.exe`（`349,184` 字节，.NET 可执行体，同源 PDB `Oct1.pdb`，含 `DESCryptoServiceProvider` 加密解密引用，SHA-256：`5aa774e9545c8b8ce704219aeb374be885ec8533eaa8562db4ad5118917582be`）
  * **恶意家族与归属标签**：`LokiBot-ISO-Container`（MalwareBazaar 标签：`AgentTesla, bot6670375909, iso, Lokibot, PO109228, Spam-ITA`；注：镜像明文未直接出现 `LokiBot` 字样，家族归因源自归档情报标签）
  * **SHA-256**：`8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LokiBot-ISO-Container_8e6e963f6859_8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LokiBot-ISO-Container_8e6e963f685974c7.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以意大利语采购订单 `.iso` 镜像投递并借助虚拟光驱绕过 MotW

* **行为序列与强迫交互**：
  1. 攻击者以意大利语商贸采购单为主题投递光盘镜像附件 `Ordine di acquisto_(PO_109228)_doc.iso`（`1,333,248` 字节，对应标签 `Spam-ITA`、`PO109228`）。
  2. 受害者在 Windows 10/11 资源管理器双击 `.iso` 后，系统自动将其挂载为虚拟光驱；镜像内封装的可执行程序因处于虚拟光盘只读介质中，不直接携带浏览器下载产生的 Mark-of-the-Web（MotW）拦截告警属性。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文话术。

#### 阶段 2：利用 `_DOC.EXE` 双语义后缀与免 UAC 清单诱导双击虚拟光驱内文件

* **行为序列与强迫交互**：
  1. 挂载后的虚拟光驱根目录仅陈列唯一文件 `ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`（Joliet 显示为 `Ordine di acquisto_(PO_109228)_doc.exe`），利用「采购单编号 + `_DOC`」命名在视觉上伪装成采购订单文档（若系统隐藏已知文件扩展名，用户直接看到 `..._DOC`）。
  2. 该程序嵌入 `level="asInvoker"` 清单，用户双击运行时不会弹出 UAC 提权确认框，使后续自解压流程在当前用户权限下无缝触发。
* **真实诱骗原话 / 界面文案**：

> **【虚拟光驱卷标与伪装文件命名（静态提取自镜像目录表）】**
> * `"Ordine di acquisto_(PO_109228)_doc.iso"` / `"Ordine di acquisto_(PO_109228)_doc.exe"`（意大利语：“采购订单_(PO_109228)_文档”）

#### 阶段 3：双层 WinRAR SFX 静默自解压并连续弹出图片与真实商贸 PDF 掩护视线

* **行为序列与强迫交互**：
  1. `ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`（WinRAR ZIP SFX，`Silent=1`、`Overwrite=1`）静默解压后，按 `Setup=` 指令顺序先打开食品展会与认证标识图片 `image002.jpg` 与 `image003.png`，随即运行第二级自解压体 `PO_1072.exe` 与第一枚 .NET 载荷 `Oct1.exe`。
  2. 第二级 `PO_1072.exe` 同样配置 `Silent=1`、`Overwrite=1`，静默释放并打开两份真实格式的意大利语商贸 PDF——`Ordine_01.pdf` 与 `Fattura_Berner_1483470414_del 30.09.2025.PDF`（含真实 SAP NetWeaver 发票表单标识），让受害者误以为自己确实打开了供应商订单及配套发票。
* **真实诱骗原话 / 界面文案**：

> **【嵌入式商贸视觉诱饵与真实发票命名（静态提取自 SFX 内嵌文件）】**
> * 诱饵图片 `image002.jpg` 版面文字：`"Looking forward to meeting you! Cologne OCT 4-8, 2025 HALL 5.1 - BOOTH A031-B032 / Chicago NOV 16-18, 2025 HALL 1 - BOOTH 1847"`（英语，食品展会邮件签名横幅：“期待与您会面！科隆 2025年10月4-8日 / 芝加哥 2025年11月16-18日”）
> * 诱饵 PDF 命名：`"Ordine_01.pdf"`（意大利语：“订单_01.pdf”）；`"Fattura_Berner_1483470414_del 30.09.2025.PDF"`（意大利语：“Berner 发票 1483470414 日期 2025.09.30”）

#### 阶段 4：后台并行执行两枚 .NET 加密载荷实施凭据窃密

* **行为序列与强迫交互**：
  1. 在前台图片与 PDF 文档展示期间，两级自解压脚本同步启动 `Oct1.exe`（`352,768` 字节）与 `Lk.exe`（`349,184` 字节）。
  2. 两枚可执行体均为 .NET Framework 4.5 编译产物且共用 `Oct1.pdb` 路径，内部均包含 `ICryptoTransform`（`Lk.exe` 明确调用 `DESCryptoServiceProvider`）解密例程，在内存解密并运行二阶段窃密逻辑；依据原有样本档案及 MalwareBazaar 情报归属，该投递链用于释放 `LokiBot` / `AgentTesla` 等凭据窃密木马收割终端浏览器、FTP、SSH 与邮件客户端凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三层嵌套容器结构（实样 `8e6e963f...iso`，1,333,248 字节）**：
  * **ISO-9660 / Joliet 镜像层**：根目录仅含单一文件 `ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE`（LBA 30，`1,270,246` 字节），未配置代码签名证书。
  * **WinRAR ZIP SFX 配置段（静态提取自一级 `DOC.EXE` 与二级 `PO_1072.exe` 尾部注释区）**：

```text
[一级 SFX: ORDINE DI ACQUISTO_(PO_109228)_DOC.EXE (sfxzip32)]
;The comment below contains SFX script commands
Setup=image002.jpg
Setup=image003.png
Setup=PO_1072.exe
Setup=Oct1.exe
Silent=1
Overwrite=1

[二级 SFX: PO_1072.exe (sfxzip32)]
;The comment below contains SFX script commands
Setup=Ordine_01.pdf
Setup="Fattura_Berner_1483470414_del 30.09.2025.PDF"
Setup=Lk.exe
Silent=1
Overwrite=1
```

* **静态逆向特征**：通过将真实商贸图片与 `SAP NetWeaver 750` 发票 PDF 隐藏在第二级自解压包中，规避对光盘镜像根目录单层扫描的直观识别，同时以真实业务单据呈现掩盖 `Oct1.exe` 与 `Lk.exe` 的无提示执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `LokiBot-ISO-Container_8e6e963f685974c7.iso` 静态解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d/](https://bazaar.abuse.ch/sample/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d/)（来源池：`live_malwarebazaar`；原档案记录原始文件名 `Ordine di acquisto_(PO_109228)_doc.iso`）
  * **SHA-256**：`8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LokiBot-ISO-Container_8e6e963f6859_8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LokiBot-ISO-Container_8e6e963f685974c7.iso`
  * **关联本地历史归档路径**：[8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e6e963f685974c7/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.iso)；[8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8e6e963f685974c732bd7613002069e4a69ffce003d24be73012eff110facc9d.zip)
