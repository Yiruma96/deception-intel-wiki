# [sample] Windows 2026-11 Mispadu（DOC-9CQC87.vbs 伪造微软更新助手头与 `.sct` 脚本件静默加载器 · e6832534）

* **攻击类型**：其他用户行为诱骗（伪造微软版权头掩护的 WSH 脚本投递与远程脚本件执行 · Execution / Defense Evasion） · 以税务/发票风格文件名诱导触发未签名 `.vbs`，顶部伪造微软更新助手版权注释并结合字符串反转与数值偏移解码拉取远程 `.sct`，再通过 `regsvr32` + `scrobj.dll` 代理执行下游载荷
* **活跃时间与地区**：2026-11-21 首次捕获（MalwareBazaar 归档） · 情报标签指向拉美及西班牙银行木马生态（`Mispadu`）；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原始交付名 `DOC-9CQC87.vbs`（Windows VBScript 明文脚本，`3,653` 字节，共 `123` 行，文件头魔数 `0x27203d3d`，无数字签名）
  * **归档家族与标签**：`Mispadu-LATAM-Banker`（MalwareBazaar 标签：`Mispadu, vbs`；本地实样静态边界仅涵盖阶段一加载器，不含银行全屏覆盖或密码输入界面）
  * **内嵌网络与落盘指标（已去活）**：二阶段载荷地址 `hxxps://doc[.]pdf-unico[.]lat/d/abpod6?r=330767F45595`；本地落地路径 `%TEMP%\t481799.sct`；伪造请求头 `User-Agent: Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 6.1)`
  * **SHA-256**：`e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Mispadu-LATAM-Banker_e683253477ca_e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Mispadu-LATAM-Banker_e683253477ca1b9b.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文档编号脚本投递与伪造微软更新头伪装

* **行为序列与强迫交互**：
  1. 攻击者以单据编号风格的 `DOC-9CQC87.vbs` 作为社工投递载体，诱导目标用户在附件或下载目录中双击打开。
  2. 脚本前 5 行直接嵌入伪造的微软 Windows Update 服务辅助组件版本与版权注释，并通篇穿插 `' Configuration module`、`' Microsoft compatibility layer` 等良性运维注释以误导人工初筛及静态文本规则。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造微软版权与组件标识注释（核验自实样第 1–5 行）】**
> * `"Windows Update Service Helper / Version 16.0.396 / (c) Microsoft Corporation. All rights reserved."`（英语，伪造微软更新服务辅助工具版本与版权声明：“Windows 更新服务助手 / 版本 16.0.396 / (c) 微软公司。保留所有权利。”）

#### 阶段 2：编码混淆解码与远程脚本件（`.sct`）静默拉取

* **行为序列与强迫交互**：
  1. 受害者双击运行后，`wscript.exe` 跳过多处空循环与恒假分支干扰，调用字符偏移还原与字符串反转辅助例程，在运行期动态拼装 COM 组件名与载荷地址。
  2. 脚本构造 HTTP 客户端向 `hxxps://doc[.]pdf-unico[.]lat/d/abpod6?r=330767F45595` 发起请求，校验响应状态码为 `200` 后，借助二进制流写入临时脚本件 `%TEMP%\t481799.sct`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默执行，脚本内无弹窗或网页交互文案）。

#### 阶段 3：白工具代理执行与下游窃密边界

* **行为序列与强迫交互**：
  1. 落盘完成后，脚本通过反转字符串还原系统白工具命令行参数，以静默无提示方式调用 `regsvr32` 加载 `scrobj.dll` 解析执行 `%TEMP%\t481799.sct`。
  2. 静态分析边界说明：依据 MalwareBazaar 情报归档，该链条最终关联 `Mispadu` 拉美银行木马；但本地 `3,653` 字节 `.vbs` 实样内不含任何浏览器窗口监测代码、银行覆盖界面或密码框，下游载荷行为位于远端 `.sct` 及其后续阶段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪造微软版权注释头（核验自本地解包实样 `e6832534...vbs` 第 1–5 行）**：

```vbscript
' =====================================================
' Windows Update Service Helper
' Version 16.0.396
' (c) Microsoft Corporation. All rights reserved.
' =====================================================
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Defense Evasion）**：综合采用“微软版权注释伪装 + 空循环死代码 + 整数偏移/字符串反转隐藏敏感 COM 对象与 `regsvr32`/`scrobj.dll` 参数”的三层静态规避架构，将真实网络请求与代理执行链从明文文本扫描中剥离。
  * **防御缓解措施**：受限管控非签名 `.vbs` 关联 WSH 执行；静态规则应在剥离注释与无副作用循环后重点识别数值数组减法解码与反转关键系统工具字串的模式，终端侧阻断 `wscript.exe` 派生 `regsvr32` 加载临时目录 `.sct` 脚本件的代理执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `Mispadu-LATAM-Banker_e683253477ca1b9b.vbs` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192/](https://bazaar.abuse.ch/sample/e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192/)
  * **SHA-256**：`e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Mispadu-LATAM-Banker_e683253477ca_e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Mispadu-LATAM-Banker_e683253477ca1b9b.vbs`
