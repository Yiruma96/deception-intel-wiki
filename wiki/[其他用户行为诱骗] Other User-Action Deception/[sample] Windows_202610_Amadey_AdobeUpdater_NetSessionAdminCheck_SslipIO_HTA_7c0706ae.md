# [sample] Amadey 关联系统安装向导伪装 HTA 样本（adobe-updater.hta · 权限探测与 sslip.io 借域加载器 · 7c0706ae）

* **攻击类型**：其他用户行为诱骗（假系统安装程序 HTA 提权诱骗与动态 DNS 载荷投递 · 执行 / 权限提升 / 防御规避） · 以更新器文件名诱导运行并在 HTA 内部伪装为 `"Windows Setup"`，启动后立即离屏隐藏窗口并执行权限探测与 UAC 自提权，随后通过 `sslip.io` 裸 IP 映射域名拉取并静默安装 `benaction1.msi` 载荷
* **活跃时间与地区**：2026-10-20 首次捕获（MalwareBazaar 归档，标签 `Amadey`） · 面向 Windows 桌面终端；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原档案记录交付文件名 `adobe-updater.hta`（明文 HTA/JScript 脚本，体积 `3,579` 字节）；应用标签声明 `APPLICATIONNAME="Windows Setup"`，本地代码不含 `adobe` 字符串或密码输入框
  * **恶意家族与归类**：`Amadey-AdminCheck-HTA`（MalwareBazaar 与原档案归类为 `Amadey` 僵尸网络分发链；脚本自身未见 `Amadey` 字样，仅直接实证 MSI 安装器静默投递逻辑）
  * **外联与通配 DNS 端点（已去活）**：`hxxps://31[.]56[.]209[.]167[.]sslip[.]io/payment12`（诱饵跳转页）；`hxxps://31[.]56[.]209[.]167[.]sslip[.]io/benaction1[.]msi`（二阶段安装载荷）
  * **SHA-256**：`7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Amadey-AdminCheck-HTA_7c0706ae79f3_7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Amadey-AdminCheck-HTA_7c0706ae79f3245a.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒更新器命名投递与假“Windows 安装程序”窗口隐藏

* **行为序列与强迫交互**：
  1. 攻击者以软件更新诱饵名 `adobe-updater.hta` 投递恶意 HTA 脚本（原档案记录亦见配合假更新页或命令行引导启动场景）。
  2. 脚本启动后在 `<HTA:APPLICATION>` 中冒充 `"Windows Setup"` 且设为最小化状态，`main()` 入口立即执行 `parkWin()`，将窗口缩放至 `1×1` 像素并移出可见桌面区域（`-32000, -32000`）。
* **真实诱骗原话 / 界面文案**：

> **【HTA 应用标题与投递文件标识（提取自实样头部与原档案记录）】**
> * `APPLICATIONNAME="Windows Setup"`（英语，“Windows 安装程序”）
> * 原档案记录交付文件名：`"adobe-updater.hta"`

#### 阶段 2：静默权限探测与自提权诱导交互

* **行为序列与强迫交互**：
  1. `hasAdmin()` 函数调用 `WScript.Shell` 静默探测当前会话是否具有本地管理员权限，并校验命令行是否包含 `/compat` 参数。
  2. 若权限不足，脚本请求以管理员权限（`runas`）重新启动自身并附带 `/compat` 标记，利用系统原生 UAC 对话框与 `"Windows Setup"` 名称诱骗用户授予高危控制权。
* **真实诱骗原话 / 界面文案**：原文未披露额外的图形文字弹窗（依赖系统 UAC 弹窗完成权限确认）。

#### 阶段 3：剥离来源标记与通过 `sslip.io` 拉取并静默安装载荷

* **行为序列与强迫交互**：
  1. 获取高权限后，脚本清除自身文件的 `Zone.Identifier` 备用数据流以消除来源限制，随后在前台打开 `31[.]56[.]209[.]167[.]sslip[.]io/payment12` 页面转移视线。
  2. 后台同步借助系统下载工具从同一通配 DNS 域名拉取 `benaction1.msi` 写入 `%TEMP%\benaction1`，再次清除来源标记后以无界面模式静默调用 `msiexec.exe` 完成安装；依据原档案情报归类，该链条用于接入 `Amadey` 僵尸网络及下游窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露远端 `payment12` 页面的具体展示内容。

---

### 真实样本静态逆向与代码对抗特征

* **HTA 窗口伪装头与模块结构（核验自实样 `7c0706ae...hta`，3,579 字节）**：

```html
<HTA:APPLICATION
  ID="appHost"
  APPLICATIONNAME="Windows Setup"
  WINDOWSTATE="minimize"
  MAXIMIZEBUTTON="no"
  MINIMIZEBUTTON="no"
/>
```

* **静态对抗架构与防御缓解**：
  * **关键组件标识**：核心 JScript 包含 `hasAdmin`（`net session` 静默权限检测）、`parkWin`（`1×1` 离屏隐藏）、`main`（提权分支、前台页面跳转及 MSI 静默安装调度）、`clearMarkOfWeb`（来源标记清除）及 `initScratch`（空循环延时）。
  * **架构原理（执行 / 权限提升 / 防御规避）**：结合 `sslip[.]io` 裸 IP 动态解析域规避新注册域名核查，利用离屏 HTA 窗口隐藏脚本执行痕迹，并通过自提权与剥离 `Zone.Identifier` 实现静默载荷安装。
  * **防御缓解措施**：限制非信任来源 `.hta` 文件关联 `mshta.exe` 执行；在终端侧对 `mshta.exe` 执行权限探测后向通配 DNS 服务（如 `*.sslip[.]io`）下载并静默安装 MSI 的行为链路实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `Amadey-AdminCheck-HTA_7c0706ae79f3245a.hta` 静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa/](https://bazaar.abuse.ch/sample/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa/)
  * **SHA-256**：`7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Amadey-AdminCheck-HTA_7c0706ae79f3_7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Amadey-AdminCheck-HTA_7c0706ae79f3245a.hta`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7c0706ae79f3245a\7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip`
