# [sample] APT_Gamaredon_Pterodo_202511_105KB_JunkLoop_RegRead_VBS_18b2956c（俄 FSB Gamaredon Pterodo 2025 年 11 月 105KB 垃圾循环与注册表侦察 VBS 实样）

* **攻击类型**：APT 定向鱼叉投递与多态脚本后门（Windows WSH / VBScript 大体量垃圾循环混淆与注册表侦察）
* **活跃时间与地区**：2025-11-25 首次捕获 · 俄乌方向（针对乌克兰政军终端） · 单包实测样本 1 枚（108,103 字节，约 105 KB；同周关联多态变种体积达 176 KB）
* **涉事软件与样本**：恶意家族 `Gamaredon`（`Pterodo` / `Aqua Blizzard` / `Armageddon`）；原始交付文件名 `payload.vbs`（108,103 字节）；硬编码 C2 端点 `hxxp://77[.]110[.]107[.]165` 与 `hxxps://broken-dust-20eb[.]bnxaz24270[.]workers[.]dev`；关联母事件档案 `[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军`；本地实样 SHA-256 `18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon_(Pterodo_Aqua_Blizzard_18b2956ceea0_18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon_(Pterodo_Aqua_Blizzard_18b2956ceea0e45e.vbs`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游公文诱饵投递（母事件阶段）

* **行为序列与强迫交互**：
  1. 攻击链起始于上游鱼叉投递阶段（由母事件记录的伪装乌克兰政军公文 LNK 快捷方式或 HTML Smuggling 载体触发）。
  2. 诱饵交互仅存在于上游投递载体中，本 `payload.vbs` 为链路末段静默载荷，脚本自身不含窗体、按钮或文档诱导画面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：WSH 静默加载与大体量垃圾循环耗散

* **行为序列与强迫交互**：
  1. 108,103 字节的 `payload.vbs` 落地后交由 `wscript.exe` 执行。
  2. 脚本主干包含大量无实际业务意义的数值循环、数组随机索引与条件空转分支，用于膨胀文件体积并拖延或干扰分析环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：动态 COM 解析与注册表信息采集

* **行为序列与强迫交互**：
  1. 越过垃圾填充代码后，脚本利用运行时变量动态解析 COM 组件名称与注册表路径，执行 `CreateObject(...).RegRead(...)`。
  2. 通过注册表读取收集受感染乌克兰政军终端的系统标识与环境指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：定制 HTTP 头外联与 C2 回传

* **行为序列与强迫交互**：
  1. 脚本在尾部通过 `setRequestHeader` 构造定制 HTTP 请求头，并结合 `curl` 及 HTTP 客户端向外部服务端发起通信。
  2. 字节级实证命中两处硬编码 C2 地址：裸 IP 端点 `hxxp://77[.]110[.]107[.]165` 与 Cloudflare Workers 端点 `hxxps://broken-dust-20eb[.]bnxaz24270[.]workers[.]dev`，用于回传终端信息并拉取后续间谍模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自动化多态生成器命名规范**：全文为完全可读文本（`printable_ratio=1.0`），变量普遍采用“英文单词 + 3 位随机大小写字母/数字后缀”范式（如 `justr9n`、`craner4R`、`admittedCEp`、`indignantn1t`），并大量插入 `if <var> > 2xx then ... end if` 垃圾判断分支，使每次生成的载荷哈希与体积均不相同。
* **空转循环膨胀体量**：脚本中存在 `for ... to 174`、`Randomize` 与 `losskDn(Int((UBound(losskDn)+1)*Rnd()))` 等随机空转结构，将有效代码掩埋在约 105 KB 的填充文本之中。
* **关键参数变量化隐藏**：核心敏感调用在尾部以变量传参形式出现，包括 `CreateObject(shortestWc9).RegRead(anyhowE4m)` 与 `examDf1.setRequestHeader`，将 COM ProgID 与目标注册表键藏入运行时拼接变量中以规避静态关键字匹配，同时在明文部分保留了对 `workers.dev` 与裸 IP 的 HTTP 回传接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为单包实样逆向归档，无独立外部网页报告 URL（样本来源池：`live_malwarebazaar`；关联母事件：`wiki/[APT攻击] APT Campaigns/[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md`）。
* **真实下载样本**：
  * SHA-256：`18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67`
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon_(Pterodo_Aqua_Blizzard_18b2956ceea0_18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon_(Pterodo_Aqua_Blizzard_18b2956ceea0e45e.vbs`
  * 本地语料解包与归档路径：[18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/18b2956ceea0e45e/18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.vbs)、[18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/18b2956ceea0e45e2183dc1590fb306f9431943ed612e110af508d819d2ffd67.zip)
