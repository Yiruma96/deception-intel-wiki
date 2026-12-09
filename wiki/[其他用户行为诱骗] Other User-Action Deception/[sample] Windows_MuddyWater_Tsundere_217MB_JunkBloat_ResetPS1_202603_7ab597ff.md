# [sample] Windows 2026-03 MuddyWater Tsundere 2.17 MB 膨胀脚本 reset.ps1 实样（7ab597ff）

* **攻击类型**：其他用户行为诱骗（二阶段膨胀脚本载荷投递与死代码稀释混淆 · Execution / Defense Evasion）
* **活跃时间与地区**：2026-03-04 首次捕获（MalwareBazaar 归档） · 面向受前置载体感染的 Windows 终端；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **交付脚本与特征**：原始交付文件名 `reset.ps1`（明文 PowerShell 脚本，实测体积 `2,227,654` 字节 / `275` 行，无数字签名）
  * **运行环境与伪服务清单**：目标路径 `%LocalAppData%\Nodejs\node-v18.17.0-win-x64`（若缺失则从 `nodejs[.]org` 拉取运行库）；写入伪服务配置 `"name": "system-service"`（依赖 `"ws": "^8.18.1"`）
  * **恶意家族与关联 C2**：归档家族 `MuddyWater (Tsundere)`；原档案关联 C2 `157[.]20[.]182[.]49`（本地 `.ps1` 明文层未直接出现该 IP，核心载荷封装于双段十六进制密文串中）
  * **SHA-256**：`7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6`（ZIP 归档 SHA-256：`b72629a5dde687d8d8d658f5111d63b825da4fce8890f93ec64fa68bdd510968`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater_(Tsundere)_7ab597ff0b1a_7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater_(Tsundere)_7ab597ff0b1a5e69.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置诱饵投递与二阶段脚本落地

* **行为序列与强迫交互**：
  1. 依据原档案记录，由前置合法签名 MSI 或云盘伪装快捷方式等社工投递载体触发，在终端落地并拉起二阶段脚本 `reset.ps1`（`2,227,654` 字节）。
  2. 本地脚本自身纯为后台部署器，不包含面向最终用户的对话框或网页登录诱骗界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（归档交付文件名为 `"reset.ps1"`）。

#### 阶段 2：死代码稀释掩护与 Node.js 运行时准备

* **行为序列与强迫交互**：
  1. PowerShell 宿主执行脚本后，先越过头部与段落间穿插的随机变量赋值、GUID 生成与恒真空分支（`NewGuid`、`Get-Random`、`Ticks`、`if ($true)`）以稀释静态分析密度。
  2. 随后检查 `%LocalAppData%\Nodejs\node-v18.17.0-win-x64\node.exe` 是否存在，缺失时从官方源拉取 Node.js 压缩包并生成伪装为 `"system-service"` 的 `package.json`（声明 WebSocket 依赖 `"ws": "^8.18.1"`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`"system-service"` 仅作本地后台配置文件命名）。

#### 阶段 3：双段十六进制载荷解密与 `Tsundere` 后门驻留边界

* **行为序列与强迫交互**：
  1. 脚本中段第 176 行（`414,240` 字符）与第 180 行（`1,803,488` 字符）承载两段大体积十六进制密文载荷，运行期经内置解密函数还原为后门主程序与自启组件并拉起运行。
  2. 依据原档案情报，该组载荷对应 `Tsundere` 远控植入体并回连 `157[.]20[.]182[.]49`；本地静态边界止于密文封装层，具体远控指令与 C2 通信需在隔离环境解密后方能实证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与死代码注水锚点（核验自本地实样 `7ab597ff...ps1`，非可执行摘录）**：

```powershell
# 头部无副作用死代码填充示例（第 1–11 行节选）
$dhccxxzb = 5431;
$valmivwta = [System.Guid]::NewGuid().ToString()
$bcxdgafe = [Math]::Abs((Get-Random))
$var991st2 = (Get-Date).Ticks;
if ($true) { $xzebcbaa = $null; }
```

```text
Structure Summary : 2,227,654 B | 275 lines
Junk Padding      : Random GUID / Get-Random / Math::Abs / Ticks / empty if($true) branches
Payload Blobs     : Line 176 (414,240 hex chars) + Line 180 (1,803,488 hex chars)
Runtime / Manifest: %LocalAppData%\Nodejs\node-v18.17.0-win-x64 | package.json ("system-service", "ws": "^8.18.1")
```

* **对抗原理与防御缓解**：
  * **对抗原理（Execution / Defense Evasion）**：通过“头尾无副作用伪随机赋值 + 逾 2 MB 大体积十六进制密文块”拉高文件体量并干扰基于固定头部窗口的文本检测；借助合法 Node.js 二进制托管 WebSocket 恶意逻辑降低原生 PE 落地特征。
  * **防御缓解**：静态检测应剔除死赋值语句并对单行超长十六进制字符串及动态解密后写入可运行脚本的行为重点告警；终端侧监控 PowerShell 向 `%LocalAppData%\Nodejs` 落地非预期运行时及派生 `node.exe` 外联行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6/](https://bazaar.abuse.ch/sample/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6/)
  * **完整 SHA-256**：`7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6`（ZIP 归档 SHA-256：`b72629a5dde687d8d8d658f5111d63b825da4fce8890f93ec64fa68bdd510968`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater_(Tsundere)_7ab597ff0b1a_7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater_(Tsundere)_7ab597ff0b1a5e69.ps1`
  * **关联本地历史归档路径**：[7ab597ff...ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7ab597ff0b1a5e69/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.ps1)；[7ab597ff...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7ab597ff0b1a5e6916cad1662b49f58231867a1d4fa91a4edf7ecb73c3ec7fe6.zip)
