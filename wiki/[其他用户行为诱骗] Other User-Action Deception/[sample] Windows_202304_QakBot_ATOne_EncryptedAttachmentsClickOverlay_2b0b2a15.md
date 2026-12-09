# [sample] Windows_202304_QakBot_ATOne_EncryptedAttachmentsClickOverlay_2b0b2a15（Azure 视觉按钮遮罩 OneNote 嵌套 ISO 与 CHM 加载木马）

* **攻击类型**：Windows OneNote 恶意载体投递（OneNote Visual Button Overlay · 仿冒 Azure 加密附件诱导双击触发嵌套 ISO/CHM 载荷）
* **活跃时间与地区**：2023-04-19（MalwareBazaar 首次捕获） · 具体受害地区、感染数量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体 `AT.one`（MS-ONESTORE `.one` 容器，216,626 字节，文件头 `e4525c7b8cd8a74d`） · 恶意家族 `QakBot`（情报标签 `1681731194, BB24, one, Qakbot, Quakbot`，`QakBot-OneNote-ClickOverlay`） · 内嵌镜像与载荷：`overprominentPtarmical.iso`（ISO 9660 镜像，原始路径 `Y:\distress\schoolchild\Harmonical\overprominentPtarmical.iso`，内置 HTML Help 文档 `README-JRN44.chm`） · 视觉遮罩资源：3 张 PNG 图像（含 `Windows Photo Editor 10.0.10011.16384` XMP 元数据） · 实样 SHA-256：`2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516`（MD5：`78257e7124a0c4f9b7fdef5de59bb5db`） · 原始加密归档 SHA-256：`bb37bae5d27949e0ceb6480c1d542673cab565021242dd015ebbd8ca4744fce7` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-OneNote-ClickOverlay_2b0b2a15f00c_2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-OneNote-ClickOverlay_2b0b2a15f00c6eed.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以受保护商务文档名义投递 `AT.one`

* **行为序列与强迫交互**：
  1. 攻击者将 OneNote 笔记文件命名为 `AT.one`，借商务确认或云端受保护文档主题投递给受害者，规避 Office 传统宏文档拦截。
* **真实诱骗原话 / 界面文案**：原文未披露邮件投递正文话术。

#### 阶段 2：Azure 云服务视觉遮罩与“加密附件”按钮热区诱骗

* **行为序列与强迫交互**：
  1. 用户打开 `AT.one` 后，画布呈现仿冒 Microsoft Azure 云服务的通知样式及 `ConfirmDetails_DK(Y366)` 文档标题。
  2. 样本在节点中重复 `6` 次嵌入提示语，声称“文档包含加密附件，点击下方按钮即可接收”，并将伪造按钮 PNG 图像叠放在隐藏的 `overprominentPtarmical.iso` 附件图层之上，引导用户点击或双击触发隐藏对象。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 页面标题与视觉遮罩按钮提示（实测提取自 `.one` 节点）】**
> * `"AZURE CLOUD SERVICE  ConfirmDetails_DK(Y366)"`（Azure 云服务 ConfirmDetails_DK(Y366)）
> * `"This Document contains encrypted Attachments, to receive them, Click on the button below."`（本文档包含加密附件，如需接收，请点击下方按钮。）

#### 阶段 3：挂载嵌套 ISO 镜像并运行内置 CHM 载荷

* **行为序列与强迫交互**：
  1. 用户误以为点击“解密按钮”并确认 OneNote 附件打开提示后，系统挂载隐藏的 `overprominentPtarmical.iso`（由 `OSCDIMG 2.56` 于 `2023-04-19 17:00:00` 构建）。
  2. ISO 镜像内部封装了编译后的 HTML Help 帮助文档 `README-JRN44.chm`（含 `Intercutaneous.htm`、`README-JRN44.htm` 与 `README-JRN44.hhc`），利用 Windows 系统组件 `hh.exe` 解析运行内嵌命令链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉起 `QakBot` 窃密与邮件线程劫持扩散

* **行为序列与强迫交互**：
  1. 通过嵌套容器链触发后，恶意程序在主机植入 `QakBot` 载荷，窃取系统凭据、浏览器数据与本地邮件线程信息，支撑后续自动化钓鱼扩散与勒索前哨接入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OneNote 容器叠加多层嵌套载体（ISO → CHM）特征（实测提取自 `2b0b2a15...one`，216,626 字节）**：
  * 经对解包样本字节核验确认，此前仅凭粗略特征扫描误标“直接覆盖 PE”并不准确；该 `.one` 文件实际采用 **OneNote 视觉遮罩层 + 嵌套 ISO 9660 镜像 + CHM 编译帮助文档** 的三段式无宏封装（所含 `MZ` 字节位于内嵌 PNG 图像数据段内，并非独立 PE 文件）：
```text
Container Magic  : e4525c7b8cd8a74daeb15378d02996d3 (MS-ONESTORE .one)
Visual Lure PNGs : 3 embedded PNG layers (xmp:CreatorTool = Windows Photo Editor 10.0.10011.16384)
Embedded ISO9660 : overprominentPtarmical.iso (Y:\distress\schoolchild\Harmonical\..., OSCDIMG 2.56)
Inner CHM Object : README-JRN44.chm (ITSF header, HHA Version 4.74.8702, Intercutaneous.htm)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 OneNote 样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`1681731194, BB24, one, Qakbot, Quakbot`；原始样本名 `AT.one`；捕获日期 `2023-04-19`）
  * **SHA-256（实样）**：`2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516`（MD5：`78257e7124a0c4f9b7fdef5de59bb5db`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-OneNote-ClickOverlay_2b0b2a15f00c_2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-OneNote-ClickOverlay_2b0b2a15f00c6eed.one`
  * **本地历史归档样本路径**：[2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b0b2a15f00c6eed/2b0b2a15f00c6eed533c70e89001248a0f2ba6fae5102e1443d7451a59023516.one)
