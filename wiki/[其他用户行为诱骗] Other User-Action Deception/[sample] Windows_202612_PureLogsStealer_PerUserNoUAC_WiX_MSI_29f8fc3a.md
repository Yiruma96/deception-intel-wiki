# [sample] Windows 2026-12 PureLogsStealer（Fpmls_standalone.msi 单用户免 UAC 静默安装与载荷释放实样 · 29f8fc3a）

* **攻击类型**：其他用户行为诱骗 · 独立安装包外壳伪装与单用户免 UAC 静默部署（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `msi, PureLogsStealer`） · 面向 Windows 终端；具体受害地区、感染数量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **安装包与签名状态**：原始交付文件名 `Fpmls_standalone.msi`（OLE 复合文档 Windows Installer，体积 `399,872` 字节，文件头魔数 `d0cf11e0a1b11ae1`，WiX 打包；无 Authenticode 数字签名）
  * **MSI 内部元信息**：`Manufacturer` / `ProductName`：`Fpmls`、`ProductVersion`：`1.0.0`、`ProductCode`：`{867F3AAB-630A-4634-8668-F6E7CB624B12}`、`UpgradeCode`：`{E47700EC-E936-4B16-B18C-3A34271AB1BA}`
  * **安装配置与内嵌文件名**：`Property` 表含 `ALLUSERS=2`、`MSIINSTALLPERUSER=1`、`MSIFASTINSTALL=7`；`Directory` 表含 `INSTALLFOLDER -> LocalAppDataFolder -> fpmlsapp`；`File` 表声明 `#data1.cab` 内含 `fpmlsApp_79ce.exe`（键 `AppModule7q77snr6.exe`）与 `fpmlsdata95.dat`（键 `AppDatav80zabwt.dat`）
  * **归档家族**：`PureLogsStealer-MSI`（MalwareBazaar 标签：`msi, PureLogsStealer`；注：原历史索引曾混挂至 `Lumma Stealer` 事件页）
  * **SHA-256**：`29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca`（本地加密归档 ZIP SHA-256：`bae80bb57ce96d9f4229971d91d6cb40ea98f2d909aec29f86f788e5c91e4faa`，体积 `392,441` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-MSI_29f8fc3a8ee3_29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-MSI_29f8fc3a8ee34ff7.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：独立软件安装包伪装与双击触发

* **行为序列与强迫交互**：
  1. 攻击者将投递载体伪装为独立安装程序 `Fpmls_standalone.msi`，诱使目标用户双击交由系统 `msiexec.exe` 解析运行（安装包内部不含网页密码框或登录覆盖层 UI）。
* **真实诱骗原话 / 界面文案**：

> **【安装包文件名与内部产品元数据（核验自 MSI 摘要信息与表字符串）】**
> * `"Fpmls_standalone.msi"` / `"Fpmls setup"` / `"Fpmls"`（英语：“Fpmls 独立版.msi” / “Fpmls 安装程序”）

#### 阶段 2：单用户安装属性绕过 UAC 提权提示

* **行为序列与强迫交互**：
  1. MSI `Property` 表显式写入 `ALLUSERS=2`、`MSIINSTALLPERUSER=1` 与 `MSIFASTINSTALL=7`，强制安装器以当前普通用户上下文快速落地。
  2. 由此安装过程无需申请管理员权限，也不会弹出 Windows UAC 提权确认框，大幅降低用户的安全警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`LocalAppData` 释放 EXE+DAT 组合并启动加载桩

* **行为序列与强迫交互**：
  1. 依据 MSI `Directory` 与 `File` 表配置，安装器将 `#data1.cab` 中的启动器 `fpmlsApp_79ce.exe` 与数据文件 `fpmlsdata95.dat` 释放至 `%LocalAppData%\fpmlsapp`。
  2. 随后 `InstallExecuteSequence` 调度 `LaunchStub` 动作激活已落盘组件。
  3. 静态分析边界说明：本轮静态核验覆盖 MSI OLE 结构与明文表字符串，未对内嵌 `#data1.cab` 内的 `fpmlsApp_79ce.exe` 与 `fpmlsdata95.dat` 进行脱壳展开，后续 `PureLogsStealer` 凭据窃取行为依据 MalwareBazaar 情报归属。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX MSI 单用户静默配置与释放表项锚点（提取自本地实样 `29f8fc3a...msi`，非可执行摘要）**：

```text
OLE / Format    : d0cf11e0a1b11ae1 (399,872 B, 无 Authenticode 数字签名)
Property Table  : ALLUSERS=2 | MSIINSTALLPERUSER=1 | MSIFASTINSTALL=7 | Manufacturer=Fpmls
Directory Table : INSTALLFOLDER -> LocalAppDataFolder -> fpmlsapp
File / CAB      : #data1.cab -> AppModule7q77snr6.exe|fpmlsApp_79ce.exe ; AppDatav80zabwt.dat|fpmlsdata95.dat
Sequence Action : InstallFiles -> LaunchStub -> PublishProduct -> InstallFinalize
```

* **对抗架构与防御缓解**：
  * **架构原理（Execution / Defense Evasion）**：利用 `ALLUSERS=2` 配合 `MSIINSTALLPERUSER=1` 合法安装语义规避 UAC 弹窗与权限审计，同时采用无意义随机短厂商名与 EXE+DAT 分离包装降低单文件 PE 检出率。
  * **防御缓解措施**：对非可信来源的未签名 `.msi` 实施拦截；静态审查携带 `MSIINSTALLPERUSER=1`、`MSIFASTINSTALL=7` 且 `Manufacturer` 为短随机字符串并向 `%LocalAppData%` 释放未签名可执行文件的安装包，阻断 `msiexec.exe` 在用户目录下直接拉起未知子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-MSI_29f8fc3a8ee34ff7.msi` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca/](https://bazaar.abuse.ch/sample/29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca/)
  * **完整 SHA-256**：`29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca`（`399,872` 字节；加密归档 ZIP SHA-256：`bae80bb57ce96d9f4229971d91d6cb40ea98f2d909aec29f86f788e5c91e4faa`，体积 `392,441` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-MSI_29f8fc3a8ee3_29f8fc3a8ee34ff7050646cf19924f955280d1b8175340ec709684ea909753ca.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-MSI_29f8fc3a8ee34ff7.msi`
