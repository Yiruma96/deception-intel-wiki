# [sample] macOS HellRaiser (Brutal Gift) REALbasic 图形远控客户端样本（ed9dbad0）

* **攻击类型**：跨平台 GUI 运行时伪装 · 远控管理客户端与钥匙串凭据窃取
* **活跃时间与地区**：2010-05-01（档案首次捕获日期，包内残留 `17.08.08` 历史会话日志） · 目标地域、感染规模与涉案损失未在公开样本档案中披露
* **涉事软件与样本**：应用包 `Brutal Gift 5.0b7.app`（归档 `5,907,418` 字节，含 29 个成员；主 Mach-O `3,395,279` 字节 i386 无签名 Carbon 应用，空 `CFBundleIdentifier`，`CFBundleSignature=BLGT`） · 家族名称 `HellRaiser`（`Brutal Gift` / `HellRTS` / `PinHead`） · 内置动态库 `RBAppearancePak`、`RBHTMLViewer`、`RBShell`、`RBSSL` 等 REALbasic 运行时组件 · 归档 SHA-256：`ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HellRaiser_(Brutal_Gift)_ed9dbad0a970_HellRaiser (Brutal, HellRTS, PinHead).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HellRaiser_(Brutal_Gift)_ed9dbad0a9707b07.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以娱乐礼物类名称打包分发应用

* **行为序列与强迫交互**：
  1. 家族样本常以 `Brutal Gift`、`HellRTS` 或 `PinHead` 等娱乐与礼物类名称包装成 macOS `.app` 压缩归档，诱导目标用户解压后双击启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：重型跨平台运行时捆绑与空标识伪装

* **行为序列与强迫交互**：
  1. 程序包内部捆绑多份 REALbasic 图形、网页渲染与加密运行库，同时将 `Info.plist` 中的 `CFBundleIdentifier` 置空且不携带代码签名，借非原生框架结构掩盖底层功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：单窗口图形交互界面启动

* **行为序列与强迫交互**：
  1. 应用运行后基于 Carbon 框架加载单窗口 GUI 界面，不弹窗索取系统高危权限；静态字符串检出面向操作者输入的 URL 与变量控制提示（受害者侧界面文案未从编译体中导出）。
* **真实诱骗原话 / 界面文案**：

> **【GUI 控制台输入提示文案（提取自二进制明文字符串）】**
> * `"Please enter an url in the"`（提示输入目标 URL）
> * `"Please enter a variable name !"`（提示输入变量名称）

#### 阶段 4：脚本指令调用与系统钥匙串凭据读取

* **行为序列与强迫交互**：
  1. 样本内部整合 `osascript` 命令执行引用、网络接口类及 `_KeyChain` 系列函数，具备枚举并读取系统钥匙串已保存账户凭据与执行远程控制指令的能力（具体 C2 回连地址与持久化逻辑未在静态导出字符串中直接体现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非原生 GUI 框架封装**：主二进制为无签名 `i386` Carbon Mach-O（5,865 个符号，无授权声明），`Info.plist` 缺失有效 `CFBundleIdentifier`；完整压缩包实测包含 29 个成员，附带多份 REALbasic 运行库及构建调试遗留日志 `Aborted Attacks/17.08.08 - 16h46.bgaa`。
* **功能接口与不透明边界**：静态符号直接证实其具备系统钥匙串读写查询（`_KeyChain.FindPassword`、`_KeyChainItem.AccountName.Get`、`_KeyChainItem.ServiceName.Get`）、网络接口宿主能力及 `osascript` 执行通道；但 REALbasic 编译封装使外部 C2 地址、通信协议与受害者侧诱骗文本无法通过静态字符串全量提取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HellRaiser_(Brutal_Gift)_ed9dbad0a970_HellRaiser (Brutal, HellRTS, PinHead).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HellRaiser_(Brutal_Gift)_ed9dbad0a9707b07.zip`
