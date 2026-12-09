# [sample] RemcosRAT 假银行汇款回单双扩展名与死代码跳转批处理样本（Maybank_PaymentAdviceCopy.pdf.bat · ea691f48）

* **攻击类型**：Windows 双扩展名附件伪装与混淆批处理投递 · 假系统诊断演示代码块跳转（`goto`）掩护多段变量重构 PowerShell 执行
* **活跃时间与地区**：2026-12-01（MalwareBazaar 归档首次捕获） · 瞄准马来西亚银行（Maybank）商业场景目标 · 具体受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：原始归档文件名 `Maybank_PaymentAdviceCopy.pdf.bat`（30,914 字节，928 行） · 情报归属家族 `RemcosRAT` · 冒用机构 `Maybank`（马来亚银行） · 内嵌伪装控制台段落 `System Diagnostics - DEMO ONLY` 与 `Maintenance Console - DEMO ONLY` · 未见明文 C2 URL · 样本 SHA-256：`ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe`（归档 ZIP SHA-256：`7b1de6de598a31c69d7bdab3340e50849b0721b6d6cf881f0f67569f26a80129`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_ea691f48de38_ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_ea691f48de38a7b3.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`.pdf.bat` 双扩展名伪装银行汇款通知

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始交付文件名为 `Maybank_PaymentAdviceCopy.pdf.bat`，利用双扩展名在默认隐藏已知文件后缀的 Windows 资源管理器中伪装成马来亚银行付款回单副本，诱导财务或业务人员双击。
* **真实诱骗原话 / 界面文案**：原文未披露邮件或消息投递话术。

#### 阶段 2：首部 `goto` 绕过伪装“系统诊断 / 维护演示”死代码块

* **行为序列与强迫交互**：
  1. 脚本第 10 行与第 52 行先后通过 `goto :skipVerify` 与 `goto :skipCheck` 直接越过第 12–116 行的两段不可达良性演示代码（`System Diagnostics` 与 `Maintenance Console`）。
  2. 上述死代码块内含逼真的组件进度条、内存/网络/音频检测百分比与服务状态输出逻辑，专用于干扰浅层前缀规则扫描与人工速览判断；脚本尾部（第 409–928 行）同样再次铺设该组伪装演示块。
* **真实诱骗原话 / 界面文案**：

> **【脚本前部不可达良性控制台伪装文案（提取自本地样本第 13–115 行，运行期被 `goto` 跳过）】**
> * `"System Diagnostics - DEMO ONLY"` / `"Initializing System Diagnostics..."` / `"Verifying system components..."`（系统诊断 - 仅演示 / 正在初始化系统诊断… / 正在校验系统组件…）
> * `"Maintenance Console - DEMO ONLY"` / `"Starting Maintenance Console session..."` / `"Checking active services..."`（维护控制台 - 仅演示 / 正在启动维护控制台会话… / 正在检查活动服务…）

#### 阶段 3：标签跳转乱序重构 PowerShell 内存解码执行链

* **行为序列与强迫交互**：
  1. 跳过伪装块后，脚本自第 117 行（`GOTO IIJDNDGFDH`）进入高度碎片化的随机标签跳转与 `SET` 变量分段赋值链（第 118–408 行与第 575–817 行）。
  2. 各片段依次拼接出 `%SYSTEMROOT%\System32\WindowsPowerShell\v1.0\powershell.exe` 启动指令，在命令参数内借助字符表索引置换（`IndexOf`）、`[Convert]::FromBase64String` 与动态调用实现内层载荷还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默远控载荷边界说明

* **行为序列与强迫交互**：
  1. 静态实体未显式包含明文外联 URL、银行登录页面或账号密码输入框，内层置换编码载荷需运行期还原后方能确认具体 C2 端点，`RemcosRAT` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **控制流分离与碎片化变量重构骨架（提取自本地实样 `ea691f48...bat`）**：
  * 前后段填充合法外观的诊断与维护演示例程并通过无条件 `goto` 绕过，中段采用打散顺序的 `SET <10字符变量>=<片段>` 与 `GOTO` 状态机拼装 PowerShell 解码启动语句（以下仅展示脱敏结构骨架）：
```text
@echo off
goto :skipVerify
:: System Diagnostics - DEMO ONLY (第 12–45 行不可达演示代码)
:skipVerify
goto :skipCheck
:: Maintenance Console - DEMO ONLY (第 54–112 行不可达演示代码)
:skipCheck
GOTO IIJDNDGFDH
... (跨数百行随机标签跳转与 SET 变量碎片赋值，拼接 PowerShell 索引置换与 Base64 解码执行)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `RemcosRAT` · 原始归档名 `Maybank_PaymentAdviceCopy.pdf.bat` · 首次捕获 `2026-12-01`
  * **SHA-256**：`ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe`（加密归档包 SHA-256：`7b1de6de598a31c69d7bdab3340e50849b0721b6d6cf881f0f67569f26a80129`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_ea691f48de38_ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_ea691f48de38a7b3.bat`
  * **本地历史归档路径**：[ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ea691f48de38a7b3/ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat)
