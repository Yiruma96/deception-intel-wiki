# [sample] Windows 2026-11 LummaStealer（自包含双文件 Base64 PE 与 DAT 释放脚本 w42351.ps1 实样 · 3afbba77）

* **攻击类型**：其他用户行为诱骗 · 离线自包含 PowerShell 双文件载荷投放与隐蔽启动（Execution / Defense Evasion） · 将内嵌编码的可执行引导程序与配套数据块离线解码写入 `%TEMP%` 目录为伪装音视频缓存文件名，并以隐藏窗口方式静默启动
* **活跃时间与地区**：2026-11-20 首次捕获归档（来源池：`live_malwarebazaar`） · 面向 Windows 终端用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **恶意脚本载体**：原始交付文件名 `w42351.ps1`（实测 `148,831` 字节纯文本 PowerShell 脚本，共 9 行；无外联下载 URL）
  * **落地双文件组件**：`%TEMP%\videoframezkx.exe`（来自脚本内 `29,361` 字符 Base64 PE 块）与 `%TEMP%\channelzkx.dat`（来自脚本内 `119,209` 字符 Base64 数据块）
  * **恶意家族**：`LummaStealer`（MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2`（原始归档包 SHA-256：`3836edc5bd743bc1567a4ce37b38aad029321e036444599550f1d45eff00ebc9`，体积 `101,973` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LummaStealer_3afbba775a0b_3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LummaStealer_3afbba775a0b07bf.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部投放媒介拉起本地自包含 PowerShell 脚本

* **行为序列与强迫交互**：
  1. 依据原档案记录，该类脚本通常由 ClickFix 剪贴板诱骗、虚假破解软件下载或恶意快捷方式等外部途径诱导用户在终端中触发执行 `w42351.ps1`。
  2. 静态分析边界说明：本地实样 `.ps1` 脚本本身不包含网页弹窗、密码输入框或任何剪贴板诱骗文案，亦不包含外联下载 URL。
* **真实诱骗原话 / 界面文案**：

> **【样本文件名与落地伪装文件命名（提取自原档案记录与本地实样路径定义）】**
> * 交付脚本文件名：`"w42351.ps1"`
> * 落地伪装文件名：`"videoframezkx.exe"` / `"channelzkx.dat"`（以视频帧与通道数据命名掩饰临时文件用途）

#### 阶段 2：离线 Base64 解码并分离写出 EXE 与 DAT 双文件

* **行为序列与强迫交互**：
  1. 脚本执行后无需发起二次网络请求，首先在 `%TEMP%` 目录下拼接生成目标路径 `videoframezkx.exe` 与 `channelzkx.dat`。
  2. 脚本将 `[Convert]` 类型别名为变量后，分别对内嵌的两段大规模 Base64 数据块（分别为 `29,361` 字符的可执行 PE 头部块与 `119,209` 字符的配套数据块）解码并写入磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏窗口静默启动加载器并展开窃密活动

* **行为序列与强迫交互**：
  1. 完成双文件落盘后，脚本通过隐藏窗口标志启动 `%TEMP%\videoframezkx.exe`，避免控制台或执行窗口暴露给用户。
  2. 静态分析边界说明：本轮仅完成脚本层明文结构核验，未在沙箱中运行释放出的 `videoframezkx.exe` 与 `channelzkx.dat`；关于其读取 `.dat` 解密并窃取浏览器凭据、扩展与钱包数据的归因依据原档案及 `LummaStealer` 情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PowerShell 脚本静态结构摘要（提取自本地实样 `3afbba77...ps1`，已剥离载荷字节的非可执行结构描述）**：

```text
File Format      : Plaintext PowerShell Script (148,831 bytes, 9 lines, Zero Network URLs)
Staging Targets  : %TEMP%\videoframezkx.exe (from 29,361-char Base64 PE payload block)
                   %TEMP%\channelzkx.dat (from 119,209-char Base64 companion data block)
Decoding Pattern : Type-alias assignment for Base64 converter + binary file write API
Execution Mode   : Hidden-window process launch targeting dropped executable in %TEMP%
```

* **对抗原理与防御缓解**：
  * **对抗原理**：将主引导 PE 与配套加密载荷打包为自包含双 Base64 变量直接内嵌脚本中，避免运行期依赖外部下载站点而被网络网关阻断；同时采用类型别名替换直接的 `Convert::FromBase64String` 写法，并将主体拆分为 `.exe` 与 `.dat` 双文件降低单文件静态特征密度。
  * **防御缓解**：在脚本扫描与 AMSI/静态审查层针对包含超长内嵌 Base64 PE 头特征且连续向 `%TEMP%` 写入可执行文件及配套 `.dat` 后立即以隐藏窗口模式启动的行为直接拦截；在终端侧监控脚本解释器向用户临时目录落地并启动未签名二进制文件的进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2/](https://bazaar.abuse.ch/sample/3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2/)（来源池：`live_malwarebazaar`；捕获日期：`2026-11-20`；原始文件名：`w42351.ps1`）
  * **SHA-256**：`3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2`（原始归档包 SHA-256：`3836edc5bd743bc1567a4ce37b38aad029321e036444599550f1d45eff00ebc9`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/LummaStealer_3afbba775a0b_3afbba775a0b07bf7722f7bc1be6fee374f7ce324c660a2966f0848c749fd1a2.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/LummaStealer_3afbba775a0b07bf.ps1`
