# [sample] Windows 2026-12 FunStealer 冒充 Behringer USB 音频驱动与三重防卸载 MSI 实样（6ebbbb7b）

* **攻击类型**：其他用户行为诱骗 · 伪造硬件驱动安装包欺骗与防卸载持久化（初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档，标签：`FunStealer, msi, stealer`） · 面向 Windows 音视频及桌面终端用户（原档案记录经 SEO 投毒假驱动下载场景分发）；具体受害地区、感染量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **伪装安装包与载体**：原档案记录投递文件名 `Set-up.msi`（OLE/CFB 复合文档，文件头魔数 `d0cf11e0a1b11ae1`，实测体积 `5,443,584` 字节即约 `5.44 MB`；注：历史档案曾误标 `544 MB` 级体积，经本地实测为 `5.44 MB`）
  * **数字签名与伪造元数据**：无有效 Authenticode 代码签名（实测 `Status: NotSigned`）；MSI 属性表声明 `ProductName = USB Audio Driver`、`Manufacturer = Behringer International GmbH`、`ProductVersion = 1.2.0`、`ProductCode = {FCC5A865-EA73-4E6D-8757-BFBF59B9E76C}`、`ProductLanguage = 1033`，并配置三重防卸载属性 `ARPSYSTEMCOMPONENT = 1`、`ARPNOREMOVE`、`ARPNOMODIFY`
  * **恶意家族与静态指标**：情报归属 `FunStealer`（`FunStealer-FakeDriver-MSI`）；内部字符串含 `Software\BehringerInternation`、`InstallInitial`、`CustomAction` 及 `VirtualAlloc`、`SetEnvironmentVariableW`、`CreateThread`、`CloseHandle` 等导入（未提取到硬编码外联 C2 URL）
  * **SHA-256**：`6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f`（本地原始归档 ZIP SHA-256：`79f07aedae2be2a19484c39353b17b4597fb84a570658c35886aeaa0640d7d8b`，体积 `2,743,331` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FunStealer-FakeDriver-MSI_6ebbbb7b5184_6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FunStealer-FakeDriver-MSI_6ebbbb7b51841b50.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假声卡驱动站点引流与伪造 `Set-up.msi` 投递

* **行为序列与强迫交互**：
  1. 攻击者面向寻找硬件声卡驱动的音乐制作或直播用户，借助搜索引擎投毒的假驱动下载页投递无签名安装包 `Set-up.msi`。
  2. 安装包在 Property 表中精准冒充德国音频设备厂商品牌信息，诱使用户在无合法数字签名校验的情况下确认运行安装。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装程序伪造产品与厂商元数据（核验自本地实样属性字节）】**
> * `"ProductName: USB Audio Driver"` / `"Manufacturer: Behringer International GmbH"` / `"ProductVersion: 1.2.0"`（英语：“产品名称：USB 音频驱动 / 制造商：Behringer International GmbH / 版本：1.2.0”）
>
> **【伪装投递文件名（原档案记录）】**
> * `"Set-up.msi"`

#### 阶段 2：安装序列触发自定义动作与内存执行准备

* **行为序列与强迫交互**：
  1. 用户运行安装包后，`InstallExecuteSequence` 调度触发内部 `CustomAction`（含 `InstallInitial` 等标识）及内嵌二进制载荷。
  2. 本地静态字节在嵌入二进制中观测到 `VirtualAlloc`、`SetEnvironmentVariableW`、`CreateThread`、`CloseHandle` 与常规 Windows 系统库导入，表明其具备在内存中分配可执行区域并派生线程的载荷加载能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：三重控制面板防卸载锁定与静默窃密边界

* **行为序列与强迫交互**：
  1. 安装包同时配置 `ARPSYSTEMCOMPONENT`、`ARPNOREMOVE` 与 `ARPNOMODIFY` 三项 Windows Installer 属性，并在元数据中引用 `Software\BehringerInternation` 注册表键，使已安装记录在系统“应用和功能”中隐身且屏蔽常规卸载与修改入口。
  2. 静态边界说明：本样本为无交互界面窃密投递形态（不含假密码弹窗 UI）；原档案与 MalwareBazaar 标签指出其用于后台投放 `FunStealer` 窃取浏览器与加密钱包凭据，单包静态元数据层面尚未对内部 CAB/自定义动作二进制流做全量解码与外联 C2 提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MSI 结构与属性锚点（核验自本地实样 `6ebbbb7b...msi`，5,443,584 字节）**：

```text
Container  : OLE/CFB Compound Document (Magic: d0cf11e0a1b11ae1) | Authenticode: NotSigned
Impersonation: ProductName="USB Audio Driver" | Manufacturer="Behringer International GmbH" | Version="1.2.0"
ProductCode: {FCC5A865-EA73-4E6D-8757-BFBF59B9E76C} | RegArtifact: Software\BehringerInternation
AntiRemoval: ARPSYSTEMCOMPONENT=1 + ARPNOREMOVE + ARPNOMODIFY
ExecMarkers: InstallExecuteSequence / CustomAction ("InstallInitial") / VirtualAlloc / SetEnvironmentVariableW / CreateThread
```

* **对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：利用常见硬件驱动安装习惯降低戒心，通过无签名 MSI 容器内嵌自定义动作与内存分配加载逻辑，并叠加三重 ARP 属性削弱用户手工排查与卸载能力。
  * **防御缓解措施**：对声称知名硬件厂商却缺乏有效数字签名（`NotSigned`）且同时声明 `ARPSYSTEMCOMPONENT`、`ARPNOREMOVE`、`ARPNOMODIFY` 的 MSI 实施静态拦截；在行为侧监控 `msiexec.exe` 子进程或自定义动作 DLL 调用 `VirtualAlloc` 创建可执行内存与访问浏览器凭据目录的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f/](https://bazaar.abuse.ch/sample/6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f/)
  * **SHA-256**：`6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f`（本地归档 ZIP SHA-256：`79f07aedae2be2a19484c39353b17b4597fb84a570658c35886aeaa0640d7d8b`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FunStealer-FakeDriver-MSI_6ebbbb7b5184_6ebbbb7b51841b50df561dc961dd91f05c4d0c5b5f1e1fbf48e58df026debc4f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FunStealer-FakeDriver-MSI_6ebbbb7b51841b50.msi`
