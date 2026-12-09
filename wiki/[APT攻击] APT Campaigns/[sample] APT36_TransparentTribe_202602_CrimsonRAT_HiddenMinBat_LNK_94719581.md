# [sample] 巴基斯坦 APT36（Transparent Tribe）2026-02 CrimsonRAT 极简快捷方式 LNK（start /MIN ~\mycsd.bat + shell32 图标实样）

* **攻击类型**：APT 定向鱼叉攻击（Windows 快捷方式 `.lnk` 最小化参数执行与同级隐藏波浪号目录批处理链路）
* **活跃时间与地区**：2026-02-13 首次捕获 · 巴基斯坦关联威胁组织定向南亚国防与政企目标投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 Windows 快捷方式 `.lnk`（`2,535` 字节，魔数 `4c000000`，借 `%SystemRoot%\system32\shell32.dll` 索引 `1` 伪装文档图标）；威胁组织 `APT36`（`Transparent Tribe`），关联远控家族 `CrimsonRAT`；执行组件 `%comspec%`（`C:\Windows\System32\cmd.exe`）、同级隐藏子目录批处理 `~\mycsd.bat`；SHA-256 `94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36_(Transparent_Tribe_Crimson_94719581be16_94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36_(Transparent_Tribe_Crimson_94719581be164d57.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：国防招标与公文主题镜像投递

* **行为序列与强迫交互**：
  1. 攻击者以南亚国防招标或人事公文为主题制作钓鱼邮件附件（ISO 光盘镜像或压缩包），内部打包恶意 `.lnk` 快捷方式文件及处于波浪号隐藏子目录 `~\` 下的二阶段批处理 `mycsd.bat` 与掩护文档。
  2. 恶意 `.lnk` 文件内不嵌入任何网络 URL 或 PowerShell 代码，仅保留 2,535 字节极简结构以降低静态规则检出率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 邮件及镜像载体以国防招标或人事公文名义诱使南亚防务与政企人员打开镜像或解压压缩包查看文件。

#### 阶段 2：文档图标伪装诱导双击

* **行为序列与强迫交互**：
  1. 受害者打开 ISO 镜像或解压目录后，看到带有常规文档图标（指向 `%SystemRoot%\system32\shell32.dll` 索引 `1`）的 `.lnk` 快捷方式文件。
  2. 受害者将其误认为正常公文文档并双击打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗或提示文案。

#### 阶段 3：最小化命令行拉起隐藏目录批处理

* **行为序列与强迫交互**：
  1. 双击 `.lnk` 后，系统通过环境变量目标 `%comspec%` 调用 `cmd.exe`，执行参数 `/c start /MIN ~\mycsd.bat`。
  2. `start /MIN` 以最小化窗口模式无打扰启动同级隐藏子目录中的 `~\mycsd.bat`，随后由批处理打开掩护文档以维持正常查阅假象，并同步释放二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`CrimsonRAT` 落地驻留与持续窃密

* **行为序列与强迫交互**：
  1. 二阶段批处理完成 `.NET` 远控木马 `CrimsonRAT` 的本地落地与持久化驻留。
  2. 木马在后台持续执行屏幕截图、键盘记录及敏感文件窃密并回传控制端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简零网络 IOC 快捷方式结构（本地实样实测）**：样本文件大小为 `2,535` 字节（LNK 头部魔数 `4c000000`，`LinkFlags = 0x802e3`，启用 Unicode 字符串表 `IsUnicode = True`）。其内嵌字符串与扩展块全部采用 UTF-16LE 编码存储：
  * **目标环境变量块（`EnvironmentVariableDataBlock`, signature `0xA0000001`）**：`%comspec%`
  * **命令行参数（`CommandLineArguments`）**：`/c start /MIN ~\mycsd.bat`
  * **伪装图标路径（`IconLocation`）**：`%SystemRoot%\system32\shell32.dll`（`IconIndex = 1`）
* **对抗逃逸手法**：
  * **极简外包与负载分离**：LNK 本体不包含任何 PowerShell 脚本、外联域名或 IP 地址，仅通过 `cmd.exe /c start /MIN` 将执行权移交同级波浪号隐藏目录 `~\mycsd.bat`，借低熵、极短命令行规避针对复杂混淆 PowerShell LNK 的静态模型。
  * **特殊路径隐藏二阶段组件**：利用 `~\` 命名子目录存放同包二阶段批处理与掩护文档，配合 `/MIN` 最小化执行减少用户侧视觉异常感知。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5/`
  * 完整 SHA-256：`94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36_(Transparent_Tribe_Crimson_94719581be16_94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36_(Transparent_Tribe_Crimson_94719581be164d57.lnk`
  * 语料库离线归档路径：[94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/94719581be164d57/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.lnk)
