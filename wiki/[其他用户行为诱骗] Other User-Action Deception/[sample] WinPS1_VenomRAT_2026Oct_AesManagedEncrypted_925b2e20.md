# [sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20（2026-10-09 AES 加密 PowerShell 内存加载器 `encrypted.ps1`：Base64、AesManaged 与 Deflate 内存解密执行结构剖析）

* **攻击类型**：其他用户行为诱骗 · 加密脚本载荷投递与内存执行（Windows PowerShell `AesManaged` 加载器）
* **活跃时间与地区**：2026-10-09 首次捕获（MalwareBazaar 入库） · 面向 Windows 桌面终端；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **样本载体与大小**：`encrypted.ps1`（MalwareBazaar 元数据记录交付文件名；纯文本 PowerShell 脚本，体积 `2,527` 字节，共 `18` 行）
  * **恶意家族与静态边界**：MalwareBazaar 标注家族 `VenomRAT`（情报标签 `boxter`、`VenomRAT`）；本地脚本内嵌密文在静态下不可读，最终解出的载荷家族归属、HVNC 能力及 C2 地址无法由当前加密加载器字节直接验证
  * **SHA-256**：`925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455`（加密归档 SHA-256：`1e9c31fafaeabd2bf56d576820f1387696386fff5034020403e2b984648bf0a5`，体积 `1,997` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT_925b2e20881a_925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT_925b2e20881a21e7.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置投递触发加载器脚本静默启动

* **行为序列与强迫交互**：
  1. 该 `.ps1` 文件作为脚本加载器被外部投递链拉起后，以随机化变量名初始化运行上下文，全程不向用户展示交互式窗口、权限提示框或登录表单。
  2. 原归档未包含邮件附件或前端诱骗页面元数据，具体一阶段诱饵载体不可仅凭该 2,527 字节脚本直接证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本本体不含任何前端 UI 文案或用户输入控件）。

#### 阶段 2：内联 Base64 解码与 `AesManaged` 内存解密

* **行为序列与强迫交互**：
  1. 脚本第 1 行通过 `[System.Convert]::FromBase64String` 解码一段 44 字符 Base64 字符串作为 192 位 AES 密钥。
  2. 随后实例化 .NET `System.Security.Cryptography.AesManaged`（`KeySize = 192`、`BlockSize = 128`、`Mode = ECB`、`Padding = PKCS7`），将第二段约 2 KB Base64 数据的前 16 字节设为 IV，对其余密文字节调用 `CreateDecryptor().TransformFinalBlock` 在内存中完成解密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`DeflateStream` 内存解压与动态执行边界

* **行为序列与强迫交互**：
  1. 解密得到的字节流送入 `System.IO.Compression.DeflateStream` 解压至 `MemoryStream`，并经 `Encoding.UTF8.GetString` 转换为明文脚本。
  2. 脚本最后释放加密对象并调用动态脚本求值接口在内存中直接执行解压后的载荷。静态边界：脚本明文部分未出现任何 C2 URL、远控关键字或权限诱导文案，内嵌密文需在受控沙箱动态运行或解密后方可确认最终功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简加密加载器骨架（已去活脱敏）**：
  * 全脚本仅 18 行（`2,527` 字节），采用全随机化变量标识（如 `$qmpdftme`、`$kdqb`、`$gepzqst`、`$wcxk`）隐藏语义，将密钥与压缩密文直接内联，避免二阶段明文特征落地；为防止生成可执行代码，以下仅保留关键 API 流程骨架并省略实际密钥与密文载荷：
```powershell
$qmpdftme = [System[.]Convert]::FromBase64String("<44字符 Base64 密钥已省略>")
$kdqb = New-Object "System[.]Security[.]Cryptography[.]AesManaged"
$gepzqst = [System[.]Convert]::FromBase64String("<约 2KB Base64 密文已省略>")
$kdqb.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
$kdqb.KeySize = 192; $kdqb.Key = $qmpdftme; $kdqb.IV = $gepzqst[0..15]
$kdqb.BlockSize = 128; $kdqb.Mode = [System.Security.Cryptography.CipherMode]::ECB
# Decryptor.TransformFinalBlock -> DeflateStream(Decompress) -> UTF8.GetString -> 内存动态求值执行
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于原档案记录与本地落盘实样静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455/](https://bazaar.abuse.ch/sample/925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455/)
  * **完整 SHA-256**：`925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455`（加密归档 SHA-256：`1e9c31fafaeabd2bf56d576820f1387696386fff5034020403e2b984648bf0a5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT_925b2e20881a_925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT_925b2e20881a21e7.ps1`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\925b2e20881a21e7\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip`（归档密码 `infected`）
