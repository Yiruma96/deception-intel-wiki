# [sample] Windows_202611_RemcosRAT_Niceworking_IEEmulateIE8_WhitespacePaddedVBS_HTA_80471f05（2026-11-26 兼容模式 HTA 载荷 niceworking.hta：IE=EmulateIE8 降级与 277 空格拉伸混淆实样）

* **攻击类型**：其他用户行为诱骗 · HTA IE8 兼容降级、超长空白拉伸混淆与隐藏 PowerShell 远程投递（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-26 首次捕获（MalwareBazaar 归档，标签 `hta, RemcosRAT`） · 面向 Windows 桌面终端；具体受害地区分布、感染规模与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `niceworking.hta`（纯文本 HTML/HTA 载荷，体积 `16,805` 字节） · 恶意家族标注 `RemcosRAT` / `RemcosRAT-EmulateIE8-HTA` · 远端二阶段载荷地址与落盘路径（已去活）：`hxxp://204[.]44[.]93[.]71/23/greatofficer[.]jS` -> `%APPDATA%\greatofficer[.]jS` · 样本 SHA-256：`80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1`（加密归档 ZIP SHA-256：`26eeb0ba989a55cbc0e4a764fa460c14c2f3a54bad41b4e1688b3cdf6130ecbe`，体积 `1,202` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-EmulateIE8-HTA_80471f058c53_80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-EmulateIE8-HTA_80471f058c53e11a.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：HTA 载体投递与 `IE=EmulateIE8` 引擎降级

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者通过邮件链接或社工投递诱导受害者运行 `niceworking.hta`（`16,805` 字节），调用 Windows `mshta.exe` 宿主解析执行。
  2. 文件顶部声明 `<meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8" >` 强制降级文档兼容模式以唤醒 VBScript 解析器，主体无任何可视化界面或密码框诱饵。
* **真实诱骗原话 / 界面文案**：原文未披露前置邮件或网页诱导话术（样本内仅含脚本逻辑，无前台提示文本）。

#### 阶段 2：277 空格拉伸与超长随机标识符规避静态扫描

* **行为序列与强迫交互**：
  1. `<SCript LAnguage="vBSCRIpT">` 块内采用大小写混写，并在 `Dim` 与 120 余字符的随机变量名（`fOeguVZODlQqjTFSZuxC...`）之间插入实测达 **277 个连续空格**（辅以大量空白行/制表符），破坏固定长度滑窗与行级正则检测。
  2. 脚本经 `ChrW(&H...)` 拼装对象名后调用 `WScript.Shell`，执行混合大小写隐藏命令 `pOweRShElL.ExE -ex bypasS -NOp ... -eC` 并通过 `sElf.ClOsE` 自关闭窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉取 `greatofficer.jS` 落盘 `%APPDATA%` 并部署 `RemcosRAT`

* **行为序列与强迫交互**：
  1. 解码后的 `-eC` Base64 指令从 `hxxp://204[.]44[.]93[.]71/23/greatofficer[.]jS` 下载二阶段 JScript 载荷至 `%APPDATA%\greatofficer[.]jS` 并立即调起执行。
  2. 依据 MalwareBazaar 情报归属，后续用于植入 `RemcosRAT` 实现远程主机控制；注：本地 `.hta` 实样仅含第一阶段下载链，远端 `.jS` 本体未随单包落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **超长空白拉伸与同族模板结构锚点（提取自本地实样 `80471f05...hta`，16,805 字节）**：
  * 该样本与同周 `a53cc0ad` 属于同一自动化生成器变种，将制表符填充替换为 `277` 空格拉伸并更换了远端投递路径（以下仅展示去活后的结构摘要）：

```text
Header      : <!DOCTYPE html> + <meta http-equiv="X-UA-Compatible" content="IE=EmulateIE8" >
Padding/Var : <SCript LAnguage="vBSCRIpT"> -> Dim <277空格> fOeguVZODlQqjTFSZux...
Host Shell  : "scRiPt.sHelL" -> pOweRShElL.ExE -ex bypasS -NOp -w 1 -eC <504字符Base64>
Decoded -eC : 下载 hxxp://204[.]44[.]93[.]71/23/greatofficer[.]jS 至 %APPDATA%\greatofficer[.]jS 并执行
Cleanup     : = noThINg / sElf.ClOsE
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过极长连续空格拉伸关键字间距、随机超长标识符与 Base64 编码隐藏真实恶意指令，并借 `EmulateIE8` 重新激活废弃的 VBScript 引擎。
  * **防御缓解措施**：静态检测引擎应对 HTML/HTA 脚本执行空白折叠与大小写归一化后再匹配 `EmulateIE8` + `vbscript` 特征；运行时需对 `mshta.exe` 派生带 `-ec`/`-eC` 参数的隐藏 PowerShell 链条实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1/](https://bazaar.abuse.ch/sample/80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1/)
  * **完整 SHA-256**：`80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1`（`16,805` 字节；加密归档 ZIP SHA-256：`26eeb0ba989a55cbc0e4a764fa460c14c2f3a54bad41b4e1688b3cdf6130ecbe`，体积 `1,202` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-EmulateIE8-HTA_80471f058c53_80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-EmulateIE8-HTA_80471f058c53e11a.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\80471f058c53e11a\80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\80471f058c53e11aa44ebdcd1dfe9c91d946bac64cac2091d7b81bb6e1332ed1.zip`
