# [sample] Windows 2026-12 PureLogsStealer（USD 511,283.05.bat 自身字节校验防截断与延迟展开加载实样 · 82648f44）

* **攻击类型**：其他用户行为诱骗 · 大额财务汇款命名诱饵、自身字节大小校验防截断与延迟展开批处理混淆（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-01 首次捕获（MalwareBazaar 归档，标签 `bat, PureLogsStealer`） · 面向 Windows 财务/外贸办公终端；具体受害地区、感染数量与真实涉案金额未在原档案披露（文件名所含美元数额属诱饵伪装，非实际经济损失）
* **涉事软件与样本**：
  * **诱饵脚本与体积**：原档案记录原始交付文件名 `USD 511,283.05.bat`（明文 ASCII 批处理，文件头魔数 `0x404543484f204f46` 即 `@ECHO OF`，实测体积 **`1,647,989` 字节** / 约 `1.65` MB、共 `1,027` 行，校正早期误记的 165 MB 描述；无数字签名）
  * **归档家族与边界说明**：`PureLogsStealer-AntiTruncate-BAT`（MalwareBazaar 标签：`bat, PureLogsStealer`；注：外层明文未见硬编码 C2 URL 或密码输入 UI，原历史索引曾混挂至 `Lumma Stealer` 事件页）
  * **混淆与防截断标识**：第 3 行自校验 `if %~z0 lss 1647989 exit /b`；主状态循环 `:v28D89486`；仿系统运维子例程标签（如 `:_ConfigManager_FC2`、`:_ProcessMonitor_D29`、`:_EventDispatcher_7FA`、`v4D86582D /silent /norestart`）
  * **SHA-256**：`82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c`（本地加密归档 ZIP SHA-256：`9023a27f7cdde74db44b9c550eef6e6bbadecf26cb1dcce6809b56b3355b883f`，体积 `935,497` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-AntiTruncate-BAT_82648f44dc02_82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-AntiTruncate-BAT_82648f44dc02704a.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：大额美元汇款命名诱饵投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将批处理加载器命名为 `USD 511,283.05.bat`，借助精确到美分的大额汇款单据主题诱骗企业财务或外贸经办人员双击运行（文件内部不含界面弹窗或密码输入框）。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"USD 511,283.05.bat"`（英语：“511,283.05 美元.bat”）

#### 阶段 2：自身字节大小防截断保护与状态机混淆展开

* **行为序列与强迫交互**：
  1. 批处理在 `@ECHO OFF` 与 `setlocal enabledelayedexpansion` 之后第 3 行立即执行 `if %~z0 lss 1647989 exit /b`，将脚本自身字节长度与硬编码下限 `1,647,989` 比对；任何安全网关、分析器或人工对大体积脚本进行的截断与删改都会触发静默退出。
  2. 通过校验后进入 `:v28D89486` 17 步分发循环，调用 `set /a` 随机数值变量及 `:_ConfigManager_FC2 --no-cache --force-reload`、`:_ProcessMonitor_D29 --log-level info --quiet`、`v4D86582D /silent /norestart` 等仿运维标签装配替换表与环境变量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境变量延迟展开派生 PowerShell 与载荷边界

* **行为序列与强迫交互**：
  1. 循环结束后，脚本利用延迟展开环境变量动态拼接出目标解释器与 `-e` 编码指令（或随参数分支跳转 `:_2DbD6AF2` 切换变量前缀），在内存中读取并异或还原分段十六进制变量（`_ruj` / `_srm` / `_bga`）随后激活执行。
  2. 静态分析边界说明：加密分段十六进制数据内部包含的远端地址及最终 `PureLogsStealer` 窃密模块未在明文层直接露出，其家族定性依据 MalwareBazaar 情报标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自校验防截断开关与混淆状态机锚点（提取自本地实样 `82648f44...bat`，非可执行摘要）**：

```bat
@ECHO OFF
setlocal enabledelayedexpansion
if %~z0 lss 1647989 exit /b
REM :v28D89486 循环 (0..16) 调度 :_ConfigManager_FC2 / :_ProcessMonitor_D29 / :_EventDispatcher_7FA 等标签
REM 汇编延迟展开变量 "!_f64e9A9!" !_Db553f! !_d7f2F! -e !_7AFfcB! 以异或解码 _ruj/_srm/_bga 十六进制块
```

* **对抗架构与防御缓解**：
  * **架构原理（Execution / Defense Evasion）**：针对安全系统截断大文本脚本以压缩分析成本的策略，在脚本首部设置精确的 `%~z0` 字节长度下限门控，结合延迟展开环境变量拼接与伪运维子程序名破坏静态签名。
  * **防御缓解措施**：在邮件与终端边界严格限制 `.bat`/`.cmd` 脚本投递；静态规则应把脚本首部大阈值 `if %~z0 lss <字节数>` 自校验与 `enabledelayedexpansion` 动态拼接 `-e` 参数的组合直接列为高危加载器特征，并确保沙箱送检保留原始完整文件长度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-AntiTruncate-BAT_82648f44dc02704a.bat` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c/](https://bazaar.abuse.ch/sample/82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c/)
  * **完整 SHA-256**：`82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c`（`1,647,989` 字节；加密归档 ZIP SHA-256：`9023a27f7cdde74db44b9c550eef6e6bbadecf26cb1dcce6809b56b3355b883f`，体积 `935,497` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-AntiTruncate-BAT_82648f44dc02_82648f44dc02704a97f120757abcdf655c72e49ed268fc077239544da48eaa8c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-AntiTruncate-BAT_82648f44dc02704a.bat`
