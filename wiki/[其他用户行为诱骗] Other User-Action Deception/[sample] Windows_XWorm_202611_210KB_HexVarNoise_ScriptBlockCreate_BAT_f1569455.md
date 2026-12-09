# [sample] Windows 2026-11 XWorm 210KB 十六进制变量混淆批处理（ScriptBlock::Create 无文件执行 + 调试残迹实样 · f1569455）

* **攻击类型**：其他用户行为诱骗（批处理加载器投递、高噪混淆与内存无文件执行 / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`） · 面向 Windows 桌面终端；具体受害地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本载体与命名**：本地实样为 `215,967` 字节（约 210.9 KiB）ASCII 批处理脚本（`4,154` 行，首行 `@echo off`；原归档记录交付名 `f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bin`；外层归档 ZIP SHA-256：`a9ff7246ac9431580cd0fcb4cd3afa0c6fd7e8d2f886aaf83e28c5646cd588c2`）
  * **恶意家族归属**：`XWorm`（依据原档案与 MalwareBazaar 情报归属；注：本地可见明文字节中未见硬编码 `XWorm` 标识或外联 URL，尾部显式写入调试日志 `%USERPROFILE%\stub_ran.txt`）
  * **混淆与执行特征**：前段堆砌大量十六进制伪随机环境变量赋值与冗余算术指令；尾部 PowerShell 执行字节数组异或解码后，通过字符串拼接反射调用 `ScriptBlock::Create` 实现内存编译执行，并遗留 `stub decoded len=` / `create_err:` 测试调试桩
  * **SHA-256**：`f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_f1569455e60a_f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_f1569455e60aa562.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以归档脚本投递批处理加载器

* **行为序列与强迫交互**：
  1. 攻击者将经过免杀壳封装的约 210 KB 批处理加载器随钓鱼归档或下载链投递至目标 Windows 终端，诱导用户点击执行。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或面向用户的界面诱导文案（脚本自身不含图形弹窗或密码输入框）。

#### 阶段 2：海量十六进制环境变量与条件算术噪音抗静态扫描

* **行为序列与强迫交互**：
  1. 脚本启动后在头中部连续执行数千行伪随机十六进制环境变量赋值（如 `set _VWUDNJYLLW6390=powershell`、`set _bfyEWqzEpFSC=D680EF1962111DC7`）、`set /a` 算术填充与静默重定向。
  2. 大规模无效控制流与伪环境变量旨在稀释脚本熵特征及静态签名密度，同时在逻辑尾部转入真正的 PowerShell 解码流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：异或还原内存载荷并反射调用 `ScriptBlock::Create` 执行

* **行为序列与强迫交互**：
  1. PowerShell 例程对嵌入字节数组进行逐字节异或运算并转码为 UTF-8 明文载荷。
  2. 为规避常见针对 `IEX` / `Invoke-Expression` 的关键字检测，脚本改用字符串拆分拼接反射定位 `System.Management.Automation.ScriptBlock` 类型并在内存直接编译执行，期间同时向 `%USERPROFILE%\stub_ran.txt` 追加调试长度与报错日志。
  3. 静态分析边界说明：本地样本可见字节仅证实上述批处理混淆与无文件调度骨架，被异或加密的二阶段载荷及实际 C2 地址未在未解密文本中直接显现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报归属的 `XWorm` 远控与凭据窃取

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，内存展开后的 `XWorm` 主体在终端窃取浏览器密码、剪贴板内容及 Discord/Telegram 会话令牌并维持远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **十六进制环境变量填充与无文件反射执行结构（提取自本地实样 `f1569455...bat`，`215,967` 字节）**：
  * **核心对抗原理**：通过数千行无实质影响的批处理变量赋值隐藏关键执行逻辑，并在尾部以类型字符串拆分拼接（`'System.Management.Automation.Scr'+'iptBlock'`）绕过常规表达式调用关键词监控；遗留的 `stub_ran.txt` 调试输出表明免杀壳生成器处于开发测试阶段即投入分发。

```text
Format & Size   : ASCII Batch Script (@echo off) | 215,967 bytes | 4,154 lines
Noise Layer     : Thousands of random hex env assignments + set /a arithmetic chaff
Decode & Exec   : Byte-array XOR + UTF-8 decode -> split type reflection -> ScriptBlock::Create
Debug Artifact  : Appends "stub decoded len=..." / "create_err: ..." to %USERPROFILE%\stub_ran.txt
```

* **防御缓解**：在网关和静态扫描器中对包含异常比例随机变量定义及拆分拼接 `ScriptBlock` 反射调用的批处理脚本重点拦截；主机层依托 AMSI 与脚本块日志监控内存动态编译行为，并阻断由用户目录批处理触发的隐藏 PowerShell 无文件执行流。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `XWorm_f1569455e60aa562.bat` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b/](https://bazaar.abuse.ch/sample/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b/)（来源池：`live_malwarebazaar`；原档案记录交付名 `f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bin`）
  * **SHA-256**：`f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b`（加密归档 ZIP SHA-256：`a9ff7246ac9431580cd0fcb4cd3afa0c6fd7e8d2f886aaf83e28c5646cd588c2`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_f1569455e60a_f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_f1569455e60aa562.bat`
  * **关联本地历史归档路径**：[f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1569455e60aa562/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat)；[f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip)
