# [sample] 南亚 Patchwork APT PICT.lnk（单引号混淆与 dpapimig.exe 侧加载实样）

* **攻击类型**：APT 定向鱼叉投递 · 结合单引号命令切分与合法系统工具侧加载的 Windows 恶意 LNK 加载器
* **活跃时间与地区**：原归档记录标注 `2026-11-14`（来源 `MalwareBazaar_Live`；注：单包 LNK 字节内未含独立时间戳佐证） · 归属关联南亚 `Patchwork (Dropping Elephant)` 组织 · 原档案未披露具体受害地区、发案数量与涉案金额
* **涉事软件与样本**：伪装文件名 `PICT.lnk`（`3,706` 字节） · 图标伪装来源 `msedge.exe` · 外联域名与路径 `hxxps://pakdigital[.]org/gd/b4` 等 · 诱饵文档 `PICT.pdf` · 公共目录释放组件 `C:\Users\Public` 下的白文件 `dpapimig.exe`、恶意 `SAMLIB.dll`、`vcruntime140.dll`、`msvcp140.dll`、`Cisco.lib` · 计划任务 `GoogleTaskMachineQ`（注：早期摘要曾误记为 `GoogleTaskMac`，字节核验确认为 `GoogleTaskMachineQ`） · 归属家族 `Patchwork-APT` · 平台 `Windows` · SHA-256：`67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-APT_67eb386f9931_67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-APT_67eb386f99310851.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文档/图像主题快捷方式投递

* **行为序列与强迫交互**：
  1. 攻击者构造名为 `PICT.lnk` 的快捷方式文件，并将其显示图标指向 `msedge.exe`，伪装为常规 PDF/文档附件进行定向投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导打开与静默 PowerShell 阶段拉取

* **行为序列与强迫交互**：
  1. 受害者双击 `PICT.lnk` 后，快捷方式启动最小化/静默的 `powershell.exe` 进程并抑制进度提示。
  2. 脚本向 `hxxps://pakdigital[.]org/gd/b4` 等远端路径请求拉取诱饵文档及二阶段运行组件至公共目录 `C:\Users\Public`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：真诱饵展示掩护与白利用组件落盘

* **行为序列与强迫交互**：
  1. 脚本将 `PICT.pdf` 落地后立即触发打开展示，以真实文档浏览效果降低目标警觉。
  2. 后台同步在 `C:\Users\Public` 目录写入合法微软签名二进制 `dpapimig.exe`、恶意 `SAMLIB.dll`、运行库 DLL（`vcruntime140.dll`、`msvcp140.dll`）及 `Cisco.lib`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：DLL 侧加载驻留与周期性计划任务触发

* **行为序列与强迫交互**：
  1. 脚本注册名为 `GoogleTaskMachineQ` 的每分钟周期性计划任务，定时执行公共目录下的 `dpapimig`。
  2. 利用合法程序 `dpapimig.exe` 对同目录 `SAMLIB.dll` 的加载顺序实现恶意 DLL 侧加载与持久驻留；二阶段 DLL 具体行为未在单包 LNK 中展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **LNK 结构与执行特征（实样 `67eb386f...lnk`，`3,706` 字节）**：
  * 调用 `powershell.exe -w 1` 并将 `$ProgressPreference` 设为 `'SilentlyContinue'`，配合 ShellLink 结构中的窗口参数与 `msedge.exe` 图标掩盖后台脚本执行。
* **对抗规避与静态指标**：
  * **单引号字符切分**：利用 `iw''r`、`r''en`、`c''p''i`、`/''tn` 等单引号插入拆分 PowerShell 命令关键字，躲避基础静态签名匹配。
  * **白利用与伪名计划任务**：下载源为 `hxxps://pakdigital[.]org/gd/b4` 等路径，释放路径 `C:\Users\Public`，计划任务名称伪装为 `GoogleTaskMachineQ`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md`）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live` · SHA-256：`67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Patchwork-APT_67eb386f9931_67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Patchwork-APT_67eb386f99310851.lnk`
