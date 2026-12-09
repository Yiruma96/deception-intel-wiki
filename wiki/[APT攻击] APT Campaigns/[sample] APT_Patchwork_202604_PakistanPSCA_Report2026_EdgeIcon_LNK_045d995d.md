# [sample] 南亚 Patchwork APT 仿巴基斯坦平安城市局 Report_2026.lnk（psca-gop-org 政务冒充与 Edge PDF 图标实样）

* **攻击类型**：APT 定向鱼叉投递 · 政务域名仿冒与 Edge PDF 图标伪装的 Windows 恶意 LNK 加载器
* **活跃时间与地区**：`2026-04-15`（首次捕获/归档） · 归属关联南亚 `Patchwork (Dropping Elephant)` 组织，针对巴基斯坦旁遮普省平安城市局（PSCA）等政务与警务目标 · 原档案未披露具体发案数量、感染量与涉案金额
* **涉事软件与样本**：伪装文件名 `Report_2026.lnk`（`3,762` 字节） · 图标伪装来源 `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe` · 仿冒域名 `psca-gop[.]org`（仿冒官方域 `psca.gop.pk`，含路径 `hxxps://psca-gop[.]org/AM/B1`；另关联域标签 `arrayhouse-org`） · 诱饵文档 `Report_2026.pdf` · 公共目录释放组件 `C:\Users\Public` 下的 `SystemSettings.exe`、`SystemSettings.dll`、`vcruntime140.dll`、`msvcp140.dll`、`readme.DAT` · 计划任务 `GoogleReport` · 归属家族 `Patchwork (Dropping Elephant)` · 平台 `Windows` · SHA-256：`045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork_(Dropping_Elephant)_045d995dee9b_045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork_(Dropping_Elephant)_045d995dee9b3fba.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒政务主题与 PDF 图标快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者注册高仿巴基斯坦旁遮普省平安城市局官网（`psca.gop.pk`）的 `.org` 变体域名 `psca-gop[.]org`，作为诱饵投递与二阶段载荷分发站点。
  2. 面向政务/警务目标投递命名为 `Report_2026.lnk` 的快捷方式文件，并将其图标指向 `msedge.exe`，在资源管理器中呈现为常规 2026 年度 PDF 报告。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击触发 PowerShell 载荷拉取

* **行为序列与强迫交互**：
  1. 受害者在资源管理器中双击 `Report_2026.lnk`。
  2. 快捷方式自动启动 `powershell.exe` 并设置静默进度抑制，向 `hxxps://psca-gop[.]org/AM/B1` 等路径请求下载诱饵文档与后续可执行组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：真报告展示掩护与公共目录组件落盘

* **行为序列与强迫交互**：
  1. 加载链将下载的 `Report_2026.pdf` 保存至本地并立即触发打开，利用正常文档浏览界面麻痹受害者。
  2. 与此同时，后台向 `C:\Users\Public` 目录写入 `SystemSettings.exe`、`SystemSettings.dll`、运行库 DLL（`vcruntime140.dll`、`msvcp140.dll`）及 `readme.DAT`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：伪装计划任务持久化与远控窃密

* **行为序列与强迫交互**：
  1. 攻击脚本通过 `schtasks` 注册名为 `GoogleReport` 的每分钟周期性计划任务，定时调用公共目录下的 `SystemSettings` 实现持久驻留与侧加载执行。
  2. 后续由二阶段远控木马持续窃取目标主机敏感政务文档；二阶段 DLL 内部实现未在当前单包 LNK 中展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **LNK 结构与静态指标（实样 `045d995d...lnk`，`3,762` 字节）**：
  * 目标指向 `powershell.exe`，启动参数包含 `$ProgressPreference = 'SilentlyContinue'` 以隐藏下载进度提示。
  * 图标资源路径绑定 `msedge.exe`，与实际调用 PowerShell 脚本的执行目标形成典型属性错配。
* **字符串对抗与持久化特征**：
  * **单引号字符切分混淆**：使用空单引号对插入 PowerShell 命令与关键字（如 `iw''r`、`s''ap''s`、`c''p''i`、`g''cm`、`/c''r''e''a''te`、`/'S'c`），规避静态关键词检测。
  * **静态落盘与持久化锚点**：外联地址为 `hxxps://psca-gop[.]org/AM/B1` 等路径，释放目录固定为 `C:\Users\Public`，计划任务名称伪装为 `GoogleReport`（按分钟调度）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork_(Dropping_Elephant)_045d995dee9b_045d995dee9b3fba080415be55c932f245582c44d70243fc3fbf0174fd3495bd.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork_(Dropping_Elephant)_045d995dee9b3fba.lnk`
