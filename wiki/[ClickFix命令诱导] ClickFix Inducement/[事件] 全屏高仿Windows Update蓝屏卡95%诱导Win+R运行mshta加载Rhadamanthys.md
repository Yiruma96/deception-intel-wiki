# [事件] 全屏高仿Windows Update蓝屏卡95%诱导Win+R运行mshta加载Rhadamanthys

* **攻击类型**：ClickFix 命令诱导（浏览器全屏伪造 Windows Update 蓝屏进度卡顿页 + 剪贴板预置与 PNG 图像隐写内存注入）
* **活跃时间与地区**：2025 年 11 月（Malwarebytes 结合 Joe Security 监测披露，并参考 Huntress 配置提取成果）· 全球 Windows 桌面端用户（具体发案量、感染量及经济损失原文未披露）
* **涉事软件与样本**：
  * **伪装界面**：全屏高仿 Windows Update 蓝屏更新界面
  * **恶意家族**：Rhadamanthys 信息窃密木马（同期关联攻击亦曾投递 LummaC2）
  * **涉案机制与系统组件**：`mshta.exe`（拉取远程 JScript，URL 第二八位固定采用十六进制编码并轮换 URI）、PowerShell 混淆脚本、`.NET` 反射加载程序集、内嵌 PNG 隐写图像资源、目标注入进程 `explorer.exe`（原文未披露具体域名、IP 或 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页全屏劫持与伪造系统更新阻断

* **行为序列与强迫交互**：
  1. Windows 用户浏览恶意或被挂马网页时，页面强行进入浏览器全屏模式（Full-screen mode），铺满高仿原生 Windows Update 的蓝色界面。
  2. 画面模拟系统更新停滞于“第 3 部分（共 3 部分）安全检查完成 95%”，提醒用户切勿关闭电脑，同时以“安装关键安全更新”制造紧迫心理压力。
* **真实诱骗原话 / 界面文案**：

> **【全屏伪造 Windows Update 蓝屏界面文案】**
> * `"Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete"`（正在进行更新。请勿关闭您的计算机。第 3 部分（共 3 部分）：安全检查已完成 95%。）
> * `"Attention! To complete the update, install the critical Security Update"`（注意！为完成更新，请安装关键安全更新。）

#### 阶段 2：剪贴板静默写入与三步键盘强迫交互

* **行为序列与强迫交互**：
  1. 页面脚本提前将一段 `mshta` 恶意下载执行命令写入用户系统剪贴板。
  2. 假更新界面下半部分清晰列出三步快捷键操作指引，诱使受害者手动打开运行对话框并粘贴执行剪贴板中的“更新修复指令”。
* **真实诱骗原话 / 界面文案**：

> **【页面分步操作引导文案（源自报告实拍截图）】**
> * `"Step 1 - Hold \"Win\" Press \"R\""`（第 1 步 - 按住 "Win" 键并按 "R"）
> * `"Step 2 - Hold \"Ctrl\" Press \"V\""`（第 2 步 - 按住 "Ctrl" 键并按 "V"）
> * `"Step 3 - Press \"OK\" or \"Enter\""`（第 3 步 - 按 "OK" 或 "Enter" 键）

![阶段 2 实景（报告原图）：全屏高仿 Windows Update 蓝屏卡在 95% 并诱导按 Win+R 粘贴执行命令的页面截图](../assets/report_screenshots/p4_cf/www-malwarebytes-com-aa40718378_85593953.png)

#### 阶段 3：用户自触发运行 `mshta` 与多阶段内存加载

* **行为序列与强迫交互**：
  1. 用户按指引粘贴确认后，`mshta.exe` 访问第二八位十六进制编码且定期轮换 URI 路径的远程地址，拉取并运行初始脚本（通常为 JScript）。
  2. 初始脚本在本地拉起嵌入大量垃圾代码的 PowerShell 载荷，随即在内存中解密并反射加载 `.NET` 加载器程序集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：PNG 图像红色通道隐写解包与进程注入窃密

* **行为序列与强迫交互**：
  1. `.NET` 加载器读取内嵌资源中的正常外观 PNG 图片，运用定制隐写算法从像素色彩通道（主要为红色 R 通道）提取并解密还原出恶意 Shellcode。
  2. 恶意载荷全程避免以显性文件形态落盘，而是利用内存分配与远程线程注入技术将代码注入 `explorer.exe` 等受信任系统进程中运行。
  3. 最终落地执行 Rhadamanthys（及关联变体中的 LummaC2）信息窃密木马完成敏感数据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **全屏视觉隔离与 URL 混淆**：借浏览器全屏状态隐藏真实地址栏降低识破概率；`mshta.exe` 载荷地址稳定采用 IPv4 第二八位十六进制编码并动态轮换 URI，用以绕过基于固定字符串与域名黑名单的网络封堵。
* **脚本垃圾填充与纯内存像素隐写**：PowerShell 中混入大量冗余逻辑干扰人工与静态检测；核心载荷并非附加于图像文件末尾，而是直接微调 PNG 像素红色通道数值完成编码，用户预览图片时无任何异常，运行时则由加载器在内存中重组、解密并借助常规 Windows 内存注入接口（`VirtualAllocEx`、`WriteProcessMemory`、`CreateRemoteThread`）植入 `explorer.exe`，显著削弱传统基于文件的安全检测有效性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: ClickFix Fake Windows Updates & Hidden Malware in Images](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
