# [事件] NotLockBit勒索软件诱导授予目录访问与系统事件控制权限加密勒索案

* **攻击类型**：macOS / Windows 跨平台勒索软件（Ransomware）与云存储双重勒索（Double Extortion） / 触发系统隐私同意弹窗诱导授予目录遍历与 `System Events` 控制权限 + 冒用 LockBit 2.0 品牌勒索施压
* **活跃时间与地区**：2024 年 1 月初起样本陆续上传至 VirusTotal（`Sample_1` 见于 2024-01-03、`Sample_2a`/`2b` 见于 2024-01-15、`Sample_3a`/`3b` 见于 2024-05-24，Trend Micro 共监测到逾 30 个同源开发迭代样本），2024 年 10 月 Trend Micro（2024-10-16）与 SentinelOne 披露分析（当时尚无已确认的在野大规模受害统计与初始投放渠道披露，所涉恶意 AWS 访问密钥及账户已被 AWS 安全团队关停） · 全球（覆盖 Windows 与 macOS 环境）
* **涉事软件与样本**：
  * 恶意家族：`macOS.NotLockBit`（Trend Micro 亦检测为 `BOCKLIT`，采用 Go / Golang 单一代码库编译跨平台二进制；macOS 版本为未签署代码签名的 `x86_64` Mach-O，Apple Silicon 主机需借助 Rosetta 运行，编译器基线由 macOS Ventura 13.3 SDK 演进至 macOS Sonoma 14.4 SDK）
  * 已披露样本哈希：
    * SHA-256（Trend Micro 主分析样本）：`14fe0071e76b23673569115042a961136ef057848ad44cf35d9f2ca86bd90d31`、`0c54e79e8317e73714f6e88df01bda2c569ec84893a7a33bb6e8e4cf96980430`
    * SHA-1（SentinelOne `Mach-O x86_64` 5 组演化样本）：`367362b4ab6384833752b6936c296f3746859b82`（`Sample_1`，3 MB，无外传与壁纸代码）、`23f3b070aad47f72ddf2d148f455cce2266901fd`（`Sample_2a`，8.8 MB，功能完整且未混淆符号）、`2e8cadad5ab90651ae36fb09fb386ffd91bd0d41`（`Sample_2b`，8.8 MB，部分函数名混淆）、`6c19a41d033ccc39bd42bc2f2e830e1f5808ca15`（`Sample_3a`，9.3 MB，符号完全剥离）、`c9611cba90349e78b6051c299dc8d012048a91a4`（`Sample_3b`，9.3 MB，符号完全剥离）
  * 云端外传基础设施与高危权限：硬编码静态 AWS 凭证（`AccessKeyID`、`SecretAccessKey`、`AWS_REGION`），滥用 Amazon S3 传输加速（S3 Transfer Acceleration：`bucketname[.]s3-accelerate.amazonaws.com` 与 `bucketname[.]s3-accelerate.dualstack.amazonaws.com`）以主机 UUID 建立存储桶；受苹果 TCC 隐私授权机制拦截的受保护目录遍历权限及 `System Events.app`（`osascript`）控制权限；无关联本地单包报告

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台载荷运行与主机环境及密钥初始化

* **行为序列与强迫交互**：
  1. 恶意 Go 语言可执行文件在受害主机运行（Trend Micro 发现逾 30 个测试与迭代样本；SentinelOne 指出在野分发入口尚不明确）。
  2. 程序初始化阶段通过 Elastic `go-sysinfo` 读取 `/System/Library/CoreServices/SystemVersion.plist` 获取系统产品名、版本与编译号，调用 `sysctl hw.machine`、`sysctl kern.boottime` 与 `getHostUUID` 采集设备信息与主机 UUID，同时导入内嵌 PEM 格式的 2048 位 RSA 公钥并生成随机 16 字节主密钥（经 `RSA-PKCS1v15` 加密），随后经 AWS SDK for Go v2 的 `StaticCredentialsProvider` 加载硬编码静态 AWS 凭证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：连续触发系统 TCC 隐私弹窗诱导授予目录访问与系统事件控制权

* **行为序列与强迫交互**：
  1. 勒索程序调用 `filepath.Walk` 从 macOS 根目录 `/` 开始全盘遍历文件（按内置排除目录及目标文档、图片、数据文件扩展名列表筛选），并在收尾阶段经 `osascript` 调用 `System Events` 修改桌面设置。
  2. 受苹果 TCC（Transparency, Consent, and Control）隐私保护机制限制，程序在遍历受保护用户目录及跨进程控制 `System Events` 时会连续触发多次需要用户手动批准的系统隐私授权提示框，诱导受害者误以为属常规操作而逐一点击允许。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（系统连续隐私授权交互特征）】**
> * SentinelOne 报告指出，在所有已分析的 macOS 版本中，由于恶意程序未实现 TCC 绕过，当其尝试遍历特定受保护目录并控制 `System Events` 等系统进程时，会连续弹出多个需要用户同意的系统授权提醒框（`"Multiple alerts require consent as the malware attempts to traverse certain directories and control processes such as System Events."`），借用户习惯性连续放行获取目录与系统事件权限。

#### 阶段 3：加密前滥用 Amazon S3 传输加速（S3TA）静默外传数据

* **行为序列与强迫交互**：
  1. 在对本地文件实施加密锁定前，恶意程序率先利用硬编码 AWS 凭证，以受害主机的 UUID 在攻击者控制或滥用的 AWS 账号下创建新的 Amazon S3 存储桶。
  2. 修改存储桶配置开启 **Amazon S3 Transfer Acceleration（S3TA）**（借助 CloudFront 全球边缘节点加速跨区上传，请求 `*.s3-accelerate.amazonaws.com` 端点），将符合扩展名清单且体积小于 **100 MiB** 的文件通过 `Uploader.Upload` 批量上传至云端（规避大文件上传产生的额外存储与流量费用），实现加密前的“双重勒索”数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`AES-CTR` 全量加密、投放 `README.txt` 并冒用 LockBit 2.0 壁纸施压

* **行为序列与强迫交互**：
  1. 对目标文件计算 `<原文件名> || <16字节主密钥>` 的 MD5 哈希作为 AES 密钥（`crypto.AES.NewCipher`），配合随机 16 字节 IV 以 `AES-CTR` 模式从头至尾加密完整文件内容，并重命名为 `<原文件名>.<32位十六进制IV>.abcd`（例如 `text.txt.e5c331611dd7462f42a5e9776d2281d3.abcd`）。
  2. 在每个包含加密文件的目录投放 `README.txt`（该文件名自身被排除在加密外），内含经 RSA 公钥加密并 Base64 编码的主密钥、主机名、OS 版本及受感染机器标识符。
  3. 全部文件处理完成后，macOS 变体经 `sym._mkgo_lock_wallp.SetWp` 调用 `osascript` 控制 `System Events`（Windows 变体则调用 `SystemParametersInfoW` 设置 `SPI_SETDESKWALLPAPER`）强制更换桌面壁纸为包含 `LockBit 2.0` 字样的图片（盗用自历史 LockBit 攻击或安全博客公开图片），企图借 LockBit 声名向受害者施加额外心理恐吓。
* **真实诱骗原话 / 界面文案**：

> **【勒索桌面壁纸与勒索信伪装文案（原文披露）】**
> * 勒索软件在加密收尾阶段将桌面背景篡改为盗用自 LockBit 历史事件或安全文章的 `"LockBit 2.0"` 横幅壁纸，并向各加密目录写入 `README.txt` 勒索信（含 Base64 编码 RSA 加密主密钥及受感染主机标识信息），利用 LockBit 恶名施压受害者配合赎金勒索。

*(注：本案候选截图 `www-sentinelone-com-e7d195a90e_4c6abd97.png` 与 `www-sentinelone-com-e7d195a90e_5e885428.png` 经 `read_file` 人工核验，分别为工具/折刀暗色概念配图与 SentinelOne 文章封面标题横幅，非恶意弹窗、界面或逆向视图，故不予内嵌。)*

---

### 真实样本静态逆向与代码对抗特征

* **三阶段版本演化轨迹（2024 年 1 月–5 月）**：
  1. **早期加密原型（`Sample_1`，2024-01-03，3 MB）**：基于 macOS Ventura 13.3 SDK 编译，仅链接 `CoreFoundation`、`Security` 与 `System.B` 动态库执行文件与符号链接操作，不含 AWS 外传代码与壁纸篡改模块，推测用于验证本地加密流程与测试 VirusTotal 静态检出。
  2. **功能完备与局部混淆期（`Sample_2a` / `Sample_2b`，2024-01-15，8.8 MB）**：补齐 AWS S3TA 窃密外传与 `System Events` 壁纸模块；`Sample_2a` 完整保留 Go 调试符号（如 `sym._mkgo_lock_filemanager.InitWithCredentials`、`CreateBucket`、`UploadFile`、`sym._mkgo_lock_sysinfo.getHostUUID`、`sym._mkgo_lock_wallp.SetWp`、`sym._mkgo_lock_del.Plmxowkqg`），`Sample_2b` 开始尝试混淆部分函数名但仍残留大量核心符号。
  3. **完全剥离符号与新系统适配（`Sample_3a` / `Sample_3b`，2024-05-24，9.3 MB）**：升级至 macOS Sonoma 14.4 SDK 且完全剥离二进制符号表，但静态字符串中仍可识别恶意 AWS 账号配置与 `System Events` 壁纸控制指令。
* **跨平台工程缝合与硬编码失误**：Windows 变体部分备份清理逻辑直接照搬开源项目 `ransomware-simulator` 的 `shadowcopy.go`（甚至保留了未调整的 `/for` 参数）；硬编码的 AWS `AccessKeyID` 使安全研究员得以反查关联 AWS Account ID 并协同 AWS 团队永久关停其恶意存储桶与访问密钥。
* **系统调用与权限边界**：macOS 侧依赖 `osascript` 调用 `"System Events"` 设置桌面图片（`"tell application \"System Events\" to tell every desktop to set picture to ..."`），该跨进程自动化调用与 `filepath.Walk` 全盘遍历行为直接触发 TCC 弹窗审计面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS NotLockBit | Evolving Ransomware Samples Suggest a Threat Actor Sharpening Its Tools - SentinelOne](https://www.sentinelone.com/blog/macos-notlockbit-evolving-ransomware-samples-suggest-a-threat-actor-sharpening-its-tools)
  * [Fake LockBit Real Damage Ransomware Samples Abuse Amazon S3 to Steal Data - Trend Micro](https://www.trendmicro.com/en/research/24/j/fake-lockbit-real-damage-ransomware-samples-abuse-aws-s3-to-stea.html)
