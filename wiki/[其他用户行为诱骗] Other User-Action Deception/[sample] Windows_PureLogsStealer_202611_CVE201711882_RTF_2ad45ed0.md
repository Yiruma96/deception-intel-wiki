# [sample] Windows 2026-11 PureLogsStealer 12 KB 混淆对象流 RTF 实样（2ad45ed0）

* **攻击类型**：其他用户行为诱骗（无宏 RTF 文档投递与内嵌混淆对象触发 · Initial Access / Execution）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向 Windows 办公文档接收方；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **投递文档与特征**：RTF 富文本文档（实测体积 `12,492` 字节，文件头 `{\rtf1`，无 VBA 宏；原样本档案标注归档检测名 `SecuriteInfo.com.Exploit.CVE-2017-11882.123.59741232`）
  * **内嵌结构特征**：含扩展控制字混淆组（`{\*\iYYAvSNM...}`）、超长数字控制字编码段（`{\71449458...`）及 `\object` / `\objocx` / `\objdata` / `\objupdate` 嵌套标记与尾部十六进制流；本地明文未见 URL 或密码输入控件
  * **恶意家族**：归档家族 `PureLogsStealer`（本地字节层止于混淆对象流结构，家族及特定漏洞归属依据原档案与 MalwareBazaar 情报）
  * **SHA-256**：`2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875`（ZIP 归档 SHA-256：`ada154e6945de5efc5d5451b6dd09166f0b7141eba6f2624db282e2b94b9280b`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer_2ad45ed0cef2_2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer_2ad45ed0cef22039.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：业务主题钓鱼邮件投递 12 KB 无宏 RTF 文档

* **行为序列与强迫交互**：
  1. 依据原样本档案记录，攻击者通过钓鱼邮件附带 12 KB 极简 RTF 文档投递至办公终端，借助无宏文档形态降低邮件网关及收件人对“启用宏”警告的戒心，诱导直接双击打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：办公软件自动解析混淆 `\object` / `\objdata` 对象流

* **行为序列与强迫交互**：
  1. 文档打开后无需二次确认弹窗，宿主办公软件自动解析文档中以随机控制字与可打印偏移字符混淆的 `\object`、`\objocx`、`\objdata` 及 `\objupdate` 结构。
  2. 依据原档案情报，该内嵌对象面向公式编辑器漏洞利用链（`CVE-2017-11882`）；静态层面可确认存在嵌套对象更新控制字与尾部编码对象流，因明文未见 `Equation.3` 类名或 URL，具体解码载荷需专用 RTF 对象解析器复核。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`PureLogsStealer` 部署与凭据窃密边界

* **行为序列与强迫交互**：
  1. 依据原档案情报，对象执行链在后台拉取并运行 `.NET` 窃密程序 `PureLogsStealer`，针对浏览器凭据、Cookie、加密货币钱包及 Telegram 会话实施窃取。
  2. 静态分析边界说明：本地 RTF 文件本身不包含任何假登录窗或密码输入框 UI，全链路依托文档打开自动触发静默执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **RTF 混淆控制字与内嵌对象结构锚点（核验自本地实样 `2ad45ed0...rtf`，非可执行摘要）**：

```text
Header / Size   : {\rtf1\r\r{\*\iYYAvSNM...} | 12,492 B | Zero macros, zero URLs
Obfuscation     : Asterisk unknown destination groups + large numeric control words (\71449458...)
Object Tokens   : \object2008358\objocx86474827...\objdata935758...\objupdate
Trailer         : Long hexadecimal stream ending in zero-padding (...00000000)
```

* **对抗原理与防御缓解**：
  * **对抗原理（Initial Access / Execution）**：通过 12 KB 极简无宏 RTF 与大量随机未知扩展控制字、超长数值参数混淆内嵌 `\objdata` 头部特征，在不触发“启用宏”用户交互的前提下利用文档解析引擎自动展开对象。
  * **防御缓解**：网关与终端安全引擎应对含未知扩展控制字、异常高数值控制字及 `\object` + `\objdata` + `\objupdate` 组合的外部 RTF 附件严格剥离或拦截，并限制办公进程派生异常子进程及未授权访问浏览器凭据存储。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875/](https://bazaar.abuse.ch/sample/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875/)
  * **完整 SHA-256**：`2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875`（ZIP 归档 SHA-256：`ada154e6945de5efc5d5451b6dd09166f0b7141eba6f2624db282e2b94b9280b`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer_2ad45ed0cef2_2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer_2ad45ed0cef22039.rtf`
  * **关联本地历史归档路径**：[2ad45ed0...rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2ad45ed0cef22039/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf)；[2ad45ed0...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip)
