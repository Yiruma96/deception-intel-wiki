# [sample] 俄罗斯 GRU Sandworm 假微软系统补丁名称破坏性擦除脚本实样（KB284726.ps1）

* **攻击类型**：APT 破坏性攻击（伪装系统安全补丁的 PowerShell 内联 C# 文件覆写擦除器）
* **活跃时间与地区**：2026-01-30 情报标注首次捕获 · 俄罗斯 GRU 74455 部队 `Sandworm`（Seashell Blizzard）关联破坏性载荷（原文未披露具体受害地区或发案数）
* **涉事软件与样本**：伪装载体 `KB284726.ps1`（PowerShell 脚本 `ps1`，`2,746` 字节，魔数 `0x23204465`）；威胁组织 `Sandworm`（Seashell Blizzard），家族标签 `Sandworm-GRU-KBWiper-PS1`（情报标签：`LazyWiper`）；内联破坏类 `RandomByteWriter`（方法 `WriteRandomBytes`）；SHA-256 `033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Sandworm-GRU-KBWiper-PS1_033cb31c081f_033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Sandworm-GRU-KBWiper-PS1_033cb31c081ff429.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：微软知识库补丁命名伪装与投递

* **行为序列与强迫交互**：
  1. 攻击者将破坏性 PowerShell 脚本命名为 `KB284726.ps1`，仿冒微软知识库（KB）安全更新编号，用于在内网横向分发或运维执行场景中降低警惕并触发运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装补丁文件名】**
> * `KB284726.ps1`

#### 阶段 2：内存内联编译 C# 擦除组件

* **行为序列与强迫交互**：
  1. 脚本启动后不包含任何交互式弹窗或引导界面，直接在内存中使用内联 C# 编译定义 `RandomByteWriter` 类，避免额外可执行文件落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（属无可视化界面的后台破坏载荷）。

#### 阶段 3：目标文件随机改名与字节覆写摧毁

* **行为序列与强迫交互**：
  1. 遍历目标文件并执行随机 4 字母文件改名，同时调用 `WriteRandomBytes` 方法以 32 字节随机数据块从文件起始偏移持续覆写原始数据，不可逆摧毁主机业务与系统文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：自身痕迹擦除与秒级强制重启

* **行为序列与强迫交互**：
  1. 覆写破坏完成后，脚本删除用户目录下自身源文件 `$env:USERPROFILE\KB284726[.]ps1` 以消除取证痕迹，并立即调用系统重启指令强制主机秒级断网重启，致使受损主机无法正常恢复引导。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯文本内联 C# 编译机制**：样本为 `2,746` 字节纯文本 `.ps1` 脚本（头部魔数 `0x23204465`），通过 PowerShell `here-string` 与动态编译机制在内存中构建 `public class RandomByteWriter` 及 `public void WriteRandomBytes(string filePath)` 接口，采用 `FileMode.Open` 与 `FileAccess.Write` 权限打开目标文件并写入 32 字节随机块，结合随机 4 字母重命名提升数据恢复难度。
* **无界面自毁与强制宕机收尾**：脚本尾部直接衔接 `Remove-Item` 清理 `$env:USERPROFILE\KB284726[.]ps1` 与 `shutdown /r /t 0` 立即重启命令，全程无外部网络 C2 通信依赖，属于单次触发即毁的终端擦除器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2/`
  * 完整 SHA-256：`033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Sandworm-GRU-KBWiper-PS1_033cb31c081f_033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Sandworm-GRU-KBWiper-PS1_033cb31c081ff429.ps1`
  * 语料库离线归档路径：[033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/033cb31c081ff429/033cb31c081ff4292f82e528f5cb78a503816462daba8cc18a6c4531009602c2.ps1)
