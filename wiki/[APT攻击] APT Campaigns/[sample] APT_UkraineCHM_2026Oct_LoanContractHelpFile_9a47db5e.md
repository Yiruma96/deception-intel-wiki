# [sample] 乌克兰定向编译帮助文档 Zayava-pro-vyznachennya-obsyagu.chm（ITSF 容器伪装借款合同范本实样）

* **攻击类型**：APT 定向鱼叉投递 · 滥用 Windows 编译 HTML 帮助容器（`.chm` / `ITSF`）伪装乌克兰语政务声明与借款合同范本诱骗双击
* **活跃时间与地区**：2026-10-12（首次捕获/归档） · 面向乌克兰语目标定向投递 · 归属家族标签 `Ukraine-CHM-SpearPhish`（原归档关联至 UAC-0050 乌克兰政务与财务催缴钓鱼活动序列） · 原文未披露具体发案数量与感染规模
* **涉事软件与样本**：伪装附件 `Zayava-pro-vyznachennya-obsyagu.chm`（乌克兰语意为「关于确定范围的声明」，441,664 字节，标准 `ITSF` 压缩容器） · 内部目录条目 `/zrazok-dogovoru-pozyky.html`（乌克兰语意为「借款合同范本」） · 宿主解析程序 Windows 原生 HTML 帮助查看器 `hh.exe` · SHA-256：`9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543`（归档记录标注加密包 SHA-256：`21bab8bcb652fe23c129fbb72a6ac3e9917bd42bf674ffeca112d5271f48bf0e`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Ukraine-CHM-SpearPhish_9a47db5e7fed_9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Ukraine-CHM-SpearPhish_9a47db5e7fed418d.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充乌克兰政务与合同文档投递 `.chm` 压缩帮助容器

* **行为序列与强迫交互**：
  1. 攻击者将恶意编译的 HTML 帮助文件命名为乌克兰语正式申报材料名称 `Zayava-pro-vyznachennya-obsyagu.chm`（「关于确定范围的声明」，共 441,664 字节），以常规文件或加密压缩包形式向乌克兰相关目标投递。
  2. 该容器以标准 `ITSF` 格式封装，其正文资源位于 `/Storage/MSCompressed/Content` 的 `LZX` 压缩流内，使仅扫描未解压明文的传统邮件网关无法直接读取内部页面内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击经 `hh.exe` 展示伪装借款合同范本并触发潜在执行链

* **行为序列与强迫交互**：
  1. 受害者双击打开 `Zayava-pro-vyznachennya-obsyagu.chm` 后，Windows 系统默认调用原生帮助查看器 `hh.exe` 解压并渲染内部打包的 `/zrazok-dogovoru-pozyky.html`（「借款合同范本」）等网页内容，利用正常法律合同界面降低受害者警惕。
  2. 注：本单包实样的未压缩目录头可确证 `ITSF` 容器结构及 `/zrazok-dogovoru-pozyky.html` 诱饵页面条目，但其 `LZX` 压缩流内部的具体脚本或 `hh.exe` 后续派生命令在未完成流解压与动态运行前尚属静态分析边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ITSF (CHM) 容器头与未压缩目录条目实证（实样 `9a47db5e...chm`，441,664 字节）**：
  * 文件头魔数为 `49 54 53 46`（`ITSF`），未压缩的内部路径目录表直接暴露了乌克兰语诱饵文档与 LZX 压缩存储结构：
```text
文件头魔数   : 49 54 53 46 (ITSF, 总大小 441,664 字节)
核心页面条目 : /zrazok-dogovoru-pozyky.html (借款合同范本)
压缩存储节点 : /Storage/MSCompressed/Content
               /Storage/MSCompressed/ControlData
               /Storage/MSCompressed/Transform/List
```
* **静态对抗与分析边界特征**：
  * **业务文书与帮助容器的格式错配**：以政务申报书（`Zayava...`）和借款合同范本（`zrazok-dogovoru-pozyky.html`）为语义诱饵，却封装在软件帮助文档格式 `.chm` 中，利用用户对系统原生图标和双扩展/陌生后缀的认知盲区诱导打开。
  * **LZX 压缩流遮蔽内嵌脚本**：所有 HTML 正文与潜在控制逻辑均位于 `MSCompressed/Content` 的 LZX 压缩流中，未集成 `ITSF/LZX` 解压器的静态正则引擎无法直接捕获内部外链或脚本指令。
  * **分析边界说明**：本次静态核验确认了 441,664 字节的 `ITSF` 容器头部及 `/zrazok-dogovoru-pozyky.html` 目录条目；由于 LZX 压缩流未展开且样本未在沙箱执行，内部具体触发机制与关联 `UAC-0050` / `Remcos` 载荷归属待解包或动态运行进一步实证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马.md`）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live_2026` · SHA-256：`9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Ukraine-CHM-SpearPhish_9a47db5e7fed_9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Ukraine-CHM-SpearPhish_9a47db5e7fed418d.chm`
