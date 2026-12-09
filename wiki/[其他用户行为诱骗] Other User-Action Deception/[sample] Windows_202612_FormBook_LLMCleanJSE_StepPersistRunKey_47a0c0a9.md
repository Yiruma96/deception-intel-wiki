# [sample] Windows 2026-12 FormBook 明文 .jse 模块化下载与三路持久化实样（47a0c0a9）

* **攻击类型**：其他用户行为诱骗 · 伪扩展明文脚本投递、远程 PowerShell 拉取与多路持久化（执行 / 持久化 / 防御规避）
* **活跃时间与地区**：2026-12-01 首次捕获（MalwareBazaar 归档，标签：`Formbook, jse`） · 面向 Windows 终端（原档案关联跨平台假对账单窃密链）；具体受害地区、感染规模与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原档案记录投递文件名 `ZHQD26113157edo-20263011BPDF.jse`（本地实样 `8,259` 字节 / `234` 行；虽以 `.jse` 为扩展名，但文件头魔数为 `0x2866756e` 即明文 `(function () {`，未经 `JScript.Encode` `#@~^` 编码，无数字签名）
  * **恶意家族与归属**：情报归属 `FormBook`（`FormBook-LLM-JSE`；注：本地单包字节层仅包含通用下载器与持久化骨架，下游窃密载荷依赖远端拉取）
  * **远程载荷与驻留指标（已去活）**：二阶段地址 `hxxps://globaloneassist[.]com/bfile/secure_loader[.]ps1`；落盘目录 `C:\Temp\`（随机命名 `.ps1`）；隐藏执行参数 `-nop -ep bypass -windowstyle hidden`；计划任务 `sys`（伪造作者 `Microsoft Corporation`、描述 `Windows System Maintenance Utility`，延迟 `PT5M`、重试 `3` 次）；用户启动目录 `.lnk` 快捷方式；注册表自启项 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\SystemHealthMonitor`
  * **SHA-256**：`47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4`（本地原始归档 ZIP SHA-256：`b46aa739c4468728fa363906f83e4a0ae719d6a479d3c0f9da42465fe85aa488`，体积 `2,426` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-JSE_47a0c0a9048e_47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-JSE_47a0c0a9048ecd15.jse`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：单据命名 `.jse` 投递与明文脚本接管

* **行为序列与强迫交互**：
  1. 攻击者以单据编号及 `BPDF` 字样命名的 `ZHQD26113157edo-20263011BPDF.jse` 作为附件投递，企图规避 `.js` 过滤策略并诱骗终端用户双击打开。
  2. 文件虽挂名 `.jse` 编码扩展名，实为 `'use strict'` 明文 JScript（结构与 `PureLogsStealer` `907116a7` 类脚本同源，以工程化分节注释取代传统高熵混淆）；双击后由 `wscript.exe` 直接执行 `run()` 入口。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案记录）】**
> * `"ZHQD26113157edo-20263011BPDF.jse"`（商贸单据编号拼接伪 PDF 字样的脚本交付名）
>
> **【计划任务伪造系统组件元数据（核验自本地实样第 118–119 行）】**
> * `"Windows System Maintenance Utility"` / `"Microsoft Corporation"`（英语，注册计划任务 `sys` 时写入的伪造描述与作者：“Windows 系统维护实用工具” / “微软公司”）

#### 阶段 2：远程 `secure_loader.ps1` 拉取与隐藏窗口执行

* **行为序列与强迫交互**：
  1. `stepDownload()` 通过 `MSXML2.XMLHTTP` 请求 `hxxps://globaloneassist[.]com/bfile/secure_loader[.]ps1` 获取二阶段脚本。
  2. `stepWrite()` 检查并创建 `C:\Temp\` 后将载荷写入随机命名的 `.ps1` 文件；随后 `stepExecute()` 经 `WScript.Shell.Run` 以隐藏窗口及策略绕过参数同步启动 `powershell.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：三路冗余持久化驻留与静态分析边界

* **行为序列与强迫交互**：
  1. `stepPersist()` 调用 `applyPersistence()` 并行检查与部署三项持久化机制：注册延迟 5 分钟启动（`PT5M`）、允许重试 3 次的计划任务 `sys`；在用户 `Startup` 目录生成指向该 `.ps1` 的 `.lnk` 快捷方式；写入注册表自启项 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\SystemHealthMonitor`。
  2. 静态边界说明：本地 `8,259` 字节实样完整呈现下载、落盘、执行与持久化四步骨架，不含假密码框或登录 UI；远端 `secure_loader.ps1` 未随单包落盘，`FormBook` 家族归属依据原档案与 MalwareBazaar 情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化生命周期与配置指标（核验自本地实样 `47a0c0a9...jse`，非可执行脱敏摘要）**：

```text
Header     : (function () { 'use strict';  (234 lines, 8,259 bytes, plaintext despite .jse extension)
Config     : SHELL=powershell.exe | OPTS=-nop -ep bypass -windowstyle hidden | DROP_DIR=C:\Temp\
RemoteSrc  : hxxps://globaloneassist[.]com/bfile/secure_loader[.]ps1
COM Proxies: Scripting.FileSystemObject | WScript.Shell | Schedule.Service | MSXML2.XMLHTTP
Persisters : ScheduledTask("sys", Author="Microsoft Corporation", Delay=PT5M, Retry=3)
           + StartupFolder(.lnk) + HKCU\Software\Microsoft\Windows\CurrentVersion\Run\SystemHealthMonitor
Pipeline   : stepDownload() -> stepWrite() -> stepExecute() -> stepPersist()
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 持久化 / 防御规避）**：以 `.jse` 伪扩展名错位匹配静态类型检查，结合低熵 LLM 风格模块化明文架构与单阶段多路冗余持久化，降低静态熵值检测灵敏度并确保重启恢复。
  * **防御缓解措施**：对扩展名为 `.jse` 却以明文 `(function` 开头的脚本提高可疑权重；在终端侧限制 `wscript.exe` 访问外网下载 `.ps1`、派生隐藏窗口 PowerShell 并同时操作计划任务、启动目录与 `Run` 键的复合行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4/](https://bazaar.abuse.ch/sample/47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4/)
  * **SHA-256**：`47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4`（本地归档 ZIP SHA-256：`b46aa739c4468728fa363906f83e4a0ae719d6a479d3c0f9da42465fe85aa488`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-JSE_47a0c0a9048e_47a0c0a9048ecd15e1b9e73dbfc2749fdee2db4fa880e2cb8379a353fd4776c4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-JSE_47a0c0a9048ecd15.jse`
