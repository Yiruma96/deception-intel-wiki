# [sample] XCSSET 无签名极简 x86_64 Mach-O 外壳样本逆向分析（ba14cfe1）

* **攻击类型**：macOS 开发者供应链感染与编译期封装载荷投递（无签名不透明 Mach-O 可执行文件 / 家族 TCC 权限滥用）
* **活跃时间与地区**：收录于本地已核验样本归档（`local_verified_archive`） · 面向 macOS 开发者生态 · 载荷文件体积 `22,032` 字节
* **涉事软件与样本**：恶意家族 `XCSSET` · 载体形态为 `x86_64` 无签名 Mach-O 可执行文件（无 `CodeSignature`、无 `ad-hoc` 签名、无 `entitlements` 或证书链） · 样本 SHA-256 `ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XCSSET_ba14cfe19a51_ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XCSSET_ba14cfe19a51a168.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链载体投递与二进制落盘

* **行为序列与强迫交互**：
  1. **【同族机制参考】** `XCSSET` 家族通常通过被篡改的 `Xcode` 工程或共享开发项目进行供应链投递，在开发者打开或编译工程时将恶意组件释放至本地。
  2. **【本样本字节实测】** 本样本解包后为 `22,032` 字节的 `x86_64` Mach-O 可执行文件，未携带任何代码签名（`signed=false`、`adhoc=false`）及授权声明（`entitlements` 为空），以极简编译外壳形态落地等待构建脚本或启动器调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态字节内 `high_value_strings` 与 `urls` 均为空）。

#### 阶段 2：编译封装隐匿与宿主权限上下文借用

* **行为序列与强迫交互**：
  1. **【本样本字节实测】** 二进制体积仅 `22,032` 字节，内部不含任何明文 URL、证书、ObjC 类名、ObjC 方法或可读 API 导入符号，体现为编译期封装的不透明 Stub 外壳，使静态扫描无法直接从字符串表识别其真实行为意图。
  2. **【同族机制参考】** 在 `XCSSET` 同族攻击链中，恶意载荷常以 `Xcode Helper` 或后台组件身份驻留，配合 `LSUIElement` 隐藏 Dock 图标，或借由已获授权的构建宿主/脚本解释器触发运行，并在运行期通过系统弹窗或受信任上下文撬动 macOS TCC 磁盘与受保护目录访问权限。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未包含任何 UI 弹窗原文或可读文本；**【同族参考】** `XCSSET` 家族在运行期可能由构建脚本或 `osascript` 唤起系统授权提示以获取受保护文件夹访问权限。

![阶段 2 实景（macOS TCC 权限参照）：macOS 系统针对受保护目录发起的 TCC 文件夹访问授权弹窗（图中以 TextMate 为例展示「"TextMate" would like to access files in your Desktop folder.」及 Don't Allow / Allow 按钮；XCSSET 家族在运行期常借宿主上下文或系统授权框获取桌面、文档与浏览器数据访问权）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：运行期载荷还原与系统敏感数据窃取（动态边界说明）

* **行为序列与强迫交互**：
  1. **【同族机制参考】** `XCSSET` 家族在完成运行期内存还原或二阶段脚本执行后，通常会调用 `osascript`、`launchctl` 注册 `LaunchAgent` 持久化，利用 `screencapture` 截屏并读取浏览器 Cookie/凭据，再通过 `curl` 回传 C2。
  2. **【本样本静态边界】** 上述 API 符号、C2 域名及解密后脚本内容均未出现在 `ba14cfe1...macho` 的静态导入表与可读字符串表中；受编译期加密/封装影响，其运行期内存还原逻辑与实际外联地址需在隔离沙箱中动态执行后方可确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与结构特征（字节级实测）**：
  * **文件体积与 SHA-256**：`22,032` 字节；`ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3`
  * **架构与魔数**：`Mach-O x86_64`，魔数 `cffaedfe07000001`，加载命令数 `ncmds = 16`，符号数 `sym_count = 28`
  * **签名与授权状态**：`code_sig.signed = false`，`adhoc = false`，`signing_id`、`entitlements`、`certs` 均为空（完全无签名）
  * **静态字符串与符号提取**：`api_symbols`、`objc_classes`、`objc_methods`、`high_value_strings`、`urls`、`text_preview` 均为空；未发现内嵌 `DMG` 或 `XAR/PKG` 归档结构（`dmg = null`、`xar_pkg = null`）
* **静态与动态分析边界**：本样本虽被归类为 `XCSSET` 家族的 `shc` 封装样式极简 Mach-O 外壳，但在静态字节层未见 `E: neither argv[0] nor $_ works.` 等明文报错串或 RC4 明文特征，所有静态可观测信息止于 Mach-O 头元数据与无签名特征；内层真实脚本载荷、TCC 交互文案与 C2 地址均需动态执行解密后界定。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本档案基于本地归档样本静态字节实测整理，关联母事件：`[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案`）。
* **真实下载样本**：
  * 主载荷 SHA-256：`ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/XCSSET_ba14cfe19a51_ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/XCSSET_ba14cfe19a51a168.macho`
