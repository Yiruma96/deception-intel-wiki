# [sample] Windows 2025-11 KoiStealer（截图诱饵快捷方式 screen_0511_2025.lnk 多阶段拉取与 MSBuild 执行实样 · 996a5b62）

* **攻击类型**：其他用户行为诱骗 · 伪装截图压缩包与 LNK 快捷方式混淆命令链（Initial Access / Execution / Defense Evasion） · 通过看似系统屏幕截图的压缩包诱导用户双击 `.lnk` 快捷方式，借字符串拼接与缩写参数绕过静态匹配并拉取多阶段脚本与项目文件执行
* **活跃时间与地区**：2025-11-16 首次捕获归档（来源池：`local_malwarebazaar_mac`） · 面向 Windows 桌面端用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与内嵌成员**：交付压缩包 `screen_0511_2025.zip`（实测 `1,267` 字节），内含唯一快捷方式 `screen_0511_2025.lnk`（实测 `3,703` 字节，SHA-256 `264465e05b764c3686bbeaeb44c19c32d4fb6ca74f9fa8ebe3ecc39bd63c0bd3`，工作目录 `%programdata%`，图标指向 `%SystemRoot%\System32\imageres.dll` 索引 `67`）
  * **构建主机追踪指纹（静态提取自 LNK TrackerDataBlock 与属性存储）**：`desktop-zztft8i`（SID `S-1-5-21-9582835038-9554111598-8730650922-1001`）
  * **远程载荷端点（已去活）**：`hxxps://techauto[.]net/js/bKyFK8Nbhy9K[.]ps1`、`hxxps://techauto[.]net/js/opsonifiedZWG[.]php?q=9KD2x4mhzjn3`（落盘 `BSm1xasjGZ2.xml`）、`hxxps://techauto[.]net/js/apaesthetizeOFcfB[.]php`（落盘 `9KD2x4mhzjn3.js`）
  * **恶意家族**：`KoiStealer`（MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c`（原始归档包 SHA-256：`67c04de897e9f5df0070ee7e0e8ba298f8732b1d8e62d74c9d69d4780ebeed5d`，体积 `1,543` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/KoiStealer_996a5b62229d_996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/KoiStealer_996a5b62229d6be7.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以日期命名截图压缩包与系统图标伪装诱导双击

* **行为序列与强迫交互**：
  1. 攻击者向目标投递命名为 `screen_0511_2025.zip` 的压缩包（原档案记录其伪装为“2025-11-05 屏幕截图”诱饵文件）。
  2. 包内唯一成员 `screen_0511_2025.lnk` 在资源属性中将 `IconLocation` 指定为 `C:\Windows\System32\imageres.dll`（索引 `67`），利用 Windows 默认隐藏 `.lnk` 扩展名的机制使文件呈现为常规系统图像图标，降低用户对可执行快捷方式的警觉并诱导双击（本地压缩包不含额外网页或密码输入界面）。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名与图标伪装标识（提取自归档元数据与 LNK 属性表）】**
> * `"screen_0511_2025.zip"` / `"screen_0511_2025.lnk"`（英语：“2025年11月5日屏幕截图”）

#### 阶段 2：最小化非激活窗口静默拉起混淆 PowerShell 命令

* **行为序列与强迫交互**：
  1. 用户双击运行后，`ShowCommand = 7`（`SW_SHOWMINNOACTIVE`）使 `powershell.exe` 在非激活最小化状态下启动，避免控制台窗口抢占焦点。
  2. 命令行采用截断参数 `-comman` 与缩写选项 `-useb`，发起远程请求下载并执行第一阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多段字符串拼接调用 `curl.exe` 与 `MSBuild.exe` 落地多阶段载荷

* **行为序列与强迫交互**：
  1. 同一命令链在工作目录 `%programdata%` 内，通过两组不同切分方式的字符串拼接构造 `curl.exe` 调用，先后从 `techauto[.]net/js/` 下载 XML 项目配置与 JS 脚本并写入 `%ProgramData%`。
  2. 随后再次通过路径字符串拼接定位系统白名单编译工具 `MSBuild.exe`（.NET Framework v4.0.30319），以无徽标、无控制台日志参数加载执行已落盘的 `C:\ProgramData\BSm1xasjGZ2.xml`。
  3. 静态分析边界说明：本地实样仅包含 `.zip` 与 `.lnk` 加载器；远端 `.ps1`/`.xml`/`.js` 下游载荷未留存于本地磁盘，后续 `KoiStealer` 窃取浏览器密码、Cookie、VPN 与加密钱包凭据的行为依据原档案情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Windows Shell Link（`.lnk`）静态结构摘要（提取自本地实样 `screen_0511_2025.lnk`，非可执行配置锚点）**：

```text
Archive / Member : screen_0511_2025.zip (1,267 B) -> screen_0511_2025.lnk (3,703 B, Magic 4c000000)
Target / WorkDir : %systemroot%\System32\WindowsPowerShell\v1.0\powershell.exe | WorkDir: %programdata%
ShowCommand/Icon : SW_SHOWMINNOACTIVE (7) | Icon: %SystemRoot%\System32\imageres.dll,67
Tracker / Host   : MachineID=desktop-zztft8i | SID=S-1-5-21-9582835038-9554111598-8730650922-1001
Obfuscated Flow  : [1] powershell -comman ... -useb -> hxxps://techauto[.]net/js/bKyFK8Nbhy9K[.]ps1
                   [2] concatenated curl -> BSm1xasjGZ2.xml (opsonifiedZWG[.]php?q=9KD2x4mhzjn3)
                   [3] concatenated curl -> 9KD2x4mhzjn3.js (apaesthetizeOFcfB[.]php)
                   [4] concatenated MSBuild.exe -nologo -noconlog -> C:\ProgramData\BSm1xasjGZ2.xml
```

* **对抗原理与防御缓解**：
  * **对抗原理**：将截图文件名伪装与 `imageres.dll` 图标欺骗作为社工入口，并在 UTF-16LE 命令行中组合使用 PowerShell 前缀截断参数（`-comman`）与分片字符串拼接（隐藏 `curl.exe` 与 `MSBuild.exe` 调用），规避仅依赖 ASCII 明文子串的静态检测。
  * **防御缓解**：端侧静态检测应完整解析 LNK 的 Unicode 参数段与图标路径，对带有非脚本类视觉伪装图标（如 `imageres.dll`）却以 `SW_SHOWMINNOACTIVE` 调用脚本解释器、参数缩写或单字符拼接白名单工具的快捷方式予以阻断；运行时拦截由脚本进程连续向 `%ProgramData%` 落盘配置/脚本并拉起 `MSBuild.exe` 的异常父子进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c/](https://bazaar.abuse.ch/sample/996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c/)（来源池：`local_malwarebazaar_mac`；捕获日期：`2025-11-16`）
  * **SHA-256**：`996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c`（原始归档包 SHA-256：`67c04de897e9f5df0070ee7e0e8ba298f8732b1d8e62d74c9d69d4780ebeed5d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/KoiStealer_996a5b62229d_996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/KoiStealer_996a5b62229d6be7.zip`
